# Stoplight

Simple program that reads a signal from an ultrasonic sensor, and gives red/yellow/green light indicators for pulling into a garage. Runs on a Raspberry Pi Zero 2.

## Wiring

| Component  | GPIO pin |
|------------|----------|
| Red LED    | 17       |
| Yellow LED | 27       |
| Green LED  | 22       |
| Sensor TX (trigger) | 19 |
| Sensor RX (echo)    | 13 |

LEDs need a current-limiting resistor (~330ohm) in series, cathode to ground.

Sensor (HC-SR04 style) echo pin outputs 5V — Pi GPIO is 3.3V only. Use a voltage divider (e.g. 1k/2k resistors) on the echo line before it hits pin 13, or you'll risk frying the GPIO.

## Logic

Polls distance every 0.1s:
- distance > 10 ft: solid green
- 5-10 ft: solid yellow
- 2-5 ft: blinking yellow (slow, 0.5s)
- 1-2 ft: solid red
- < 1 ft: red/yellow/green all blink fast (0.1s) — crash warning

## Install

```bash
sudo apt update
sudo apt install -y python3-gpiozero
mkdir -p /home/pi/stoplight
cp stoplight.py /home/pi/stoplight/
```

## Run on boot (systemd)

```bash
sudo cp stoplight.service /etc/systemd/system/stoplight.service
sudo systemctl daemon-reload
sudo systemctl enable stoplight.service
sudo systemctl start stoplight.service
```

Check status / logs:

```bash
sudo systemctl status stoplight.service
journalctl -u stoplight.service -f
```

Stop it / disable from boot:

```bash
sudo systemctl stop stoplight.service
sudo systemctl disable stoplight.service
```

If you cloned this repo somewhere other than `/home/pi/stoplight`, edit `ExecStart` in `stoplight.service` (or the copy at `/etc/systemd/system/stoplight.service`) to match, then `sudo systemctl daemon-reload` and restart.
