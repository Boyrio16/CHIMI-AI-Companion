# ESP32 Firmware

This folder contains the firmware for the CHIMI robot.

## Features

- Wi-Fi connection
- MQTT communication
- Audio download
- Audio playback
- Audio file cleanup
- LED Matrix animation
- RGB ear control

## Hardware

- ESP32
- MAX7219 32×32
- WS2812B
- MAX98357A
- Micro SD Card Module# ESP32 Firmware

This folder contains the firmware for the CHIMI robot.

## Features

- Wi-Fi connection
- MQTT communication
- Audio download
- Audio playback
- Audio file cleanup
- LED Matrix animation
- RGB ear control

## Hardware

- ESP32
- MAX7219 32×32
- WS2812B
- MAX98357A
- Micro SD Card Module

## Animation Assets

All facial animations were designed using **Piskel**.

Each animation consists of multiple PNG frames which were converted into byte arrays using **Image2CPP** before being embedded into the ESP32 firmware.

Animation pipeline:

Piskel → PNG Frames → Image2CPP → ESP32 LED Matrix