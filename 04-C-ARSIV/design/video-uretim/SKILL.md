---
name: video-uretim
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\video-uretim\\SKILL.md"
---

# Video Üretim

İki yol var. Yanlış yolu seçmek en pahalı hata: **metin, logo, ölçülü hareket gerekiyorsa model kullanma** — ffmpeg kullan.

| İhtiyaç | Yol | Süre |
|---|---|---|
| Atmosfer, sinematik klip (uzun) | **A1) Wan 2.2 TI2V 5B** | 59-200 sn / 1-5 sn video |
| Hızlı, kısa, hareketli | A2) HunyuanVideo 1.5 | ~70 sn / 1 sn video |
| Başlık, altyazı, geçiş, tam kontrol | B) ffmpeg kurgu | saniyeler |
| Grafik/animasyon (kod ile) | B2) HTML/Three.js + kare yakalama | dakikalar |

## A1) Wan 2.2 TI2V 5B (2026-11-20'den itibaren varsayılan)

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File C:\Users\EMRE\AI\sdcpp\video-uret.ps1 `
  -Model wan22 -Prompt "neon-lit rain-soaked alley at night, camera slowly pushes forward" `
  -Width 480 -Height 288 -Frames 25 -Steps 20
```

Ölçülen (RTX 4060 8GB, sd.cpp commit 532d2c1):

| Ayar | Süre | Çıktı | Kalite |
|---|---|---|---|
| 480×288 × 25 kare | **59 sn** | 1,04 sn, 24fps | hareket ve içerik ikisi de iyi |
| 480×288 × 121 kare | **184 sn** | 5,04 sn, 24fps | süre tamam, **sahne soyutlaşmaya kayıyor** |
| 832×480 × 49 kare | **200 sn** | 2,04 sn, 24fps | içerik iyi, **hareket neredeyse duruyor** |
| **832×480 × 121 kare** | **573 sn** | **5,04 sn, 24fps** | **en iyi denge: sahne baştan sona tutarlı** |

**Kural: tutarlılık çözünürlüğe, hareket kare sayısına bağlı.** 480×288'de 121 kare soyutlaşırken 832×480'de aynı kare sayısı tutarlı kaldı. Üretim hedefi: **832×480 × 121 (5 sn, ~9,5 dk)**. Hızlı önizleme: 480×288 × 25 (1 sn, ~1 dk).

Gereken dosyalar (hepsi diskte): `Wan2.2-TI2V-5B-Q4_K_M.gguf` 3,43 GB · `wan2.2_vae.safetensors` 1,41 GB · `umt5-xxl-encoder-Q4
