# EV3 and Arduino Projects

Four small robotics projects: three LEGO EV3 robots in Python, and a piano on an Arduino. The touch-control robot was a school project, and the other three come from my robotics sessions at RoboGenius.

| Project | Hardware | What it does |
|---|---|---|
| [Touch-control robot](touch_control_robot.py) | LEGO EV3 | Drives by remote control and carries bottles along a set route |
| [Ultrasonic explorer](ultrasonic_explorer.py) | LEGO EV3 | Drives by itself and turns away from obstacles |
| [Waiter robot](waiter_robot.py) | LEGO EV3 | Drives up to an object, moves its grabber and backs away |
| [Six-key piano](six_key_piano.ino) | Arduino Uno R4 | Plays six notes using touch sensors as keys |

## Touch-control robot

I made this robot as a school project. Its task was to follow a marked route, pick up a bottle at point A and leave it at point B. I controlled it with four touch sensors.

Touch sensor 1 runs the left wheel and touch sensor 2 runs the right wheel. Pressing both drives forward, and pressing one turns the robot. Touch sensors 3 and 4 move the grabber in opposite directions, to grab a bottle or let it go.

**What went wrong and how I fixed it:** this robot took the longest to get working, because it had by far the most complex code. The part that kept going wrong was driving forward. I could have added a third button for it, but that would have made the controller uncomfortable to use. Then I realised that if one button moves one wheel and a second button moves the other, pressing both together makes the robot go forward.

- **Ports:** touch sensors on inputs 1 to 4, wheels on A (left) and B (right), medium motor for the grabber on C
- **Limit:** the grabber only moves while the robot is not being driven

## Ultrasonic explorer

The robot measures the distance ahead and shows it on its screen. If something is closer than 15 cm, it stops, says "Object too close!" and reverses one wheel for a second. This points it in a new direction.

**How the code solves it:** the robot has to get away from an obstacle and also face a new way. It stops first, then reverses only one wheel, which does both in a single move.

**What went wrong and how I fixed it:** a couple of times the robot turned the wrong way and nearly tipped over and fell off the table. I fixed it by changing the wheel speeds in the code, so that it turned the other way.

**Why 15 cm:** the robot is meant to explore its surroundings. 15 cm is far enough away to stop it getting stuck, but close enough to let it explore as much as possible.

- **Ports:** ultrasonic sensor on any input, wheels on A (left) and B (right)
- **Limit:** it always turns the same way, even if the other side is clearer

## Waiter robot

The robot drives forward until something is 20 cm away or closer. It stops, says "Object detected", moves its grabber one way and back, then reverses for a second.

**How the code solves it:** the grabber should only move when the robot is standing still. The code stops the wheels first, runs the grabber for the same time in each direction, and only then reverses.

- **Ports:** ultrasonic sensor on input 2, wheels on C (left) and B (right), grabber motor on D
- **Limit:** it reverses in a straight line, so it will drive up to the same object again

## Six-key piano

Each touch sensor plays one note: C, D, E, F, G or A, starting from middle C.

**How the code solves it:** the Arduino needs a clear signal from each key. Its built-in pull-up resistors hold every key pin HIGH, so a press shows up as LOW and plays the matching note.

- **Pins:** keys on 3, 2, 11, 10, 9 and 8 (C to A), buzzer on 6
- **Buzzer:** use a passive buzzer, because an active one only makes its own fixed tone
- **Limit:** it plays one note at a time, so it cannot play chords

## How to run them

**EV3 robots:** these need an EV3 brick running [ev3dev](https://www.ev3dev.org/) with the `ev3dev2` Python library. Copy the `.py` file to the brick, make it executable with `chmod +x`, and start it from the brick's file browser.

**Piano:** open `six_key_piano.ino` in the Arduino IDE. If it offers to put the file in its own folder, click OK. Then choose your Uno R4 board and upload.

## Testing

The tidied versions here have been checked in simulation, but not yet run on the real hardware.

## Credits

The touch-control robot was a separate school project. The other three began in my robotics sessions at RoboGenius. I wrote the original programs in 2025–26, and later used Claude to help tidy the code, comments and this README, and to rewrite the piano sketch.
