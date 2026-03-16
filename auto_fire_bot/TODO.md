# Auto Fire Bot — Project TODO
## From Scratch to Working Robot

**Hardware:** Raspberry Pi 4 (2GB) | IR Sensors ×4 | Ultrasonic HC-SR04 ×3 | L298N Motor Driver | 4× DC Motors | Servo Motor | Water Pump + Relay | Car Chassis

---

## PHASE 1 — Hardware Assembly

### 1.1 Chassis & Motors
- [ ] Mount car chassis base plate on flat surface
- [ ] Attach 4 DC motors to chassis motor brackets (2 left side, 2 right side)
- [ ] Fix wheels onto motor shafts and tighten grub screws
- [ ] Run motor wire pairs out to center of chassis (label L1, L2, R1, R2)
- [ ] Connect left motors L1+L2 in parallel → OUT1/OUT2 of L298N
- [ ] Connect right motors R1+R2 in parallel → OUT3/OUT4 of L298N
- [ ] Mount L298N motor driver board on chassis with standoffs

### 1.2 Raspberry Pi Mounting
- [ ] Fix Raspberry Pi 4 to chassis using M2.5 standoffs
- [ ] Attach heatsinks to Pi CPU and RAM chips
- [ ] Route GPIO ribbon or use jumper wires to a mini breadboard

### 1.3 IR Sensor Wiring (×4)
- [ ] Mount IR sensor — FRONT center of chassis
- [ ] Mount IR sensor — BACK center of chassis
- [ ] Mount IR sensor — LEFT side of chassis
- [ ] Mount IR sensor — RIGHT side of chassis
- [ ] Wire each IR sensor: VCC → 3.3V, GND → GND, OUT → GPIO pin
  - Front OUT → GPIO17
  - Back  OUT → GPIO27
  - Left  OUT → GPIO22
  - Right OUT → GPIO23
- [ ] Verify IR LED lit (red glow) when powered on
- [ ] Adjust IR sensor sensitivity pot — test with flame at 20–30 cm

### 1.4 Ultrasonic Sensor Wiring HC-SR04 (×3, all front-facing)
- [ ] Mount US sensor LEFT-FRONT at 30–45° angle outward
- [ ] Mount US sensor CENTER-FRONT straight ahead
- [ ] Mount US sensor RIGHT-FRONT at 30–45° angle outward
- [ ] Wire each sensor: VCC → 5V, GND → GND
- [ ] Add voltage divider on each ECHO pin (5V→3.3V): 1kΩ + 2kΩ resistors
  - Left:   TRIG → GPIO5,  ECHO → GPIO6  (via divider)
  - Center: TRIG → GPIO13, ECHO → GPIO19 (via divider)
  - Right:  TRIG → GPIO26, ECHO → GPIO21 (via divider)

### 1.5 L298N Motor Driver Wiring
- [ ] Connect IN1 → GPIO24, IN2 → GPIO25 (left motor direction)
- [ ] Connect IN3 → GPIO8,  IN4 → GPIO7  (right motor direction)
- [ ] Connect ENA → GPIO12 (PWM speed left)
- [ ] Connect ENB → GPIO16 (PWM speed right)
- [ ] Connect L298N 12V input to motor battery pack (+)
- [ ] Connect L298N GND to motor battery GND AND Pi GND (common ground)
- [ ] Confirm L298N 5V output can power Pi OR use separate Pi power source

### 1.6 Servo Motor (Nozzle)
- [ ] Attach servo bracket to front of chassis above water nozzle
- [ ] Mount water nozzle/pipe to servo horn
- [ ] Wire servo: Red → 5V, Brown → GND, Orange signal → GPIO18
- [ ] Confirm servo centers at 90° when powered

### 1.7 Water Pump + Relay
- [ ] Mount small water pump inside chassis or on underside
- [ ] Connect silicone tubing from pump outlet → servo-mounted nozzle
- [ ] Wire relay module: VCC → 5V, GND → GND, IN → GPIO4
- [ ] Connect pump positive wire through relay NO (Normally Open) terminal
- [ ] Connect pump negative wire directly to pump battery (-)
- [ ] Use separate battery for pump (motor battery pack works)
- [ ] Fill small water reservoir / attach water container on chassis

### 1.8 Power Supply
- [ ] Pi powered via USB-C 5V 3A supply OR L298N 5V reg (if stable)
- [ ] Motors + pump powered from 7.4V–12V Li-ion or NiMH pack
- [ ] Common GND between Pi GND and motor battery GND
- [ ] Add power switch on motor battery line
- [ ] Add inline fuse (2A) on motor battery positive line

