---
name: ses-uretim
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\ses-uretim\\SKILL.md"
---

# Ses üretimi ve hazırlığı

## Zorunlu ilk kontrol: dosyada ses var mı

Ürettiğimiz videolar **sessizdir** — HunyuanVideo ve Wan çıktısında ses akışı yok. Karışım yapmadan önce doğrula:

```bash
ffprobe -v error -select_streams a -show_entries stream=codec_name,channels,sample_rate -of csv v.mp4
```

Boş dönerse "ses yok" demektir; `ffmpeg -i v.mp4 -vn out.wav` **hata verir** (`Output file does not contain any stream`). Bu hatayı görene kadar dosyada ses olduğunu varsayma.

## Vokal / enstrüman ayrıştırma (Demucs)

Kurulu: `demucs 4.1.0` (torch 2.14.1+cpu). CPU'da ölçüldü: **8 sn ses → 4 sn** (~2,5x gerçek zaman).

```bash
python -m demucs --two-stems=vocals -o out/ ses.wav     # vocals + no_vocals
python -m demucs -n htdemucs -o out/ ses.wav            # 4 kanal: drums bass other vocals
```

Kullanım: konuşmayı müzikten ayır (ducking yerine gerçek ayrıştırma), cover/enstrümantal üret, gürültülü kayıttan vokali kurtar.

GPU yok — uzun dosyada süre doğrusal artar. 3 dakikalık şarkı ≈ 70-90 sn.

## Gürültü temizliği

Python paketi kurmaya gerek yok, ffmpeg'de var:

```bash
# sabit gürültü (hum, fan, hiss)
ffmpeg -i in.wav -af "afftdn=nf=-25" out.wav

# konuşma kaydı: yüksek geçiren + hafif denoise
ffmpeg -i in.wav -af "highpass=f=80,afftdn=nf=-22,acompressor=threshold=-18dB:ratio=3" out.wav
```

`DeepFilterNet` bu makinede **kurulmadı** (pip derleme hatası). Gerekirse `arnndn` modeliyle aynı iş yapılır; önce yukarıdaki iki satırı dene.

## Loudness (teslim standardı)

Hedef: **−14 LUFS ±1**, true peak **≤ −1 dBTP**.

```bash
# ölç
ffmpeg -i v.mp4 -af loudnorm=print_forma
