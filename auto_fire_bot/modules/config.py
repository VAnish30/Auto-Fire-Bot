"""
config.py — Central pin assignments and tunable constants.
Change GPIO numbers here to match your wiring.
"""

class Config:

    # ── IR Sensors (4x) ─────────────────────────────────────────────
    # Digital output: LOW = fire detected, HIGH = no fire
    IR_FRONT = 17
    IR_BACK  = 27
    IR_LEFT  = 22
    IR_RIGHT = 23

    # ── Ultrasonic HC-SR04 (3x, all front-facing) ───────────────────
    US_LEFT_TRIG   = 5
    US_LEFT_ECHO   = 6
    US_CENTER_TRIG = 13
    US_CENTER_ECHO = 19
    US_RIGHT_TRIG  = 26
    US_RIGHT_ECHO  = 21

    # ── L298N Motor Driver ───────────────────────────────────────────
    MOTOR_IN1 = 24   # Left motors direction A
    MOTOR_IN2 = 25   # Left motors direction B
    MOTOR_IN3 = 8    # Right motors direction A
    MOTOR_IN4 = 7    # Right motors direction B
    MOTOR_ENA = 12   # PWM speed left  (hardware PWM capable)
    MOTOR_ENB = 16   # PWM speed right

    # ── Servo Motor (nozzle aim) ─────────────────────────────────────
    SERVO_PIN = 18   # GPIO18 — hardware PWM

    # ── Water Pump via Relay ─────────────────────────────────────────
    RELAY_PIN = 4    # HIGH = relay ON = pump runs

    # ── Thresholds & Timing ──────────────────────────────────────────
    OBSTACLE_DISTANCE_CM  = 20    # reroute if any ultrasonic reads below this
    MOTOR_SPEED           = 60    # PWM duty cycle 0–100
    TURN_DURATION_S       = 0.5
    PUMP_RUN_DURATION_S   = 5     # spray duration per cycle
    LOOP_DELAY            = 0.05  # main loop tick (seconds)

    # ── Servo angles (degrees) ────────────────────────────────────────
    SERVO_CENTER = 90
    SERVO_LEFT   = 45
    SERVO_RIGHT  = 135
