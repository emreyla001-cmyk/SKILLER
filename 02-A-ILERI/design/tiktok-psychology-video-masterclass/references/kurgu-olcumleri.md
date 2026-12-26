# Kurgu Ölçümleri — kaynak sayılar + bizim uyarlamamız

**Kaynak:** `nateherkai/herk-edit-kit` (MIT) — 17 Ekim 2026'da **salt okunur** incelendi,
kurulmadı. İnceleme kopyası: `%TEMP%\opencode\herk-edit-kit-inceleme\` (125 dosya, geçici).
Ana dosyalar: `docs/EDITING-PLAYBOOK.md` · `.claude/skills/short-form-edit/SKILL.md` ·
`short-form-edit/references/quality-gates.md` · `curiosity-and-entertainment.md`.

**Durum:** Ana sayılar Nate'in **27 Instagram Reels'i** (Mart–Eylül 2026) kare kare ölçülerek
çıkarıldı (playbook:57). **Bizim videolarımızda henüz doğrulanmadı** — ilk videoda ölçülüp
§8 güncellenir. Kaynağın kendi uyarısı: *"a starting point for your own style, not as law."*

---

## 1. İlk 3 saniye — Öncelik 1 kapı (quality-gates:7,14)

> **"In the first 3 seconds is someone convinced they need to watch until the end?"**
> — somut fayda + çözülmemiş soru + gerçek payoff üçlüsü.

- **Geçer:** encode edilmiş ilk kare anlamlı; 3 sn'ye kadar somut kalma sebebi; ses/vuruş
  hizası; net duyulan açılış kelimesi.
- **Kalır:** sadece altyazıyla açılış · uzun ses ön-girişi · maskelenmiş sessiz · alakasız bumper.
- İlk 3 sn **ayrı bir kurgu olarak** ele alınır: **3 ucuz varyant** üret, karşılaştır, seçimi kaydet
  (curiosity-and-entertainment:24).

## 2. Ritim (playbook:59–63)

| Ölçüm | Kaynak hedef |
|---|---|
| Konuşma başlangıcı | ≤ 0,1 sn |
| Cümle arası ölü hava | < ~0,2 sn |
| Virgül/liste sonrası doğal nefes | 0,2–0,4 sn |
| Kelime arası boşluk | medyan 0,04 sn · %90: 0,1 sn |
| Konuşma hızı | **4,0–4,7 kelime/sn** |
| Plan süresi | ort. **1,1–1,4 sn** · hiçbiri ~**2,8 sn** üstü değil |
| İlk kesme | **0,6–1,0 sn**, ilk "yüklü" kelimede |
| Liste öğeleri | her öğe kendi planını alır |

⚠ **Bilinçli çelişki kaydı:** kaynak "intro/outro kartı yok, dosya son kelimeden hemen sonra
biter" (playbook:60) diyor; **bizim KURAL 2'miz outro tamponu ister.** EMRE kararı — ikisi
bilinerek yaşar; ritim hedefleri (ilk 3 sn, kesme aralıkları) bundan bağımsız uygulanır.

Bizim boru hattı: otopilot paragraflar arasına 0,35 sn nefes koyar (`lib/ses-uret.js`) → hedef aralıkta.

## 3. Altyazı (playbook:99–107)

- **1–3 kelime/dilim**, ifade sınırında bölünür; **sert değişim** (pop/yumuşak animasyon yok);
  ilk kelimeden **2 kare önce** görünür.
- Referans stil: Montserrat ExtraBold, BÜYÜK harf, ~62–64 px; dilimlerin %5–20'sine serif vurgu
  (Abril Fatface), üst üste iki serif dilim olmaz.
- Renk, dilimlerin **%25–45'inde**, dilimin tamamına: kırmızı = yanlış/kayıp · turkuaz =
  kavram/anahtar kelime · yeşil = eylem/payoff.
- **Tek görünüm** (tüm video): aynı koyu kutu + ince açık kenar. Boxed/bare karışımı ucuz görünür.
- **Asla açık zemine beyaz yazı.** Her altyazının arkasındaki pikseller ölçülür.
- Konum: **ağzın/çenenin üstüne asla** (özellikle ilk saniyede); kesme üzerinden geçen altyazı
  kesme karesinde yeni planın konumuna atlar.

Bizim kanal: ASS v4+, Arial Black 58pt, beyaz + altın vurgu (SKILL §3) — stil farkımız bilinçli;
**ritim kuralları** (1–3 kelime, sert değişim, 2 kare önce, kontrast ölçümü) stilden bağımsız geçerlidir.

## 4. Müzik ve ses (playbook:109–117 · short-form-edit:268–275)

- Fon müziği **konuşmanın ~11 dB altı** (çalışma aralığı **9–14 dB**); konuşurken duck.
  İlk 1–2 sn genelde daha kısık, vuruş ikinci satıra düşer.
  (short-form-edit varyantı: taban **14–20 dB altı** başlar, parçaya göre ayarlanır.)
- SFX **görünür eylemi** izler, her kesmeyi değil; lazer/plop/sci-fi cıvıltı yasak;
  tekrar eden öğelerde **dosya değiştirilir** (liste perküsyon gibi duyulmasın).
- Master: **≈ −14 LUFS, TP ≤ −1,5 dBTP** (playbook) · short-form-edit: **~−16 LUFS, ≤ −1 dBTP**.
  **Teslim edilen encode dosyada ölç** — sadece WAV'da değil (playbook:116, kalın).
- Son konuşulan kelimeyi **asla fade etme** (playbook:117).
- "Müzik yüksek" dendiğinde: müziğin kazancını **göreli** düşür, ölçülen değişimi kaydet;
  final normalizasyondan sonra bed/voice oranının gerçekten düştüğünü doğrula — master
  seviyesini düşürmek tek başına çözüm değil (short-form-edit:273–275).

Bizim taraf: otopilot ~12 dB duck'lı (hedef aralıkta ✓); final **−16 LUFS** = short-form-edit
varyantıyla uyumlu, platform yukarı normalize eder. Detay: `ses-miksaj` skill'i.

## 5. Hikâye iskeleti (playbook:72–78) — senaryo yazarken uyarla

1. **Hook (ilk 3 sn):** kavramı/iddiayı ADIYLA söyleyen cümle (kaynakta "aracı veya kişiyi").
2. **Bir satır güvenilirlik/bağlam.**
3. **Açık döngü:** liste varsa öğeler erken gösterilir (kaynakta bulanık) — "hepsini göreceksin".
4. **Her öğe:** kendi bloğu, tek satır tanım, 2–3 somut görsel, kritik cümlede vurgu.
5. **Kapanış:** hook görseline geri çağırma (callback).
6. **CTA:** önce kaynağı göster, sonra anahtar kelimeyle kapanış.

## 6. Bizde uygulanamayan / uyarlanan

- Konuşan insan, split/punch-in layout'ları (playbook:65–69): bizde kamera yok → uygulanmaz.
  Ama **"her geçiş sert kesim"** kuralı geçerli.
- `cut-silences` / `cut-mistakes` / raw-reel stilleri: insan çekimi araçları — TTS anlatımda yok.
- HyperFrames/GSAP zinciri: ayrı teknoloji; **kurulmadı** — ihtiyaç doğarsa değerlendirilir.
- **"Still + zoom = gerçek hareket değil"** (short-form-edit:255): kaynağın standardı gerçek video
  hareketidir (footage / demo / anlamlı animasyon). Bizim görseller sabit AI görsel → Ken Burns
  bizim **alt sınırımız**; kaynak standardı bunun üstünde. **Fark kaydedildi** — gerçek hareket
  (AI video / Wan2.2 fazı) bu boşluğu kapatacak yol.
- **"Sahte kanıt üretme / sentetik kişiyi gerçek biri gibi gösterme"** (short-form-edit:257–258):
  bizde de geçerli — psikoloji görselleri sahne kurar, kanıt gibi sunulmaz.
- B-roll tercih sırası (playbook:82–88): gerçek görüntü > ekran kaydı > animasyonlu UI > AI video >
  kısa kırpmalar. Bizim kaynağımız AI görsel — kaynağın sıralamasında **gerçek görüntünün altında**;
  bilinerek kabul (0 TL kısıtı).
- "Yalnız başına küçük UI" ve "sayfanın tamamını küçültme" hataları (playbook:92–93): ekran
  görüntüsü kullanırsak geçerli.

## 7. Sabit görsel yasağı (bizim uyarlamamız)

- Her görselde `efekt` ≠ "yok" (Ken Burns zoom/pan) — sabit kare slayt hissi verir.
- otopilot: `EFEKTLER = ["zoom","yavas","hizli","kaydir","yok"]` — `lib/ortak.js#L334`.
- Her B-roll sahnesi videoda **bir kez** kullanılır (playbook:97).
- Sahne, anlatımla **birebir örtüşür** (KURAL 0 ile aynı yönde).

