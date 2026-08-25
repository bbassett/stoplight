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

## Install / reinstall

One command, on the Pi, does everything (installs deps, clones/updates the repo to `/home/stoplight/stoplight`, installs + enables + (re)starts the systemd service). Safe to re-run any time (after a `git push`) to pick up changes:

```bash
curl -fsSL https://raw.githubusercontent.com/bbassett/stoplight/main/install.sh | sh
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

