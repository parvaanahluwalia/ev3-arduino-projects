#!/usr/bin/env python3
"""
ULTRASONIC EXPLORER BOT
LEGO EV3, written in Python with the ev3dev2 library

What it is about:
This robot drives around by itself and shows the distance ahead on
its screen. If something is closer than 15 cm, it stops, says
"Object too close!", turns away and carries on.

Ports:
    Any input - ultrasonic (distance) sensor, found automatically
    Output A  - left wheel motor
    Output B  - right wheel motor
"""

# ---------- 1. IMPORTS ----------
# These lines bring in the tools for waiting, the screen, the motors,
# the distance sensor and the speaker.
from time import sleep

import ev3dev2.fonts as fonts
from ev3dev2.display import Display
from ev3dev2.motor import MoveTank, OUTPUT_A, OUTPUT_B
from ev3dev2.sensor.lego import UltrasonicSensor
from ev3dev2.sound import Sound

# ---------- 2. SETUP ----------
# Each part of the robot gets a short name to use in the code.
eyes = UltrasonicSensor()
disp = Display()
sound = Sound()
robot = MoveTank(OUTPUT_A, OUTPUT_B)  # left wheel, right wheel

# ---------- 3. MAIN LOOP ----------
# This part repeats forever: measure, show the distance, then decide.
while True:
    distance = eyes.distance_centimeters

    # ---------- 4. SHOW THE DISTANCE ----------
    # True clears the old number, and 10, 10 is the position on the screen.
    # Nothing appears until update() is called.
    disp.text_pixels(str(distance), True, 10, 10, font=fonts.load("helvB24"))
    disp.update()

    # ---------- 5. TOO CLOSE ----------
    # Stop and give a warning. Then only the right wheel reverses
    # for 1 second, which turns the robot in a new direction.
    if distance < 15:
        robot.on(0, 0)
        sound.speak("Object too close!")
        robot.on(0, -100)
        sleep(1)

    # ---------- 6. PATH IS CLEAR ----------
    # Nothing is close, so drive forward at half speed.
    else:
        robot.on(50, 50)
