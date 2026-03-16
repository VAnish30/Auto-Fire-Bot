"""
gpio_control.py — Sets up RPi.GPIO and handles final cleanup.
"""
import logging
try:
    import RPi.GPIO as GPIO
except ImportError:
    from modules import mock_gpio as GPIO

logger = logging.getLogger("gpio_control")

class GPIOControl:
    def __init__(self):
        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)
        logger.info("GPIO initialised (BCM mode).")

    def cleanup(self):
        GPIO.cleanup()
        logger.info("GPIO cleanup complete.")
