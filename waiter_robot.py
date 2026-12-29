#!/usr/bin/env python3
"""
WAITER ROBOT
LEGO EV3, written in Python with the ev3dev2 library

What it is about:
This robot drives forward until something is 20 cm away or closer.
Then it stops, says "Object detected", moves its grabber one way
and back, and reverses away.

Ports:
    Input 2   - ultrasonic (distance) sensor
    Output C  - left wheel motor
    Output B  - right wheel motor
    Output D  - grabber motor (large)
"""

# ---------- 1. IMPORTS ----------
# These lines bring in the tools for waiting, the motors,
# the distance sensor and the speaker.
from time import sleep

from ev3dev2.motor import LargeMotor, MoveTank, OUTPUT_B, OUTPUT_C, OUTPUT_D
from ev3dev2.sensor import INPUT_2
from ev3dev2.sensor.lego import UltrasonicSensor
from ev3dev2.sound import Sound

# ---------- 2. SETUP ----------
# Each part of the robot gets a short name to use in the code.
# The beep shows that the program has started.
eyes = UltrasonicSensor(INPUT_2)
s = Sound()
s.beep()
bot = MoveTank(OUTPUT_C, OUTPUT_B)  # left wheel, right wheel
d = LargeMotor(OUTPUT_D)

# ---------- 3. MAIN LOOP ----------
# This part repeats forever: measure the distance, then decide what to do.
while True:
    distance = eyes.distance_centimeters

    # ---------- 4. PATH IS CLEAR ----------
    # Nothing within 20 cm, so drive forward at 50% speed.
    if distance > 20:
        bot.on(50, 50)

    # ---------- 5. OBJECT DETECTED ----------
    # Stop, say so, move the grabber one way and back,
    # then reverse for 1 second. Negative speeds mean backwards.
    else:
        bot.off()
        s.speak("Object detected")
        d.on_for_seconds(75, 0.1)
        d.on_for_seconds(-75, 0.1)
        bot.on_for_seconds(-50, -50, 1)
        sleep(0.5)
