"""
test_motors.py — Step through forward/backward/left/right/stop.
Run on the Pi: python3 tests/test_motors.py
"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from modules.config import Config
from modules.gpio_control import GPIOControl
from modules.motor_control import MotorControl

gpio = GPIOControl()
m = MotorControl(Config.MOTOR_IN1, Config.MOTOR_IN2,
                 Config.MOTOR_IN3, Config.MOTOR_IN4,
                 Config.MOTOR_ENA, Config.MOTOR_ENB)
m.set_speed(50)

for action, fn in [("FORWARD",  m.forward),
                   ("BACKWARD", m.backward),
                   ("TURN LEFT", m.turn_left),
                   ("TURN RIGHT",m.turn_right),
                   ("STOP",      m.stop)]:
    print(f"Testing: {action}")
    fn()
    time.sleep(1.5)

gpio.cleanup()
print("Motor test done.")
