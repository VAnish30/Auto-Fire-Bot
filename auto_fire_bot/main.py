"""
Auto Fire Bot — Main Entry Point
Hardware: Raspberry Pi 4 (2GB) | IR x4 | Ultrasonic x3 | L298N | Servo | Water Pump + Relay
No camera, no GPS.
"""

import time
import logging
from modules.config import Config
from modules.gpio_control import GPIOControl
from modules.ir_sensor import IRSensor
from modules.ultrasonic import UltrasonicSensor
from modules.motor_control import MotorControl
from modules.servo_control import ServoControl
from modules.pump_control import PumpControl
from modules.fire_logic import FireLogic
from modules.logger import setup_logger


def main():
    setup_logger()
    logger = logging.getLogger("main")
    logger.info("=== Auto Fire Bot Starting ===")

    gpio = GPIOControl()

    ir = IRSensor(
        pin_front=Config.IR_FRONT,
        pin_back=Config.IR_BACK,
        pin_left=Config.IR_LEFT,
        pin_right=Config.IR_RIGHT
    )

    us_left   = UltrasonicSensor(Config.US_LEFT_TRIG,   Config.US_LEFT_ECHO,   "left")
    us_center = UltrasonicSensor(Config.US_CENTER_TRIG, Config.US_CENTER_ECHO, "center")
    us_right  = UltrasonicSensor(Config.US_RIGHT_TRIG,  Config.US_RIGHT_ECHO,  "right")

    motors = MotorControl(
        in1=Config.MOTOR_IN1, in2=Config.MOTOR_IN2,
        in3=Config.MOTOR_IN3, in4=Config.MOTOR_IN4,
        ena=Config.MOTOR_ENA, enb=Config.MOTOR_ENB
    )

    servo = ServoControl(pin=Config.SERVO_PIN)
    pump  = PumpControl(relay_pin=Config.RELAY_PIN)

    bot = FireLogic(
        ir=ir,
        ultrasonics=[us_left, us_center, us_right],
        motors=motors,
        servo=servo,
        pump=pump
    )

    logger.info("All modules initialised. Entering patrol loop.")

    try:
        while True:
            bot.run_cycle()
            time.sleep(Config.LOOP_DELAY)

    except KeyboardInterrupt:
        logger.info("Manual shutdown requested.")
    finally:
        motors.stop()
        pump.off()
        servo.center()
        gpio.cleanup()
        logger.info("GPIO cleaned up. Bot halted.")


if __name__ == "__main__":
    main()
