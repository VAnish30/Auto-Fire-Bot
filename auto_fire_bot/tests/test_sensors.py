"""
test_sensors.py — Quick manual test to verify all sensors read correctly.
Run on the Pi: python3 tests/test_sensors.py
"""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from modules.config import Config
from modules.gpio_control import GPIOControl
from modules.ir_sensor import IRSensor
from modules.ultrasonic import UltrasonicSensor

gpio = GPIOControl()

ir = IRSensor(Config.IR_FRONT, Config.IR_BACK, Config.IR_LEFT, Config.IR_RIGHT)

us = [
    UltrasonicSensor(Config.US_LEFT_TRIG,   Config.US_LEFT_ECHO,   "left"),
    UltrasonicSensor(Config.US_CENTER_TRIG, Config.US_CENTER_ECHO, "center"),
    UltrasonicSensor(Config.US_RIGHT_TRIG,  Config.US_RIGHT_ECHO,  "right"),
]

print("=== Sensor Test — Ctrl+C to stop ===")
try:
    while True:
        ir_data = ir.read_all()
        print(f"IR  → {ir_data}")
        for s in us:
            d = s.get_distance_cm()
            print(f"US [{s.name}] → {d} cm")
        print("─" * 40)
        time.sleep(1)
except KeyboardInterrupt:
    gpio.cleanup()
    print("Test ended.")
