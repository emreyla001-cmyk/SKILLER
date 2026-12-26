#!/usr/bin/env python
"""Ses/video → kelime zamanlı transkript (faster-whisper, tamamen yerel).

Kullanim:
  transkript.py --girdi kayit.mp3 --dil tr --model medium --cikti transkript.json

Cikti JSON:
  { "dil": "tr", "model": "medium",
    "bolumler": [ { "baslangic": 0.0, "bitis": 2.4, "metin": "...",
      "kelimeler": [ {"kelime": "...", "baslangic": 0.0, "bitis": 0.4}, ... ] }, ... ] }

Sahne tarafi: window.__altyazilar'a bu JSON enjekte edilir (render.py --altyazi);
draw(t) icindeki sahne, T anini kapsayan bolumu (kelime varsa kelime kelime
vurguyla) cizer.
"""
import argparse
import json
import os
import pathlib
import subprocess
import sys
import wave

# Modeller onbellege indirildi; HF'ye ag cagrisi hic yapma. faster_whisper
# import edilmeden ONCE set edilmeli: huggingface_hub bu degiskeni import
# aninda degerlendiriyor.
os.environ["HF_HUB_OFFLINE"] = "1"
# httpx2, NO_PROXY icindeki "[::1]" (IPv6 loopback) girdisini parse edemiyor;
# istemci kurulurken InvalidURL firlatiyor ve snapshot_download bu hata
# turunu yakalamiyor. Cevrimdisi modda istemciye gerek yok — temizle.
os.environ.pop("NO_PROXY", None)
os.environ.pop("no_proxy", None)

import numpy as np
from faster_whisper import WhisperModel


def ses_cikar(girdi: pathlib.Path, wav: pathlib.Path):
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(girdi),
         "-ar", "16000", "-ac", "1", str(wav)], check=True)


def wav_oku(wav: pathlib.Path) -> np.ndarray:
    """16 kHz mono PCM wav -> float32 numpy (PyAV gerektirmez)."""
    with wave.open(str(wav), "rb") as f:
        if f.getnchannels() != 1 or f.getsampwidth() != 2:
            sys.exit(f"beklenmeyen wav: {f.getnchannels()} kanal, "
                     f"{f.getsampwidth() * 8} bit")
        veri = f.readframes(f.getnframes())
    return np.frombuffer(veri, dtype=np.int16).astype(np.float32) / 32768.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--girdi", required=True)
    ap.add_argument("--dil", default="tr")
    ap.add_argument("--model", default="medium")
    ap.add_argument("--cikti", required=True)
    a = ap.parse_args()

    girdi = pathlib.Path(a.girdi).resolve()
    if not girdi.exists():
        sys.exit(f"girdi yok: {girdi}")
    if girdi.suffix.lower() != ".wav":
        wav = girdi.with_suffix(".wav")
        print("ses cikariliyor (ffmpeg)...", flush=True)
        ses_cikar(girdi, wav)
    else:
        wav = girdi

    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    ses = wav_oku(wav)
    bolumler, bilgi = model.transcribe(ses, language=a.dil, word_timestamps=True)

    cikti = {"dil": a.dil, "model": a.model, "bolumler": []}
    for b in bolumler:
        kelimeler = [
            {"kelime": w.word, "baslangic": round(w.start, 2), "bitis": round(w.end, 2)}
            for w in (b.words or [])
        ]
        cikti["bolumler"].append({
            "baslangic": round(b.start, 2), "bitis": round(b.end, 2),
            "metin": b.text.strip(), "kelimeler": kelimeler,
        })

    hedef = pathlib.Path(a.cikti)
    hedef.parent.mkdir(parents=True, exist_ok=True)
    hedef.write_text(json.dumps(cikti, ensure_ascii=False, indent=1), encoding="utf-8")
    kelime = sum(len(b["metin"].split()) for b in cikti["bolumler"])
    print(f"transkript: {len(cikti['bolumler'])} bolum, {kelime} kelime -> {hedef}")


if __name__ == "__main__":
    main()
