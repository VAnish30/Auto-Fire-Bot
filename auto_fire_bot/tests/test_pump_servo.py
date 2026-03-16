"""
test_pump_servo.py — Verify servo sweep and pump pulse.
Run on the Pi: python3 tests/test_pump_servo.py
"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from modules.config import Config
from modules.gpio_control import GPIOControl
from modules.servo_control import ServoControl
from modules.pump_control import PumpControl

gpio = GPIOControl()
servo = ServoControl(Config.SERVO_PIN)
pump  = PumpControl(Config.RELAY_PIN)

print("Servo: center → left → right → center")
servo.center(); time.sleep(1)
servo.left();   time.sleep(1)
servo.right();  time.sleep(1)
servo.center(); time.sleep(1)

print("Pump: 2 second test spray")
pump.spray(2)

gpio.cleanup()
print("Pump/servo test done.")
