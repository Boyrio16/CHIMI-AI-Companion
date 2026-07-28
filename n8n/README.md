# n8n Workflow

This directory contains the automation workflow used by CHIMI.

## Responsibilities

- Receive requests from the web interface
- Prepare AI prompts
- Send requests to Google Gemini
- Generate speech using Local TTS
- Publish MQTT messages
- Return responses to the web interface

## Workflow Overview

Web Interface
        │
        ▼
     Webhook
        │
        ▼
 Google Gemini API
        │
        ▼
    Local TTS
        │
        ├────► HTTP Response
        │
        └────► MQTT → ESP32