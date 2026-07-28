# Local TTS Server

This directory contains the local Text-to-Speech (TTS) service used by CHIMI.

## Responsibilities

- Receive text from n8n
- Generate speech using Edge TTS
- Save generated audio
- Return the audio file path

## Technologies

- Python
- Edge TTS

## Requirements

Install the required Python packages:

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```