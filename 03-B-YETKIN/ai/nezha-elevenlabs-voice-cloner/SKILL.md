---
name: nezha-elevenlabs-voice-cloner
description: >-
  ElevenLabs ses örneği klonlama ve XTTS v2 Türkçe ses sentezi (Nezha). Yeni ana ses oluştururken
  veya ses modeli değiştirirken kullan.
---

# Nezha ElevenLabs Voice Cloning & Sentezleme Motoru

Bu yetenek (skill), ElevenLabs üzerinden alınan veya mikrofondan kaydedilen 5-10 saniyelik temiz bir ses kaydını (`.wav`), Nezha'nın yerel XTTS v2 ve Edge-TTS ses motorlarına **ana ses** olarak aktarmak için kullanılır.

## 🛠️ Çalışma Mantığı ve Adımlar

### 1. ElevenLabs Ses Örneğini Hazırlama
- ElevenLabs arayüzünden istenen Türkçe ses tonuyla 5-10 saniyelik bir örnek `.wav` indirilir.
- Örnek dosya `C:\Users\EMRE\MASAUSTU_KLASORLERI\nezha_bizim_insansi_sesimiz.mp3` konumuna kaydedilir.
- Ses örneği mono, 16-bit PCM, 22050Hz/24000Hz formatında olmalıdır.

### 2. Yerel XTTS v2 İle Sıfır-Örnekli (Zero-Shot) Klonlama
`C:\Users\EMRE\MASAUSTU_KLASORLERI\nezha_bizim_insansi_sesimiz.mp3` ortamında çalışan XTTS v2 Türkçe dil parametresi (`language="tr"`) ile ElevenLabs ses örneğinin tonlama, vurgu ve fonetiğini taklit eder.

```python
import sys
from pathlib import Path
from TTS.api import TTS

# XTTS v2 modelini CUDA üzerinde başlat
tts = TTS(model_name="tts_models/multilingual/multi-dataset/xtts_v2", gpu=True)

ref_wav = r"C:\Users\EMRE\MASAUSTU_KLASORLERI\nezha_bizim_insansi_sesimiz.mp3"
output_wav = r"C:\Users\EMRE\MASAUSTU_KLASORLERI\nezha_bizim_insansi_sesimiz.mp3"
metin = "Merhaba Emre, ben Nezha. Yeni ses tonum ve Türkçe telaffuzum nasıl?"

tts.tts_to_file(
    text=metin,
    speaker_wav=ref_wav,
    language="tr",
    file_path=output_wav
)
print(f"Yeni ana ses sentezlendi: {output_wav}")
```

### 3. Nezha `mouth.py` Ana Ses Olarak Bağlama
`nezha-paket/nezha/mouth.py` veya `C:\Users\EMRE\MASAUSTU_KLASORLERI\ASISTAN` içerisindeki `SPEAKER_WAV` yolunu güncelle:

```python
# mouth.py veya motor-xtts.py ana ses tanımı
ELEVENLABS_ANA_SES = r"C:\Users\EMRE\MASAUSTU_KLASORLERI\nezha_bizim_insansi_sesimiz.mp3"

def get_nezha_voice():
    return ELEVENLABS_ANA_SES
```

### 4. Edge-TTS Hibrit Fallback (Gecikmesiz Yayın)
İnternet bağlantısı varken anlık canlı ses akışı için Edge-TTS `tr-TR-AhmetNeural` motoru hazırda tutulur.
