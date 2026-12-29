#!/usr/bin/env python3
"""
TOUCH-SENSOR CONTROLLED ROBOT
LEGO EV3, written in Python with the ev3dev2 library

What it is about:
This robot is driven along a marked route to pick up a bottle at
point A and leave it at point B. Four touch sensors work like a
remote control. Two of them drive the robot, and the other two move
the grabber.

Controls:
    Sensors 1 and 2 together - drive forward
    Sensor 1 only            - turn right
    Sensor 2 only            - turn left
    Sensor 3                 - grabber moves one way
    Sensor 4                 - grabber moves the other way

Ports:
    Inputs 1-4 - touch sensors
    Output A   - left wheel motor
    Output B   - right wheel motor
    Output C   - medium motor for the grabber
"""

# ---------- 1. IMPORTS ----------
# These lines bring in the tools for the motors, the touch sensors
# and the speaker.
from ev3dev2.motor import MediumMotor, MoveTank, OUTPUT_A, OUTPUT_B, OUTPUT_C
from ev3dev2.sensor import INPUT_1, INPUT_2, INPUT_3, INPUT_4
from ev3dev2.sensor.lego import TouchSensor
from ev3dev2.sound import Sound

# ---------- 2. START SIGNAL ----------
# Two beeps show that the program has started.
sound = Sound()
sound.beep()
sound.beep()

# ---------- 3. SETUP ----------
# Each sensor and motor gets a short name to use in the code.
T1 = TouchSensor(INPUT_1)
T2 = TouchSensor(INPUT_2)
T3 = TouchSensor(INPUT_3)
T4 = TouchSensor(INPUT_4)

mm = MediumMotor(OUTPUT_C)
robot = MoveTank(OUTPUT_A, OUTPUT_B)  # left wheel, right wheel

# ---------- 4. MAIN LOOP ----------
# This part repeats forever, so the robot reacts whenever a sensor is pressed.
while True:

    # ---------- 5. DRIVING ----------
    # Sensor 1 runs the left wheel and sensor 2 runs the right wheel.
    # Both go straight, one alone turns, and neither stops the robot.
    if T1.is_pressed and T2.is_pressed:
        robot.on(50, 50)
    elif not T1.is_pressed and not T2.is_pressed:
        robot.on(0, 0)
    elif T1.is_pressed and not T2.is_pressed:
        robot.on(50, 0)
    elif not T1.is_pressed and T2.is_pressed:
        robot.on(0, 50)

    # ---------- 6. GRABBER ----------
    # Sensors 3 and 4 only work while the robot is not being driven.
    # Each move turns the motor 50 degrees at 35% speed.
    # Holding the sensor down repeats the move.
    # A negative speed turns it the other way.
    if not T1.is_pressed and not T2.is_pressed and T3.is_pressed:
        mm.on_for_degrees(35, 50)
    elif not T1.is_pressed and not T2.is_pressed and not T3.is_pressed and T4.is_pressed:
        mm.on_for_degrees(-35, 50)
