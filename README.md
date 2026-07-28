# CHIMI

<p align="center">
  <img src="assets/images/chimi.png" width="500">
</p>

CHIMI is an AI-powered desktop companion built using ESP32. The system combines AI response generation, text-to-speech synthesis, MQTT communication, LED matrix facial animation, RGB emotion lighting, and a browser-based control interface into a single embedded platform.

## Preview

![CHIMI](assets/chimi.jpg)

## Features

- AI conversation
- Edge TTS voice synthesis
- MQTT communication
- ESP32 controller
- LED Matrix facial animation
- RGB emotion indicator
- Audio download and playback
- SD Card audio storage
- Browser-based web interface

## Tech Stack

### Embedded
- ESP32
- Arduino Framework
- MQTT
- Wi-Fi

### Backend
- n8n
- Google Gemini API
- Edge TTS

### Frontend
- HTML
- CSS
- JavaScript

### Hardware
- MAX7219 32×32 LED Matrix
- WS2812B RGB LED
- MAX98357A Audio Amplifier
- Micro SD Card Module

```
┌──────────────────────────────────────────────┐
│                User Layer                    │
│                                              │
│            Web Interface (HTML)              │
└──────────────────────┬───────────────────────┘
                       │ HTTP
                       ▼
┌──────────────────────────────────────────────┐
│              Application Layer               │
│                                              │
│                 n8n Workflow                 │
│        ├─ Google Gemini API                  │
│        ├─ Local Edge TTS                     │
│        └─ MQTT Publisher                     │
└──────────────────────┬───────────────────────┘
                       │ Wi-Fi
                       ▼
┌──────────────────────────────────────────────┐
│               Embedded Layer                 │
│                                              │
│                  ESP32                       │
│        ├─ LED Matrix                         │
│        ├─ RGB Ears                           │
│        ├─ Audio Playback                     │
│        └─ SD Card                            │
└──────────────────────────────────────────────┘
```

## Project Structure

```
CHIMI
│
├── assets      # Images, GIFs, diagrams
├── docs        # Documentation
├── esp32       # ESP32 source code
├── n8n         # n8n workflow
├── server      # Edge TTS
├── web         # Web Interface
│
├── README.md
├── LICENSE
└── .gitignore
```

## Hardware

| Component | Description |
|-----------|-------------|
| ESP32 | Main Controller |
| MAX7219 | 32×32 LED Matrix Display |
| WS2812B | RGB Ear Indicator |
| MAX98357A | I2S Audio Amplifier |
| Speaker 4Ohm 3W| Voice Output |
| Micro SD Card Module | Audio Storage |

## Software Components

| Component | Function |
|----------|----------|
| n8n | Workflow Automation |
| Edge TTS | Voice Generation |
| Gemini API | AI Response |
| MQTT | Communication Protocol |
| Web Interface | User Interaction |

## System Workflow

### 1. User Request

The user submits a message through the web interface.

↓

### 2. AI Processing

The request is sent to an n8n webhook, where the workflow prepares the prompt and forwards it to the Google Gemini API.

↓

### 3. Response Generation

The AI response is processed and converted into two outputs:

- Text response
- Speech audio using Local Edge TTS

↓

### 4. MQTT Communication

The workflow packages the required data into an MQTT payload and publishes it to the ESP32.

↓

### 5. ESP32 Execution

After receiving the MQTT message, ESP32:

- Downloads the generated audio
- Stores it on the Micro SD Card
- Plays the audio through MAX98357A
- Displays facial animation on the LED Matrix
- Updates RGB ear emotion
- Deletes the audio after playback

## Feature Details

### AI Conversation
Generate contextual responses using Google Gemini.

### Local Text-to-Speech
Convert AI responses into speech using a local Edge TTS service.

### MQTT Communication
Transmit commands and data between the server and ESP32.

### Facial Animation
Display facial expressions on a 32×32 LED Matrix.

### RGB Emotion Indicator
Visualize robot emotions through WS2812B RGB LEDs.

### Audio Playback
Download, store, play, and automatically remove generated audio files.

## Gallery

## Robot Design

| Front | Left |
|-------|------|
| ![](assets/robot_front.jpg) | ![](assets/robot_left.jpg) |

| Right | Back |
|-------|------|
| ![](assets/robot_right.jpg) | ![](assets/robot_behind.jpg) |

### LED Matrix

![Animation](assets/chimisleep.gif)

### Web Interface

![Web](assets/web.png)

### n8n Workflow

![Workflow](assets/workflow.png)

### Hardware Assembly

![Hardware](assets/hardware1.png)
![Hardware](assets/hardware2.png)
![Hardware](assets/wiring.png)

## Acknowledgements

- Google Gemini API
- n8n
- Edge TTS
- ESP32 Arduino Framework

## Project Status

Completed

This project was developed as a personal embedded AI robotics portfolio demonstrating the integration of AI services, embedded systems, and IoT communication.