---

## PHASE 2 — Raspberry Pi OS Setup

### 2.1 OS Installation
- [ ] Download Raspberry Pi OS Lite (64-bit, Bookworm) from raspberrypi.com
- [ ] Flash to microSD (16GB+) using Raspberry Pi Imager
- [ ] In Imager advanced settings: set hostname, SSH on, username/password, Wi-Fi SSID+password
- [ ] Insert SD card, power on Pi, wait 60 seconds for first boot
- [ ] SSH into Pi: `ssh pi@<hostname>.local`

### 2.2 System Update
- [ ] `sudo apt update && sudo apt full-upgrade -y`
- [ ] `sudo apt install -y python3 python3-pip python3-venv git`
- [ ] `sudo reboot`

### 2.3 Enable Required Interfaces
- [ ] `sudo raspi-config`
  - Interface Options → I2C → Enable
  - Interface Options → SPI → Enable
  - Interface Options → Serial Port → disable login shell, enable serial hardware
- [ ] `sudo reboot`

### 2.4 GPIO Library
- [ ] `pip3 install RPi.GPIO --break-system-packages`
- [ ] Test: `python3 -c "import RPi.GPIO as GPIO; print(GPIO.VERSION)"`

---

## PHASE 3 — Project Setup on Pi

### 3.1 Copy Project Files
- [ ] On Pi: `mkdir -p ~/auto_fire_bot`
- [ ] Copy all project files via SCP or clone from repo:
  - `scp -r auto_fire_bot/ pi@<hostname>.local:~/`
- [ ] Verify structure:
  ```
  auto_fire_bot/
  ├── main.py
  ├── TODO.md
  ├── requirements.txt
  ├── modules/
  │   ├── __init__.py
  │   ├── config.py
  │   ├── gpio_control.py
  │   ├── ir_sensor.py
  │   ├── ultrasonic.py
  │   ├── motor_control.py
  │   ├── servo_control.py
  │   ├── pump_control.py
  │   ├── fire_logic.py
  │   ├── logger.py
  │   └── mock_gpio.py
  ├── tests/
  │   ├── test_sensors.py
  │   ├── test_motors.py
  │   └── test_pump_servo.py
  └── logs/   (auto-created)
  ```

### 3.2 Install Dependencies
- [ ] `cd ~/auto_fire_bot`
- [ ] `pip3 install -r requirements.txt --break-system-packages`

### 3.3 GPIO Pin Verification
- [ ] Open `modules/config.py`
- [ ] Cross-check every GPIO number against your actual wiring
- [ ] Fix any mismatches before running any test

---

## PHASE 4 — Component Testing (One by One)

> Always test individual components before running main.py

### 4.1 IR Sensor Test
- [ ] `python3 tests/test_sensors.py`
- [ ] Wave hand near FRONT IR — confirm `front: True` appears
- [ ] Repeat for BACK, LEFT, RIGHT sensors
- [ ] Bring lighter/candle near each sensor — confirm fire detection at 20–30 cm
- [ ] Adjust sensitivity pot on IR board if needed
- [ ] All 4 sensors confirmed working: ✓

### 4.2 Ultrasonic Sensor Test
- [ ] `python3 tests/test_sensors.py`
- [ ] Place hand in front of CENTER sensor — confirm distance reading drops
- [ ] Repeat for LEFT and RIGHT ultrasonic
- [ ] Confirm readings in range 2–200 cm (not stuck at 999)
- [ ] All 3 ultrasonic sensors confirmed working: ✓

### 4.3 Motor Test
- [ ] Lift chassis off ground (wheels in air)
- [ ] `python3 tests/test_motors.py`
- [ ] Confirm FORWARD: all 4 wheels spin forward direction
- [ ] Confirm BACKWARD: all 4 wheels spin backward
- [ ] Confirm TURN LEFT: left wheels backward, right wheels forward
- [ ] Confirm TURN RIGHT: right wheels backward, left wheels forward
- [ ] If any motor spins wrong direction: swap IN1/IN2 (or IN3/IN4) wires on L298N
- [ ] All motor directions confirmed: ✓

### 4.4 Servo + Pump Test
- [ ] `python3 tests/test_pump_servo.py`
- [ ] Confirm servo moves center → left → right → center
- [ ] Confirm pump activates for 2 seconds (hear/feel water flow)
- [ ] Check for leaks in tubing connections
- [ ] Servo and pump confirmed working: ✓

---

## PHASE 5 — Integration & Full Test

