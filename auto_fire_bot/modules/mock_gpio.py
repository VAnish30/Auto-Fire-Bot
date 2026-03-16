"""
mock_gpio.py — Fake RPi.GPIO for development/testing on a non-Pi machine.
All reads return HIGH (no fire, no obstacle) by default.
"""
BCM = "BCM"
IN  = "IN"
OUT = "OUT"
HIGH = 1
LOW  = 0
_pin_values = {}

def setmode(mode): pass
def setwarnings(flag): pass
def setup(pin, mode, initial=HIGH): _pin_values[pin] = initial
def output(pin, value): _pin_values[pin] = value
def input(pin): return _pin_values.get(pin, HIGH)
def cleanup(): _pin_values.clear()

class PWM:
    def __init__(self, pin, freq): self.pin = pin
    def start(self, dc): pass
    def ChangeDutyCycle(self, dc): pass
    def ChangeFrequency(self, f): pass
    def stop(self): pass
