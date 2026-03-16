"""
ir_sensor.py — Reads 4 directional IR flame sensors.
Most digital IR modules: LOW = fire detected, HIGH = no fire.
"""
import logging
try:
    import RPi.GPIO as GPIO
except ImportError:
    from modules import mock_gpio as GPIO

logger = logging.getLogger("ir_sensor")

class IRSensor:
    PRIORITY = ["front", "left", "right", "back"]

    def __init__(self, pin_front, pin_back, pin_left, pin_right):
        self.pins = {
            "front": pin_front,
            "back":  pin_back,
            "left":  pin_left,
            "right": pin_right,
        }
        for name, pin in self.pins.items():
            GPIO.setup(pin, GPIO.IN)
            logger.debug(f"IR '{name}' on GPIO{pin}")

    def read_all(self):
        """Returns dict {direction: bool} — True means fire detected."""
        return {d: (GPIO.input(p) == GPIO.LOW) for d, p in self.pins.items()}

    def any_fire(self):
        return any(self.read_all().values())

    def fire_direction(self):
        """Returns highest-priority direction with fire, or None."""
        readings = self.read_all()
        for d in self.PRIORITY:
            if readings[d]:
                logger.info(f"Fire detected — direction: {d}")
                return d
        return None
