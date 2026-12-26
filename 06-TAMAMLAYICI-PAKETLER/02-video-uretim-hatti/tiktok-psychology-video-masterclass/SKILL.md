---
name: tiktok-psychology-video-masterclass
description: TikTok @PsychologyRules kanalı için profesyonel 1080x1920 60FPS dikey video üretimi, faster-whisper milisaniyelik ses-altyazı senkronizasyonu, insan odaklı telifsiz B-roll montajı, marka kapanış kartı ve resmi DMCA telif itiraz dosyası oluşturma yeteneği. | Birleştirilen tetikleyici: Bu dosya, `@PsychologyRules` kanalı için 120 FPS yüksek kaliteli video üretim boru hattı parametrelerini ve FFmpeg komut dizilimlerini tanım
---

# TIKTOK PSYCHOLOGY MASTERCLASS VIDEO PRODUCTION SKILL
**Target Channel:** `@PsychologyRules`  
**Workspace Directory:** `C:\Users\EMRE\Desktop\Projelerim\Gelirler Projesi\01_TikTok`  
**Output Target:** `output/` (11 Ekim'de taşındı)  
**Durum (11 Ekim 2026):** bu skill'in **yolu düzeltildi**, kuralları mevcut ölçümle hizalandı. 2 kural ters çevrildi.  
**Durum (17 Ekim 2026):** iki kopya ayrışmıştı (proje kökü / config kökü) → **birleştirildi**, eski kopyalar `9-ISLEM-KAYITLARI\_arsiv\` altında. Kurgu ölçümleri bölümü eklendi.

Bu yetenek, OpenCode'un `@PsychologyRules` kanalı için yüksek kaliteli, viral sosyal psikoloji videoları üretmesini, ses-altyazı senkronizasyonunu yönetmesini ve telif itiraz dosyalarını eksiksiz oluşturmasını sağlar.

---

## 1. TEMEL ÜRETİM KURALLARI (DEMİR KURALLAR)

### KURAL 0: METİNLE ALAKASIZ VEYA TEKRARLAYAN KLİP YASAĞI
- **Satranç taşları, 3D soyut beyin grafikleri veya rastgele duman efektleri kesinlikle yasaktır.**
- **Antik Roma/Yunan heykelleri ve mimarisi SERBEST** — `sahne_kitabi.py` ölçümle bu dünyayı seçti ve karakter 9/9 tutarlı kaldı. **Ölçüm kuralı, tahmin kuralını yener.**
- Her sahne doğrudan anlatılan psikolojik kavramla örtüşmelidir (kapıdan giriş, loş odadaki gerilim, dik duruş, telefonla gergin uğraşma, çekinik silüet, göz teması ve iris rengi, yüksek statü takım elbiseli yürüyüş).
- Önceki videolarda kullanılmış olan hazır dolgu klipler aynı sırayla tekrar edilemez; her video kendine has insan odaklı görüntülerle donatılır.

### KURAL 1: SES VE ALTYAZI EŞİT BÖLME YASAĞI (WHISPER ZAMAN DAMGASI ZORUNLULUĞU)
- Altyazılar asla tahmini matematiksel bölme (`audio_duration / len(paragraphs)`) ile oluşturulamaz.
- `faster-whisper` motoru çalıştırılarak ses dalgasındaki her kelimenin gerçek başlangıç ve bitiş milisaniyesi (`whisper_words.json`) çıkarılmalı, ASS altyazı bu damgalarla derlenmelidir.

### KURAL 2: KANAL ADI VE BİTİŞ KORUMASI (OUTRO BUFFER)
- Video, spiker kanal adını söylemeden önce ASLA kesilemez.
- Spiker *"psychology rules"* dedikten sonra videonun hemen bitmesi yasaktır. En az **2.5 saniyelik** özel kapanış tamponu eklenmelidir:
  - Ekranda merkezde büyük altın sarısı tipografiyle: `@PSYCHOLOGYRULES | DAILY PSYCHOLOGY RULES`
  - Fon müziğinde yumuşak sönümleme (`afade=t=out:st=69.5:d=2.0`).

### KURAL 3: RESMİ DMCA LİSANS VE İTİRAZ DOSYASI ZORUNLULUĞU
- Her video tamamlandığında `licenses_and_appeals/` dizini altına tek parça `.txt` formatında 6 bölümlü resmi itiraz dosyası üretilmelidir:
  1. TikTok/YouTube hızlı form metni (1000 karakter altı)
  2. DMCA 17 U.S.C. § 512(g)(3) yeminli beyan
  3. 9 sahnenin her birinin Mixkit ID'si ve doğrudan CDN linki
  4. Ses ve FFmpeg sentetik 55Hz/110Hz frekans ispatı
  5. 17 U.S.C. § 107 Dönüştürücü adil kullanım savunması
  6. Yasal temsilci dijital imzası

---

## 2. KULLANILACAK ARAÇLAR VE KOMUTLAR

### A. Birleşik CLI Arayüzü:
OpenCode terminalinden doğrudan şu komutlar çalıştırılır:
```powershell
# Proje dizinine geçiş
cd "C:\Users\EMRE\Desktop\Projelerim\Gelirler Projesi\01_TikTok"

# Durum kontrolü:
python cli_video_engine.py --status

# Altyazıları Whisper ile senkronlama:
python cli_video_engine.py --sync-subtitles 1

# Videoyu baştan sona 1080x1920 60FPS render etme:
python cli_video_engine.py --render 1

# Resmi telif itiraz dosyasını üretme:
python cli_video_engine.py --dispute 1
```

### B. OpenCode MCP Araçları:
OpenCode MCP sunucusu (`tiktok-video-engine`) üzerinden doğrudan fonksiyon çağrıları yapılabilir:
- `get_video_status()`
- `render_masterpiece_video(video_number)`
- `sync_subtitles_whisper(video_number)`
- `generate_copyright_dossier(video_number)`

---

## 3. VİDEO SPESİFİKASYONLARI
- **Çözünürlük**: 1080x1920 (9:16 Dikey Format)
- **Kare Hızı (FPS)**: 60 FPS
- **Video Kodek**: `libx264`, `yuv420p`, CRF 18
- **Ses Kodek**: `aac`, 192k **stereo**
  > ⚠ **ÖLÇÜM 11 Ekim 2026:** mevcut `video01_v8_final.mp4` **MONO**
  > (44100 Hz, aac LC). Hedef: **-16 LUFS**, olcum: **-29,7 LUFS**
  > (ebur128). **Ses zinciri duzeltilmeli** — 6.12'ye gore biliniyor.
- **Filigran**: `@PSYCHOLOGYRULES` dinamik hareket eden metin
- **Altyazı Stili**: ASS v4+, Arial Black 58pt, Beyaz yazı, Altın Sarısı anahtar kelime vurgusu (`&H0000D7FF&`), siyah gölge.

---

## 4. KURGU VE TESLİM ÖLÇÜMLERİ (17 Ekim 2026 eklendi)

Ölçülmüş reels sayılarından türetilen kurgu hedefleri ve kontrol kapıları:
**`references/kurgu-olcumleri.md`** (kaynak: `nateherkai/herk-edit-kit`, MIT — salt okunur incelendi).

Zorunlu maddeler:

- **İlk 3 saniye kapısı (Öncelik 1):** izleyicinin "sonuna kadar izleme sebebi" yazılı olmalı
  (somut fayda + çözülmemiş soru + gerçek payoff). Final render'dan önce **3 açılış taslağı** denenir.
  Sayı uydurma — "şu kadar izleyici ikna olur" diye ölçüm yoksa yazılmaz.
- **Kesme ritmi:** planlar ort. **1,1–1,4 sn**, hiçbiri **2,8 sn** üstü değil; konuşma kesmeden sonra
  **≤0,1 sn**'de başlar; ölü hava yok; konuşma hızı **4,0–4,7 kelime/sn**.
- **Sabit görsel yasağı:** her görsel hareketli (Ken Burns); `efekt` ≠ `yok`.
  Sabit görsel + slayt hissi yasak (otopilot: `zoom`/`yavas`/`hizli`/`kaydir`).
- **Ses teslimi:** müzik konuşmanın **~12 dB** altı (otopilot varsayılanı ✓); teslim edilen dosyada
  loudness ölçülür → hedef **≈ −14 LUFS**, TP **≤ −1,5 dBTP**. Detay: `ses-miksaj` skill'i.
- **Ölçüm yeri:** tüm kontroller **encode edilmiş finalde** yapılır; kaynak projede ölçüm geçerli değildir.
- **Son:** son kelimeyi fade etme; tez cümlesi müziğin son vuruşunun sönümünde bitsin; ardından
  ≥2,5 sn kapanış tamponu (KURAL 2) + logo.

## Birleştirilen kaynak: `gelir-tiktok-psychology-uretimi`
> Önceki B/C becerisinden korunan benzersiz talimatlar ve tetikleyiciler.

# 05. TIKTOK PSYCHOLOGY RULES PRODUCTION PIPELINE SKILL
Bu dosya, `@PsychologyRules` kanalı için 120 FPS yüksek kaliteli video üretim boru hattı parametrelerini ve FFmpeg komut dizilimlerini tanımlar.
## PRODUCTION PARAMETERS
1. **Çözünürlük & Kadraj**: `1080x1920` (9:16 Dikey TikTok Formatı).
2. **Kare Hızı (FPS)**: `120 FPS` (Yüksek akıcılık ve sinematik 2.5D Parallax).
3. **Pixel Formatı**: `yuv420p` (Evrensel Windows Media Player / mobil uyumluluk).
4. **Çapraz Kayan Filigran**: Sol üstten sağ alta kayan `@PSYCHOLOGYRULES` dinamik filigranı:
`drawtext=text='@PSYCHOLOGYRULES':x='60+t*15.0':y='100+t*45.0':fontsize=36:fontcolor=gold@0.85...`
5. **Altyazı Senkronizasyonu**: Altın renk vurgulu kinetik ASS altyazı giydirmesi.
6. **Ses Karışımı**: ElevenLabs canlı seslendirme (veya Edge-TTS) + ambient dark score müzik (gölgeleme volume=0.12).
