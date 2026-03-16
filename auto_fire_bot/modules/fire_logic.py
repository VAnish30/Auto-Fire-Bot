"""
fire_logic.py — Core state machine for the Auto Fire Bot.

States:
  PATROL    → Moving and scanning for fire
  ORIENTING → Turning to face fire direction
  APPROACH  → Moving toward fire, avoiding obstacles
  SUPPRESS  → Stopped, pump on, extinguishing fire
  RETREAT   → Backing off if stuck / obstacle all sides
"""
import time
import logging
from modules.config import Config

logger = logging.getLogger("fire_logic")


class State:
    PATROL    = "PATROL"
    ORIENTING = "ORIENTING"
    APPROACH  = "APPROACH"
    SUPPRESS  = "SUPPRESS"
    RETREAT   = "RETREAT"


class FireLogic:
    def __init__(self, ir, ultrasonics, motors, servo, pump):
        self.ir          = ir
        self.ultrasonics = ultrasonics   # [left, center, right]
        self.motors      = motors
        self.servo       = servo
        self.pump        = pump
        self.state       = State.PATROL
        self.fire_dir    = None
        self.motors.set_speed(Config.MOTOR_SPEED)
        logger.info(f"FireLogic ready. Initial state: {self.state}")

    # ── Main tick ────────────────────────────────────────────────────
    def run_cycle(self):
        if   self.state == State.PATROL:    self._patrol()
        elif self.state == State.ORIENTING: self._orient()
        elif self.state == State.APPROACH:  self._approach()
        elif self.state == State.SUPPRESS:  self._suppress()
        elif self.state == State.RETREAT:   self._retreat()

    # ── States ───────────────────────────────────────────────────────
    def _patrol(self):
        direction = self.ir.fire_direction()
        if direction:
            self.fire_dir = direction
            self.motors.stop()
            self._transition(State.ORIENTING)
            return
        if self._obstacle_ahead():
            self._avoid_obstacle()
        else:
            self.motors.forward()

    def _orient(self):
        """Rotate chassis until fire is in front."""
        if self.fire_dir == "front":
            self._transition(State.APPROACH)
        elif self.fire_dir == "left":
            self.motors.turn_left()
            time.sleep(Config.TURN_DURATION_S)
            self.motors.stop()
        elif self.fire_dir == "right":
            self.motors.turn_right()
            time.sleep(Config.TURN_DURATION_S)
            self.motors.stop()
        elif self.fire_dir == "back":
            self.motors.turn_right()
            time.sleep(Config.TURN_DURATION_S * 2)
            self.motors.stop()

        # Re-read after turning
        new_dir = self.ir.fire_direction()
        if new_dir == "front" or new_dir is None:
            self.servo.center()
            self._transition(State.APPROACH)
        else:
            self.fire_dir = new_dir

    def _approach(self):
        """Move toward fire; stop if front IR still strong."""
        if not self.ir.any_fire():
            # Lost fire — go back to patrol
            logger.info("Fire lost during approach. Returning to patrol.")
            self._transition(State.PATROL)
            return

        if self._obstacle_ahead():
            self._avoid_obstacle()
            return

        # Still fire and no obstacle — check if we are close enough
        center_dist = self.ultrasonics[1].get_distance_cm()
        if center_dist < Config.OBSTACLE_DISTANCE_CM:
            # Something very close — likely the fire source
            self.motors.stop()
            self.servo.aim_for_direction("front")
            self._transition(State.SUPPRESS)
        else:
            self.motors.forward()

    def _suppress(self):
        """Spray water until fire is out."""
        logger.info("Suppressing fire — pump ON.")
        self.pump.spray(Config.PUMP_RUN_DURATION_S)

        if self.ir.any_fire():
            logger.info("Fire still detected — spraying again.")
            # stay in SUPPRESS for next cycle
        else:
            logger.info("Fire extinguished! Returning to patrol.")
            self.servo.center()
            self._transition(State.PATROL)

    def _retreat(self):
        self.motors.backward()
        time.sleep(0.5)
        self.motors.turn_right()
        time.sleep(Config.TURN_DURATION_S)
        self.motors.stop()
        self._transition(State.PATROL)

    # ── Helpers ──────────────────────────────────────────────────────
    def _obstacle_ahead(self):
        return any(s.is_obstacle(Config.OBSTACLE_DISTANCE_CM) for s in self.ultrasonics)

    def _avoid_obstacle(self):
        left_d   = self.ultrasonics[0].get_distance_cm()
        right_d  = self.ultrasonics[2].get_distance_cm()
        self.motors.stop()
        if left_d > right_d:
            self.motors.turn_left()
        else:
            self.motors.turn_right()
        time.sleep(Config.TURN_DURATION_S)
        self.motors.stop()

    def _transition(self, new_state):
        logger.info(f"State: {self.state} → {new_state}")
        self.state = new_state
