"""
ultrasonic.py — HC-SR04 ultrasonic distance sensor.
One instance per sensor (3 total, all front-facing).
"""
import time
import logging
try:
    import RPi.GPIO as GPIO
except ImportError:
    from modules import mock_gpio as GPIO

logger = logging.getLogger("ultrasonic")

SPEED_OF_SOUND_CM_S = 34300  # cm/s at ~20°C

class UltrasonicSensor:
    def __init__(self, trig, echo, name="us"):
        self.trig = trig
        self.echo = echo
        self.name = name
        GPIO.setup(trig, GPIO.OUT)
        GPIO.setup(echo, GPIO.IN)
        GPIO.output(trig, GPIO.LOW)
        time.sleep(0.05)   # allow sensor to settle
        logger.debug(f"Ultrasonic '{name}' TRIG=GPIO{trig} ECHO=GPIO{echo}")

    def get_distance_cm(self):
        """
        Sends a 10µs pulse and measures echo time.
        Returns distance in cm, or 999 on timeout.
        """
        GPIO.output(self.trig, GPIO.HIGH)
        time.sleep(0.00001)   # 10 µs pulse
        GPIO.output(self.trig, GPIO.LOW)

        timeout = time.time() + 0.04  # 40 ms max wait

        # Wait for echo to go HIGH
        pulse_start = time.time()
        while GPIO.input(self.echo) == GPIO.LOW:
            pulse_start = time.time()
            if time.time() > timeout:
                return 999

        # Wait for echo to go LOW
        pulse_end = time.time()
        while GPIO.input(self.echo) == GPIO.HIGH:
            pulse_end = time.time()
            if time.time() > timeout:
                return 999

        duration = pulse_end - pulse_start
        distance = (duration * SPEED_OF_SOUND_CM_S) / 2
        return round(distance, 1)

    def is_obstacle(self, threshold_cm):
        d = self.get_distance_cm()
        logger.debug(f"{self.name}: {d} cm")
        return d < threshold_cm
