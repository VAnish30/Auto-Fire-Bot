"""
motor_control.py — L298N dual H-bridge motor driver.
Controls 4 DC motors (2 left, 2 right) via IN1-IN4 + ENA/ENB PWM.
"""
import logging
try:
    import RPi.GPIO as GPIO
except ImportError:
    from modules import mock_gpio as GPIO

logger = logging.getLogger("motor_control")

class MotorControl:
    def __init__(self, in1, in2, in3, in4, ena, enb):
        self.in1, self.in2 = in1, in2
        self.in3, self.in4 = in3, in4

        for pin in [in1, in2, in3, in4]:
            GPIO.setup(pin, GPIO.OUT)
            GPIO.output(pin, GPIO.LOW)

        GPIO.setup(ena, GPIO.OUT)
        GPIO.setup(enb, GPIO.OUT)

        self.pwm_a = GPIO.PWM(ena, 1000)
        self.pwm_b = GPIO.PWM(enb, 1000)
        self.pwm_a.start(0)
        self.pwm_b.start(0)
        self._speed = 0
        logger.debug("MotorControl initialised.")

    def set_speed(self, speed):
        """speed: 0–100 (duty cycle)"""
        self._speed = max(0, min(100, speed))
        self.pwm_a.ChangeDutyCycle(self._speed)
        self.pwm_b.ChangeDutyCycle(self._speed)

    def forward(self, speed=None):
        if speed: self.set_speed(speed)
        GPIO.output(self.in1, GPIO.HIGH); GPIO.output(self.in2, GPIO.LOW)
        GPIO.output(self.in3, GPIO.HIGH); GPIO.output(self.in4, GPIO.LOW)
        logger.debug("Motors: FORWARD")

    def backward(self, speed=None):
        if speed: self.set_speed(speed)
        GPIO.output(self.in1, GPIO.LOW);  GPIO.output(self.in2, GPIO.HIGH)
        GPIO.output(self.in3, GPIO.LOW);  GPIO.output(self.in4, GPIO.HIGH)
        logger.debug("Motors: BACKWARD")

    def turn_left(self, speed=None):
        if speed: self.set_speed(speed)
        GPIO.output(self.in1, GPIO.LOW);  GPIO.output(self.in2, GPIO.HIGH)
        GPIO.output(self.in3, GPIO.HIGH); GPIO.output(self.in4, GPIO.LOW)
        logger.debug("Motors: TURN LEFT")

    def turn_right(self, speed=None):
        if speed: self.set_speed(speed)
        GPIO.output(self.in1, GPIO.HIGH); GPIO.output(self.in2, GPIO.LOW)
        GPIO.output(self.in3, GPIO.LOW);  GPIO.output(self.in4, GPIO.HIGH)
        logger.debug("Motors: TURN RIGHT")

    def stop(self):
        GPIO.output(self.in1, GPIO.LOW); GPIO.output(self.in2, GPIO.LOW)
        GPIO.output(self.in3, GPIO.LOW); GPIO.output(self.in4, GPIO.LOW)
        self.set_speed(0)
        logger.debug("Motors: STOP")