## 8. Doğrulama görevleri — İLK VİDEO ÖLÇÜMÜ (17 Ekim 2026)

**Video:** `why-we-procrastinate.mp4` (72,40 sn · 1080×1920 · 30 fps · 41,7 MB)
**Yöntem:** teslim edilen mp4 üzerinde ffprobe + ffmpeg loudnorm + sahne tespiti.
**Ham kanıt:** `kurgu-olcum-ham-2026-10-17.txt`.

| # | Ölçüm | Hedef | Ölçülen | Sonuç |
|---|---|---|---|---|
| 1 | Konuşma hızı | 4,0–4,7 kelime/sn | **2,27** (136 wpm) | ✗ hedefin ~%54'ü — belirgin yavaş |
| 2 | Kelime arası boşluk | medyan 0,04 · p90 0,1 sn | medyan **0,012** · p90 **0,234** | ~ medyan temiz, p90 uzun |
| 3 | Plan (sahne) süresi | ort 1,1–1,4 · max ~2,8 sn | 7 sahne · ort **9,76** · max **12,09** sn | ✗✗ hedefin ~7 katı |
| 4 | İlk kesme | 0,6–1,0 sn | sert kesim **yok** (`smoothleft` xfade, 0,4 sn) | ✗ kural uygulanmıyor |
| 5 | loudnorm (teslim mp4) | ≈ −14…−16 · TP ≤ −1,5 | **−16,10 LUFS** · TP **−1,52 dBTP** | ✓ (sınırda) |
| 6 | Altyazı zamanlaması kelime damgasından | KURAL 1 | SRT dilim başlangıçları = kelime ms'leri | ✓ |
| 7 | İlk 3 sn: 3 varyant | zorunlu | yapılmadı | ✗ |
| 8 | Altyazı arkası piksel kontrastı | zorunlu | ölçülmedi | ✗ |

