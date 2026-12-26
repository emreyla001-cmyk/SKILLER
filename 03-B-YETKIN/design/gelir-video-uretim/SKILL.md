---
name: gelir-video-uretim
description: Dikey (9:16) kısa video üretim hattı — kurgu kuralları, semantik görsel metafor, FFmpeg/ASS parametreleri, ses yüksekliği ölçümü, hook/retention kapıları ve çıktı doğrulama. TikTok/Reels/Shorts videosu üretirken, kurgu parametresi veya FFmpeg komutu yazarken, "video üret", "kurgu", "shorts/tiktok videosu", "altyazı", "loudness", "render doğrula" dendiğinde kullanılır.
---

# Dikey Kısa Video Üretim Hattı

Metinden yayına hazır 1080x1920 videoya giden tek hat. Her adım ölçülebilir bir çıktı bırakır; "yaptım" ifadesi yerine ffprobe/ffmpeg ölçümü geçerlidir.

## Ne zaman kullanılmaz

- Uzun form (16:9, >3 dk) belgesel kurgusu → `video-storytelling`
- Yalnızca sessizlik/hatalı tekrar kesme → `cut-silences`, `cut-mistakes`
- Yalnızca ses miksajı → `ses-miksaj`
- Görsel üretimi (fotoğraf/illüstrasyon) → `imagegen`, `gorsel-prompt`

## Kural #0 — Metinle alakasız görsel yasak

Her görsel ya metnin doğrudan nesnel karşılığı ya da doğrudan anlamsal metaforu olmalıdır. "Güzel görünüyor" gerekçe değildir. Dolgu stok görüntü kullanılmaz.

| Metin konsepti | Yanlış (literal/dolgu) | Doğru metafor |
| :--- | :--- | :--- |
| İçsel çatışma | Telefonda kavga eden adam | Aynada ikiye ayrılan yüz, tek kişilik satranç |
| Sistemik çöküş | Düşen kırmızı grafik | Yavaş çekim devrilen tek domino |
| Yalnızlık | Koltukta telefon | Gece 03:00, gökdelende yanan tek pencere |
| Bilginin yayılması | 3D mavi ağ çizgileri | Kağıt lifine yayılan mürekkep damlası |

## Teknik hedefler (sabit)