### 5.1 First Full Run (No Fire)
- [ ] Place bot on flat floor with clear space (2m × 2m minimum)
- [ ] `python3 main.py`
- [ ] Confirm bot enters PATROL state and moves forward
- [ ] Place an object 15 cm in front — confirm bot stops and avoids
- [ ] Watch logs in terminal for state transitions
- [ ] Stop with Ctrl+C — confirm clean shutdown message

### 5.2 Fire Detection Run (Use Candle / Lighter)
- [ ] Safety: keep fire extinguisher nearby, test on non-flammable surface
- [ ] `python3 main.py`
- [ ] Place lit candle 50 cm to the LEFT of bot
- [ ] Confirm state: PATROL → ORIENTING → APPROACH → SUPPRESS
- [ ] Confirm servo aims toward fire, pump activates
- [ ] Blow candle out mid-run — confirm pump stops, bot returns to PATROL
- [ ] Repeat test with candle in FRONT, RIGHT, BACK directions

### 5.3 Obstacle + Fire Combined Test
- [ ] Place obstacle between bot and candle
- [ ] Confirm bot detects obstacle, reroutes, then approaches fire
- [ ] Confirm pump activates after successful navigation

---

## PHASE 6 — Tuning & Fixes

### 6.1 Threshold Tuning
- [ ] Adjust `OBSTACLE_DISTANCE_CM` in config.py if bot stops too early/late
- [ ] Adjust `MOTOR_SPEED` if bot moves too fast or too slow
- [ ] Adjust `TURN_DURATION_S` if turns overshoot or undershoot
- [ ] Adjust `PUMP_RUN_DURATION_S` based on water flow rate

### 6.2 IR Sensor Sensitivity
- [ ] Fine-tune IR sensitivity pot so detection range is 30–40 cm
- [ ] Ensure ambient light does not trigger false positives
- [ ] If false triggers occur indoors: add cardboard shade above IR sensors

### 6.3 Motor Speed Balance
- [ ] If bot drifts left/right during forward: adjust ENA vs ENB PWM duty
- [ ] Add `speed_left` / `speed_right` params to `MotorControl.forward()` if needed

---

## PHASE 7 — Auto-Start on Boot (Optional)

- [ ] Create systemd service file:
  `sudo nano /etc/systemd/system/firebot.service`
  ```
  [Unit]
  Description=Auto Fire Bot
  After=multi-user.target

  [Service]
  ExecStart=/usr/bin/python3 /home/pi/auto_fire_bot/main.py
  WorkingDirectory=/home/pi/auto_fire_bot
  Restart=on-failure
  User=pi

  [Install]
  WantedBy=multi-user.target
  ```
- [ ] `sudo systemctl daemon-reload`
- [ ] `sudo systemctl enable firebot.service`
- [ ] `sudo systemctl start firebot.service`
- [ ] `sudo systemctl status firebot.service` — confirm active/running
- [ ] Reboot Pi and confirm bot auto-starts

---

## PHASE 8 — Documentation & Submission

- [ ] Take photos of completed wiring (top view, side view)
- [ ] Record demo video: patrol → fire detection → suppression
- [ ] Fill in circuit diagram with actual GPIO pin numbers used
- [ ] Write component list with quantities and costs
- [ ] Prepare project report / presentation slides
- [ ] Test in front of guide (MRS. K. RAVINDER) — demo run

---

## Quick Reference — GPIO Pin Map

| Component          | Signal     | GPIO Pin |
|--------------------|------------|----------|
| IR Front           | OUT        | 17       |
| IR Back            | OUT        | 27       |
| IR Left            | OUT        | 22       |
| IR Right           | OUT        | 23       |
| US Left            | TRIG       | 5        |
| US Left            | ECHO       | 6        |
| US Center          | TRIG       | 13       |
| US Center          | ECHO       | 19       |
| US Right           | TRIG       | 26       |
| US Right           | ECHO       | 21       |
| Motor IN1 (L fwd)  | DIR        | 24       |
| Motor IN2 (L bwd)  | DIR        | 25       |
| Motor IN3 (R fwd)  | DIR        | 8        |
| Motor IN4 (R bwd)  | DIR        | 7        |
| Motor ENA (L spd)  | PWM        | 12       |
| Motor ENB (R spd)  | PWM        | 16       |
| Servo (nozzle)     | PWM signal | 18       |
| Relay (pump)       | IN         | 4        |

---

## Notes
- US ECHO pins output 5V — always use voltage divider before connecting to Pi GPIO (max 3.3V)
- Common GND between Pi and motor battery is mandatory
- Never run pump dry — always have water in reservoir before testing
- If Pi reboots when motors start: power Pi from separate supply, not L298N 5V reg
