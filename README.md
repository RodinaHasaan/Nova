# Nova

Nova is a humanoid robot, currently in development, designed to hear speech
and translate it into American Sign Language (ASL) with its arms and fingers.

## Planned pipeline
Speech → Text → Sign words → Joint movements → Servos

## Hardware
- Raspberry Pi 4 (main controller)
- 2 Arduinos (motor control over USB serial)
- 20 servo motors (arms and fingers)
- Microphone and webcam

## Software
- Ubuntu Server 22.04 and ROS 2 Humble
- MediaPipe for extracting hand and arm movements from sign videos (planned)

## Status
🚧 Work in progress. Starting with a small vocabulary of signs.
