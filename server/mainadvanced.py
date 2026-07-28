import edge_tts
import uuid
import os
import numpy as np
import librosa
import soundfile as sf
from scipy.signal import lfilter
from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles

app = FastAPI()

AUDIO_DIR = "audio_adv"
os.makedirs(AUDIO_DIR, exist_ok=True)

app.mount("/audio", StaticFiles(directory=AUDIO_DIR), name="audio")


class TTSRequest(BaseModel):
    text: str


def high_mid_boost(y, sr):
    # simple high shelf feel
    return y + 0.3 * librosa.effects.preemphasis(y)


def subtle_chorus(y, sr):
    delay = int(0.015 * sr)
    chorus = np.zeros_like(y)
    chorus[delay:] = y[:-delay]
    return y + 0.2 * chorus


def soft_compress(y):
    return np.tanh(y * 1.5)


@app.post("/tts")
async def tts(req: TTSRequest, request: Request):

    filename_raw = f"{uuid.uuid4()}_raw.wav"
    filename_final = f"{uuid.uuid4()}.wav"

    path_raw = os.path.join(AUDIO_DIR, filename_raw)
    path_final = os.path.join(AUDIO_DIR, filename_final)

    communicate = edge_tts.Communicate(
        req.text,
        voice="id-ID-GadisNeural",
        rate="+5%"
    )

    await communicate.save(path_raw)

    y, sr = librosa.load(path_raw, sr=None, mono=True)

    # ===== Cute childlike pitch =====
    y = librosa.effects.pitch_shift(y, sr=sr, n_steps=4)

    # ===== Sonic-era brightness =====
    y = high_mid_boost(y, sr)

    # ===== Micro chorus =====
    y = subtle_chorus(y, sr)

    # ===== Soft compression =====
    y = soft_compress(y)

    # ===== Subtle pixel texture (not harsh) =====
    bits = 7
    y = np.round(y * (2**bits)) / (2**bits)

    # Normalize
    if np.max(np.abs(y)) != 0:
        y = y / np.max(np.abs(y))

    # Convert to 16k mono
    target_sr = 16000
    if sr != target_sr:
        y = librosa.resample(y, orig_sr=sr, target_sr=target_sr)

    y_int16 = np.int16(y * 32767)

    sf.write(path_final, y_int16, 16000, subtype="PCM_16")

    os.remove(path_raw)

    base_url = str(request.base_url).rstrip("/")

    return {
        "status": "ok",
        "mode": "advanced_sonic_style",
        "audio_url": f"{base_url}/audio/{filename_final}"
    }