"""
servo_control.py — Servo motor for nozzle direction.
Uses GPIO18 (hardware PWM). Duty cycle maps to angle.
"""
import time
import logging
try:
    import RPi.GPIO as GPIO
except ImportError:
    from modules import mock_gpio as GPIO

logger = logging.getLogger("servo_control")

class ServoControl:
    # Standard servo: 50 Hz, duty 2–12% maps to 0–180 degrees
    FREQ    = 50
    MIN_DC  = 2.0
    MAX_DC  = 12.0

    def __init__(self, pin):
        self.pin = pin
        GPIO.setup(pin, GPIO.OUT)
        self.pwm = GPIO.PWM(pin, self.FREQ)
        self.pwm.start(self._angle_to_dc(90))
        self._current_angle = 90
        logger.debug(f"Servo on GPIO{pin}, centred at 90°")

    def _angle_to_dc(self, angle):
        """Convert 0–180° to duty cycle 2–12%."""
        return self.MIN_DC + (angle / 180.0) * (self.MAX_DC - self.MIN_DC)

    def set_angle(self, angle):
        angle = max(0, min(180, angle))
        self.pwm.ChangeDutyCycle(self._angle_to_dc(angle))
        self._current_angle = angle
        time.sleep(0.3)   # wait for servo to reach position
        logger.debug(f"Servo angle → {angle}°")

    def center(self):  self.set_angle(90)
    def left(self):    self.set_angle(45)
    def right(self):   self.set_angle(135)

    def aim_for_direction(self, direction):
        mapping = {"front": 90, "left": 45, "right": 135, "back": 90}
        self.set_angle(mapping.get(direction, 90))
