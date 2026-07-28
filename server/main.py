import edge_tts
import uuid
import os
import numpy as np
import librosa
import soundfile as sf
from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles

app = FastAPI()

AUDIO_DIR = "audio"
os.makedirs(AUDIO_DIR, exist_ok=True)

app.mount("/audio", StaticFiles(directory=AUDIO_DIR), name="audio")


# ===============================
# MOOD CONFIG
# ===============================

MOOD_CONFIG = {
    "neutral":  {"pitch": 0,  "rate": "-5%", "vib_depth": 0.001, "vib_freq": 6,  "bits": 8},
    "happy":    {"pitch": 3,  "rate": "+5%", "vib_depth": 0.003, "vib_freq": 8,  "bits": 7},
    "sad":      {"pitch": -2, "rate": "-15%","vib_depth": 0.0008,"vib_freq": 4,  "bits": 8},
    "angry":    {"pitch": 1,  "rate": "+10%","vib_depth": 0.004, "vib_freq": 12, "bits": 6},
    "confused": {"pitch": 0,  "rate": "-2%", "vib_depth": 0.005, "vib_freq": 5,  "bits": 7},
    "sleep":    {"pitch": -3, "rate": "-25%","vib_depth": 0.0005,"vib_freq": 3,  "bits": 8},
    "chill":    {"pitch": -1, "rate": "-8%", "vib_depth": 0.001, "vib_freq": 5,  "bits": 8},
}


class TTSRequest(BaseModel):
    text: str
    mood: str = "neutral"
    pixel: bool = True


@app.post("/tts")
async def tts(req: TTSRequest, request: Request):

    mood = req.mood.lower()
    if mood not in MOOD_CONFIG:
        mood = "neutral"

    config = MOOD_CONFIG[mood]

    filename_raw = f"{uuid.uuid4()}_raw.wav"
    filename_final = f"{uuid.uuid4()}.wav"

    path_raw = os.path.join(AUDIO_DIR, filename_raw)
    path_final = os.path.join(AUDIO_DIR, filename_final)

    # ===============================
    # Generate Base Voice
    # ===============================

    communicate = edge_tts.Communicate(
        req.text,
        voice="id-ID-GadisNeural",
        rate=config["rate"]
    )

    await communicate.save(path_raw)

    y, sr = librosa.load(path_raw, sr=None, mono=True)

    # ===============================
    # Mood Pitch Adjustment
    # ===============================

    if config["pitch"] != 0:
        y = librosa.effects.pitch_shift(y, sr=sr, n_steps=config["pitch"])

    # ===============================
    # Pixel Engine
    # ===============================

    if req.pixel:

        # Bitcrusher
        bits = config["bits"]
        y = np.round(y * (2**bits)) / (2**bits)

        # Vibrato
        t = np.arange(len(y)) / sr
        vibrato = config["vib_depth"] * np.sin(2 * np.pi * config["vib_freq"] * t)
        y = y + vibrato

        # Soft distortion
        y = np.tanh(y * 1.2)

    # ===============================
    # Normalize + Convert Format
    # ===============================

    if np.max(np.abs(y)) != 0:
        y = y / np.max(np.abs(y))

    target_sr = 16000
    if sr != target_sr:
        y = librosa.resample(y, orig_sr=sr, target_sr=target_sr)

    y_int16 = np.int16(y * 32767)

    sf.write(path_final, y_int16, 16000, subtype="PCM_16")

    os.remove(path_raw)

    base_url = str(request.base_url).rstrip("/")

    return {
        "status": "ok",
        "mood": mood,
        "pixel_mode": req.pixel,
        "audio_url": f"{base_url}/audio/{filename_final}"
    }