# Auto Fire Bot

Autonomous fire detection and suppression robot.
Built on Raspberry Pi 4 (2GB).

## Components
- IR Flame Sensors ×4 (front, back, left, right)
- HC-SR04 Ultrasonic Sensors ×3 (front-facing)
- L298N Motor Driver
- DC Motors ×4 with 4-wheel chassis
- Servo Motor (nozzle aim)
- Water Pump + Relay Module

## Run
```bash
python3 main.py
```

## Test individual components
```bash
python3 tests/test_sensors.py
python3 tests/test_motors.py
python3 tests/test_pump_servo.py
```

## Config
All GPIO pins and thresholds are in `modules/config.py`.
