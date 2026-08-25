#!/usr/bin/env python3
"""Garage stoplight: reads ultrasonic distance, drives red/yellow/green LEDs."""

import time

from gpiozero import LED, DistanceSensor

RED_PIN = 17
YELLOW_PIN = 27
GREEN_PIN = 22

TRIGGER_PIN = 19  # sensor TX
ECHO_PIN = 13     # sensor RX

FEET_TO_METERS = 0.3048
FAR_FT = 10           # above this: solid green
YELLOW_FT = 5          # 5-10 ft: solid yellow
YELLOW_BLINK_FT = 2    # 2-5 ft: blinking yellow
CRASH_FT = 1           # 1-2 ft: solid red; below 1 ft: all blink fast

FAR_THRESHOLD = FAR_FT * FEET_TO_METERS
YELLOW_THRESHOLD = YELLOW_FT * FEET_TO_METERS
YELLOW_BLINK_THRESHOLD = YELLOW_BLINK_FT * FEET_TO_METERS
CRASH_THRESHOLD = CRASH_FT * FEET_TO_METERS

POLL_INTERVAL = 0.1
BLINK_SLOW = 0.5   # yellow warning blink, seconds on/off
BLINK_FAST = 0.1   # crash warning blink, seconds on/off

red = LED(RED_PIN)
yellow = LED(YELLOW_PIN)
green = LED(GREEN_PIN)

sensor = DistanceSensor(echo=ECHO_PIN, trigger=TRIGGER_PIN, max_distance=4)

ZONE_GREEN = "green"
ZONE_YELLOW_SOLID = "yellow_solid"
ZONE_YELLOW_BLINK = "yellow_blink"
ZONE_RED_SOLID = "red_solid"
ZONE_ALL_BLINK = "all_blink"


def zone_for(distance_m):
    if distance_m > FAR_THRESHOLD:
        return ZONE_GREEN
    if distance_m > YELLOW_THRESHOLD:
        return ZONE_YELLOW_SOLID
    if distance_m > YELLOW_BLINK_THRESHOLD:
        return ZONE_YELLOW_BLINK
    if distance_m > CRASH_THRESHOLD:
        return ZONE_RED_SOLID
    return ZONE_ALL_BLINK


def apply_zone(zone):
    red.off()
    yellow.off()
    green.off()

    if zone == ZONE_GREEN:
        green.on()
    elif zone == ZONE_YELLOW_SOLID:
        yellow.on()
    elif zone == ZONE_YELLOW_BLINK:
        yellow.blink(on_time=BLINK_SLOW, off_time=BLINK_SLOW)
    elif zone == ZONE_RED_SOLID:
        red.on()
    elif zone == ZONE_ALL_BLINK:
        red.blink(on_time=BLINK_FAST, off_time=BLINK_FAST)
        yellow.blink(on_time=BLINK_FAST, off_time=BLINK_FAST)
        green.blink(on_time=BLINK_FAST, off_time=BLINK_FAST)


def main():
    current_zone = None
    try:
        while True:
            zone = zone_for(sensor.distance)
            if zone != current_zone:
                apply_zone(zone)
                current_zone = zone
            time.sleep(POLL_INTERVAL)
    except KeyboardInterrupt:
        pass
    finally:
        red.off()
        yellow.off()
        green.off()


if __name__ == "__main__":
    main()