| Parametre | Hedef |
| :--- | :--- |
| Çözünürlük | 1080x1920 (9:16) |
| Kare hızı | 30 veya 60 fps — kaynak 120 fps ise 60'a düşürülür (platform yeniden kodlar) |
| Piksel formatı | `yuv420p` |
| Video kodek | `libx264`, `-crf 18`, `-preset slow`, `-profile:v high`, `-movflags +faststart` |
| Ses kodek | `aac`, 48 kHz, stereo, `-b:a 192k` |
| Yükseklik | Master ∫ −14 LUFS (kabul bandı −16.5…−13.0); platform yukarı normalize eder. True Peak ≤ −1.5 dBTP |
| Altyazı | Whisper kelime zaman damgası → kinetik ASS; tahmini zamanlama kullanılmaz |
| Hook | İlk 3 saniyede merak boşluğu; ilk karede hareket veya ses olayı |
| Kesme ritmi | Kısa formda 1.1–1.4 s; 1.2–2.5 s'de bir pattern interrupt |
| Outro | Son konuşma bittikten sonra ≥2.5 s nefes payı (kesme platform UI'ına denk gelmesin) |

## Üretim sırası

1. **Ortam ön kontrolü** — `py -3 scripts/check_env.py` (eksik bağımlılıkta üretime başlama).
2. **Metin → sahne planı** — her cümle için metafor tablosuna uygun görsel; plan dosyası (JSON) üret.
3. **Ses** — TTS/insan sesi; gürültü temizliği; `loudnorm` iki geçişli:
   `-af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=summary -ar 48000`
   (loudnorm içte yükseltir; `-ar 48000` verilmezse AAC 96 kHz'e çıkar ve doğrulama kalır.)
4. **Altyazı** — Whisper kelime zaman damgaları → ASS (altın vurgu). Kelime zamanı yoksa altyazı yayınlanmaz.
5. **Kurgu** — sahne süreleri, geçişler, filigran; filigranda `drawtext` metni tek satır ve kaçışlı olmalı (`@PSYCHOLOGYRULES`, `:` ve `'` kaçırılır; `...` ile yarım komut bırakılmaz).
6. **Render** — yukarıdaki sabit parametreler.
7. **Doğrulama** — `py -3 scripts/verify_output.py cikti.mp4`; çıkış kodu 0 olmadan teslim yok.

### Filigran örneği (geçerli)

```bash
-vf "drawtext=text='@PSYCHOLOGYRULES':x='60+t*15':y='100+t*45':fontsize=36:fontcolor=gold@0.85"
```

## Çıktı doğrulama

`scripts/verify_output.py` şunları ölçer ve hedef dışıysa 1 döner:

- çözünürlük 1080x1920, `yuv420p`, h264
- fps 29.5–60.5
- ses: aac, 48 kHz, stereo
- ∫ LUFS −14 ± 1.5, True Peak ≤ −1.5 dBTP (`ebur128=peak=true`)
- süre > 0 ve son 2.5 s'de konuşma/altyazı olmaması uyarı olarak raporlanır

Ölçüm alınamazsa (ffprobe yok) doğrulama **başarısız** sayılır; "muhtemelen doğrudur" kabul edilmez.

## Ölçüm referansı

`references/kurgu-olcumleri.md` — kaynak kurgu hedefleri ve bizim ilk videoda ölçülen sapmalar (konuşma 2.27 kelime/sn, plan ort. 9.76 sn, ∫ −16.10 LUFS). Hedefler kanun değil başlangıç noktasıdır; her yeni video ölçülür ve sayı bu dosyaya işlenir. Ham kanıt: `references/kurgu-olcum-ham-2026-10-17.txt`.

## Telif ve kaynak dosyası

Müzik/stock/AI görsel kaynakları için `references/dmca-dosyasi.md` şablonu: kaynak URL, lisans, indirme tarihi, SHA-256, kullanım sahnesi. Lisansı belgelenmemiş varlık yayına girmez.

## Varlık kalite filtresi (her görsel için)

1. **Alaka** — metnin nesnel karşılığı veya doğrudan metafor mu? Hayırsa at.
2. **Işık gerçekliği** — tek doğal kaynak (pencere/güneş) tercih; düz 3 nokta stüdyo ışığı reddedilir.
3. **İnsan gerçekliği** — zorlama kurumsal gülümseme, sahte stok oyunculuk reddedilir.
4. **Kamera sürekliliği** — hareket yönü korunur (pan sağ → pan sağ veya sabit); ani ters yön yasak.
5. **Odak hizası** — ana odak kesme boyunca merkezi üçte birlik alanda kalır.

## Stil referansları (uyarlanmış)

| Hat | Görsel dil | Ses |
| :--- | :--- | :--- |
| Vox / Johnny Harris | Kağıt doku katmanı, 12–15 fps posterize, harita çizimi, mumlu kalem vurgusu | Kağıt hışırtısı, daktilo, plak cızırtısı |
| MagnatesMedia | Koyu teal/altın palet, basık siyahlar, 2.5D rim-light, düşen madeni para | Sub-bass riser, impact thud, karanlık pad |
| Pursuit of Wonder | Yavaş dolly (≈0.05×), kozmik toz overlay, soğuk mavi/mor split-tone | Sakin anlatım, ambient drone, derin reverb |
| Short-form retention | 1.2–2.5 s'de pattern interrupt, ilk 3 s'de merak boşluğu | Vuruş hizalı SFX |

Stil seçimi metne göre yapılır; dört hattın öğeleri tek videoda karıştırılmaz.

## Altyapı seçenekleri

| Araç | İş | Not |
| :--- | :--- | :--- |
| Faster-Whisper / WhisperX | Kelime zaman damgası, zorlamalı hizalama | Altyazı için zorunlu girdi |
| FFmpeg | Kesme, filigran, loudnorm, encode | Ana araç; sürüm `ffmpeg -version` ile kaydedilir |
| OpenCLIP (ViT-L-14) | Metin–görsel benzerliği ile B-roll sıralama | `scripts/match_broll.py`; eşik altı aday reddedilir |
| Remotion | React ile programatik render | Chromium gerekir; 120 fps zorunlu değil |
| VideoLingo | Dublaj/altyazı hizalama | Ses süresi `atempo`/`rubberband` ile esnetilir |
| Auto-Editor | RMS tabanlı sessizlik kesimi | Konuşma tabanlı kurguda `cut-silences` ile birlikte |

Yıldız/popülarite sayısı doğrulanmadıkça yazılmaz. Araç kurulu değilse "kuruldu" denmez; `scripts/check_env.py` çıktısı esastır.

## İlgili yetenekler

`video-storytelling`, `short-form-edit`, `cut-silences`, `cut-mistakes`, `ses-miksaj`, `animasyon`, `gelir-denetim-protokolu`

## Proje bağımlılıkları

Bu becerideki `scripts/check_env.py` beceri kütüphanesine ait değildir.

- Proje: doğrulanmadı — dosya hiçbir doğrulanmış proje kökünde bulunamadı
- Doğrulanmamış yollar: `C:/Users/EMRE/Documents/Qoder/2026-11-06/a58e8257/AI-YETENEK-MERKEZI/98-PROJE-PROFILLERI/_DOGRULANMAMIS-YOLLAR.md`
