"""
pump_control.py — Relay-switched water pump.
Relay pin HIGH = relay closes = pump runs.
"""
import time
import logging
try:
    import RPi.GPIO as GPIO
except ImportError:
    from modules import mock_gpio as GPIO

logger = logging.getLogger("pump_control")

class PumpControl:
    def __init__(self, relay_pin):
        self.pin = relay_pin
        GPIO.setup(relay_pin, GPIO.OUT)
        GPIO.output(relay_pin, GPIO.LOW)   # pump OFF at startup
        logger.debug(f"Pump relay on GPIO{relay_pin}, initially OFF.")

    def on(self):
        GPIO.output(self.pin, GPIO.HIGH)
        logger.info("Pump ON — spraying water.")

    def off(self):
        GPIO.output(self.pin, GPIO.LOW)
        logger.info("Pump OFF.")

    def spray(self, duration_s):
        """Turn pump on for a fixed duration, then off."""
        self.on()
        time.sleep(duration_s)
        self.off()

    @property
    def is_running(self):
        return GPIO.input(self.pin) == GPIO.HIGH
