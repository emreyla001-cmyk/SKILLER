---
name: gelir-tiktok-psychology-uretimi
description: Bu dosya, `@PsychologyRules` kanalı için 120 FPS yüksek kaliteli video üretim boru hattı parametrelerini ve FFmpeg komut dizilimlerini tanımlar. ---
---

# 05. TIKTOK PSYCHOLOGY RULES PRODUCTION PIPELINE SKILL

## OVERVIEW

Bu dosya, `@PsychologyRules` kanalı için 120 FPS yüksek kaliteli video üretim boru hattı parametrelerini ve FFmpeg komut dizilimlerini tanımlar.

---

## PRODUCTION PARAMETERS

1. **Çözünürlük & Kadraj**: `1080x1920` (9:16 Dikey TikTok Formatı).
2. **Kare Hızı (FPS)**: `120 FPS` (Yüksek akıcılık ve sinematik 2.5D Parallax).
3. **Pixel Formatı**: `yuv420p` (Evrensel Windows Media Player / mobil uyumluluk).
4. **Çapraz Kayan Filigran**: Sol üstten sağ alta kayan `@PSYCHOLOGYRULES` dinamik filigranı:
   `drawtext=text='@PSYCHOLOGYRULES':x='60+t*15.0':y='100+t*45.0':fontsize=36:fontcolor=gold@0.85...`
5. **Altyazı Senkronizasyonu**: Altın renk vurgulu kinetik ASS altyazı giydirmesi.
6. **Ses Karışımı**: ElevenLabs canlı seslendirme (veya Edge-TTS) + ambient dark score müzik (gölgeleme volume=0.12).
