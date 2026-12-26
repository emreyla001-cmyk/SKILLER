---
name: nezha-voice-cloner
description: >-
  Çevrimdışı XTTS v2 sıfır örnek ses klonlama ve Edge-TTS ses hattı (Nezha). Konuşma üretirken
  veya ses modeli değiştirirken kullan.
---

# Nezha Voice Cloning & Audio Pipeline Engine

Use this skill when managing voice synthesis, zero-shot TTS cloning, or audio output buffers for the Nezha assistant.

## Environment & Architecture
- **Primary Voice Engine**: Offline XTTS v2 model running in CUDA virtual environment (`C:\Users\EMRE\MASAUSTU_KLASORLERI\nezha_bizim_insansi_sesimiz.mp3`).
- **Fallback Engine**: Edge-TTS (`tr-TR-AhmetNeural`).
- **Audio Output**: `sounddevice` stream or WAV byte buffer sent via `Mouth` class (`nezha/mouth.py`).

## Key Rules & Guidelines
1. **Reference Audio**: Reference samples must be mono 16-bit 22050Hz/24000Hz PCM WAV files between 5 to 10 seconds.
2. **Buffer Management**: Do not block main event loop during audio generation; stream chunks asynchronously to prevent UI freezing in `CALISTIR_HTML.bat`.
3. **Clean Shutdown**: Always release PyAudio / SoundDevice output streams during cleanup to avoid `PaErrorCode -9996` audio device locks.

## Code Example: Zero-Shot Cloning
```python
import os
from TTS.api import TTS

# Initialize XTTS v2 model offline on CUDA
tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2", gpu=True)

# Generate zero-shot clone from reference sample
tts.tts_to_file(
    text="Merhaba, ben Nezha. Tüm sistemler aktif ve çalışır durumda.",
    speaker_wav="C:/Users/EMRE/Desktop/mustafa.wav",
    language="tr",
    file_path="C:/Users/EMRE/Desktop/output_clone.wav"
)
```