**Kesme tespiti notu:** ffmpeg sahne tespiti 0,08 eşiğinde **0 aday**; 0,04'te 33 aday ama
hepsi 28 sn sonrasında (Ken Burns + yumuşak geçiş gürültüsü) → güvenilir kesme listesi yok.
Sebep: video sert kesim yerine 0,4 sn `smoothleft` geçiş kullanıyor (`render-sonuc.json`).

**Yorum (sayı → ders):** Bizim video **anlatı-baskın ve yavaş** — 2,27 k/sn, tek görsel bloğu
~9,8 sn. Kaynak hedefi **hızlı kurgu** — 4–4,7 k/sn, ~1,2 sn plan. Fark ≈ 2× konuşma hızı +
≈ 8× kesme sıklığı. Kaynağın kendi uyarısı geçerli: *"a starting point for your own style,
not as law."* **Sonuç:** kaynak hedefi referans kalır; bizim format için ara hedef (öneri):
hız **3,2–3,6 k/sn** + sahne ≤**4 sn**. Yolu: TTS hızını kulakla bozacak kadar artırmak
yerine **senaryoyu kısaltmak + kesme sayısını artırmak** (0 TL kısıtı korunur).

- [x] Kelime/sn — **2,27** (hedef dışı)
- [x] Plan süreleri — ort **9,76** / max **12,09** (hedef dışı)
- [~] İlk kesme — **uygulanmıyor** (smoothleft xfade)
- [x] loudnorm — **−16,10 / −1,52** (hedef içinde)
- [ ] İlk 3 sn 3 varyant — yapılmadı
- [ ] Altyazı kontrastı — ölçülmedi
- [x] Altyazı zamanlaması kelime damgasından — **evet**
- [ ] Altyazı sert değişim / pop animasyonu kontrolü — yapılmadı

**Sonraki video için açık hedefler:** (a) senaryo kısalt → hız ≥3,2 k/sn; (b) sahne sayısını
artır → plan ≤4 sn; (c) ilk 3 sn için 3 varyant üret; (d) altyazı arkası kontrastını ölç.

Ölçülen sonuç bu dosyaya işlenir; sayı saparsa **sayı güncellenir** — "yaklaşık iyi" denip geçilmez.
