---
name: gelir-ai-video-altyapi
description: Bu dosya, OpenAI Sora, Runway Gen-3 Alpha, Luma Dream Machine, ShortsGPT, VideoLingo, Remotion, Faster-Whisper, OpenCLIP ve FFmpeg filter graph altyapılarının nöral mimarisini ve kod entegrasyonlarını tanımlar. ---
---

# 02. AI VIDEO INFRASTRUCTURE & PARADIGMS SKILL

## OVERVIEW

Bu dosya, OpenAI Sora, Runway Gen-3 Alpha, Luma Dream Machine, ShortsGPT, VideoLingo, Remotion, Faster-Whisper, OpenCLIP ve FFmpeg filter graph altyapılarının nöral mimarisini ve kod entegrasyonlarını tanımlar.

---

## 1. ÜST DÜZEY TİCARİ AI VİDEO MOTORLARI

### 1.1. OpenAI Sora & Diffusion Transformers (DiT)
- **3D Spatio-Temporal Latent Sıkıştırma (3D Video VAE)**: Ham videolar 3D Causal Convolutional Autoencoder ile zaman ve uzay boyutunda sıkıştırılır. Gelecek karelerin şimdiki kareye sızması engellenerek değişken uzunlukta kesintisiz video üretilir.
- **Uzam-Zaman Yamalaması (Spatio-Temporal Patchification)**: Video latent hacmi 3D parçalara ($p_t \times p_h \times p_w$) bölünür ve 3D Transformer bloklarına beslenir. Bu sayede dikey (9:16), yatay (16:9), kare (1:1) tüm çözünürlükler işlenir.
- **Yoğun Yeniden Altyazılama (*Dense Re-Captioning*)**: Eğitim videoları GPT-4o ile kamera hareketi, ışık ve nesne ilişkilerini içeren detaylı paragraflara çevrilerek eğitilir.

### 1.2. Runway Gen-3 Alpha & Kling AI
- **Runway Gen-3 Alpha**: Camera Control API (Pan, Tilt, Zoom, Roll) ve Optik Akış Vektörleri (*Motion Brushes*) ile bölge bazlı hareket kontrolü.
- **Luma Dream Machine**: Çift kare koşullandırması (Başlangıç $I_0$ ve Bitiş $I_T$) ile kareler arası deterministik geçiş.

---

## 2. AÇIK KAYNAKLI AI VİDEO BİLEŞENLERİ

| Sistem / Kütüphane | GitHub Popülaritesi | Kullanım Amacı | Entegrasyon |
| :--- | :--- | :--- | :--- |
| **WhisperX / Faster-Whisper** | Standart ML | Milisaniyelik zamanlama | Wav2Vec2 forced alignment ile kelime kelime altyazı |
| **OpenCLIP (ViT-L-14)** | Standart ML | Metin-Görsel semantik benzerlik | Kural #0 uyumlu görsel metafor vektör eşleme |
| **ShortsGPT / MoneyPrinter** | 12.000+ Star | Otomatik kısa video kurgusu | LLM tabanlı sahne bölümleme ve regex etiketleme |
| **VideoLingo** | 8.500+ Star | Dublaj ve altyazı hizalama | `atempo` / `rubberband` ile ses süresi esnetme |
| **Auto-Editor** | 4.200+ Star | Sessizlik kesimi ve ritim takibi | RMS ses desibeli $dB < T$ olan sessiz kareleri otomatik budama |
| **Remotion** | 21.000+ Star | React/Node.js programatik render | Headless Chromium Puppeteer ile kare kare 120 FPS render |

---

## 3. PYTHON KOD ENTEGRASYONLARI

### 3.1. OpenCLIP Semantik Görsel Metafor Eşleyici (Python Code)

```python
import torch
import open_clip
from PIL import Image
import numpy as np

class BRollSemanticMatcher:
    def __init__(self, model_name: str = "ViT-L-14", pretrained: str = "laion2b_s32b_b82k"):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model, _, self.preprocess = open_clip.create_model_and_transforms(
            model_name, pretrained=pretrained, device=self.device
        )
        self.tokenizer = open_clip.get_tokenizer(model_name)

    def rank_broll_candidates(self, query_sentence: str, candidate_image_paths: list[str]) -> list[tuple[str, float]]:
        text_tokens = self.tokenizer([query_sentence]).to(self.device)
        with torch.no_grad():
            text_emb = self.model.encode_text(text_tokens)
            text_emb /= text_emb.norm(dim=-1, keepdim=True)
            
        scores = []
        for img_path in candidate_image_paths:
            img = Image.open(img_path).convert("RGB")
            img_input = self.preprocess(img).unsqueeze(0).to(self.device)
            with torch.no_grad():
                img_emb = self.model.encode_image(img_input)
                img_emb /= img_emb.norm(dim=-1, keepdim=True)
            sim = float(torch.matmul(text_emb, img_emb.T).cpu().numpy())
            scores.append((img_path, sim))
        
        scores.sort(key=lambda x: x[1], reverse=True)
        return scores
```
