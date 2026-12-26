---
name: video-analiz
description: >-
  YouTube videolarini IKI KANALLA inceler - (1) GORSEL: sessiz video-only indirip kare cikarir,
  kontakt tablosu uretir ve slayt/ekran/fiyat/terminal icerigini dogrudan okur; (2) SES:
  altyazi/transkript cikarir. Kullanici "bu videoyu izle", "videoda ne anlatiliyor", "su videoyu
  incele", "bunu degerlendir", YouTube linki verirse kullan. Yalnizca transkript okumak videoyu
  YANLIS anlattigi icin her zaman iki kanali birlikte kullan.
---

# Video Analizi

**Videoyu izleyebilirim — kare kare.** Aşağıda iki kanal var ve
ikisi birlikte kullanılır:

| Kanal | Ne verir | Nasıl |
|---|---|---|
| **§0 GÖRSEL** | **Slaytlar, ekran, kod, fiyat, terminal** | kare çıkar → kontakt tablosu → görüntüyü oku |
| **§1 SES** | Konuşma metni | transcript uç noktası |

> **Sadece transcript'e bakmak VİDEOYU YANLIŞ ANLATIR.** Ölçüldü:
> Bir Türkçe videonun altyazısı `en-US` dilinde, her cümlesi 3 kez
> tekrarlanmış ve *"how we can use **Java** with real-world examples"*
> diyordu — oysa video **"Jev"** adlı bir karar modeli hakkındaydı.
> Görüntü net; transcript yanıltıcıydı.

---

## 0. GÖRSEL YÖNTEM — VİDEOYU GERÇEKTEN İNCELEMEK (4 Ekim 2026, ölçüldü ✅)

**Sessiz çalışır — kullanıcıyı rahatsız etmez.** Ses indirilmez.

### Gerekenler (bu makinede KURULU, doğrulandı)

| Araç | Durum | Ne için |
|---|---|---|
| **yt_dlp** (Python) | ✅ kurulu | video indirme |
| **ffmpeg** 9.0.2 | ✅ kurulu | kare çıkarma |
| **PIL** | ✅ kurulu | kontakt tablosu |
| `Read` aracı | ✅ | **PNG'yi modele görsel verir** |

### ADIM 1 — video-only indir (SES YOK)

```python
# format seçimi kritik: 'bv*[height<=720]' SADECE video akışı verir.
# Birleştirme yapılmaz → ses dosyası hiç oluşmaz.
opts = {"format": "bv*[height<=720][ext=mp4]/b[height<=720][ext=mp4]",
        "outtmpl": str(klas / "v.%(ext)s)"), "quiet": True}
yt_dlp.YoutubeDL(opts).download([url])
```

**Ölçülen:** 6 video, 212 MB, **hepsi video-only.** Kullanıcı hiçbir
ses duymadı.

### ADIM 2 — kare çıkar (süreye göre eşit aralık)

```python
sure = ffprobe ile al          # saniye
fps  = adet / sure             # ör. 12 kare / 1068 sn = 0,0112
ffmpeg -i v.mp4 -vf fps=<fps> -frames:v 12 kare/k%02d.png
```

**Kare aralığı mutlaka rapora yaz.** 6 dk video → 30 sn aralık,
34 dk video → 172 sn aralık. **Hızlı geçişler araya girebilir** —
bunu "ne yapmadık" olarak yaz, saklama.

### ADIM 3 — TEK kontakt tablosu (kritik adım)

12 kareyi 12 ayrı okuma yerine **tek PNG'ye** koy.

```python
from PIL import Image, ImageDraw
# kare genişliğini 460px'e indir, 4 sütun, her birine sıra numarası
```

**Neden tek görüntü:** kareler arası karşılaştırma tek bakışta yapılır
("bu adımda ekran değişti mi?"). Ayrı tek tek okumak 12× pahalı.

**Kare genişliğini 460px altına indirme:** kod/terminal yazısı okunur
kalır. Daha küçük → bulanık, inceleme işe yaramaz. 720p iyi bir denge.

### ADIM 4 — görüntüyü OKU

`KONTRAK-<vid>.png` dosyasını `Read` ile aç. **Görüntü modele doğrudan
verilir.** Artık slayt başlıklarını, fiyatları, URL'leri, terminal
çıktılarını okuyabilirsin.

**Kanıt (ölçüldü):** sentetik test videosundan üretilen tabloda 6 kare
ayrı ayrı okundu — renk barları, kayan beyaz kutunun konumu ve her
karedeki etiketler (`#1 k01.png t=1s`) algılandı.

### Gerçek örnek — 6 video (4 Ekim 2026)

| Video | Süre | Kare aralığı | Görüntüden çıkan |
|---|---|---|---|
| `wsGJqpV8gS0` | 17,8 dk | ~89 sn | typesafe.ai, Trendyol paneli, `100.042,04 ₺` |
| `fMMTrcG0POg` | 6,0 dk | ~30 sn | Claude Code model listesi, Notion bağlantıcı |
| `RLc9OzKV2vg` | 13,5 dk | ~67 sn | shot-composer: **8.041 istek / $0,28** |
| `eX9Sul2Vqdk` | 25,0 dk | ~125 sn | `openai/gpt-5.2-codex`, 100+ skill listesi |
| `zfKhGM1TNgA` | 22,0 dk | ~110 sn | `openrouter ... :free`, Cloudflare 401 |
| `DYdvJCxWd6M` | 34,4 dk | ~172 sn | "200+ models", `Nous Portal $20` |

**Bu sayılar transcript'te yoktu.** Hepsi ekrandan okundu.

### Kalıcı araçlar

| Araç | Ne yapar |
|---|---|
| `3-BETIKLER/video-kume.py` | çoklu video → metadata + altyazı toplu |
| `3-BETIKLER/video-gorsel.py` | tek video → video-only indir → kare → tablo |
| `3-BETIKLER/video-test-pipeline.py` | **çevrimdışı kanıt** (sentetik video üretir) |

> Yeni bir görsel yöntem kurarsan **önce `video-test-pipeline.py` ile
> çevrimdışı kanıtla.** İnternet, hesap, link gerekmez. Kanıtsız
> "çalışıyor" demek yanlış olur.

### ⚠️ GÖRSEL YÖNTEMİN SINIRLARI

| Sınır | Durum |
|---|---|
| **Sesi duyamam** | ❌ Ses içeriği için §1 transcript şart |
| Örnekleme | ⏱ 6-172 sn aralık → **hızlı kesmeler kaçabilir** |
| Konuşan-yüz / ekran kaydı | ✔ fazlasıyla yeterli |
| Süreç gösterimi | ✔ adımlar görünür |
| İnce metin (8px terminal) | ⚠️ 720p'de zor — gerekirse tek kareyi 1080p çek |
| Reklam / araya giren görüntü | ⚠️ kare aralığına denk gelebilir |

### İKİ KANALI BIRLEŞTİRME KURALI

Raporda **ayrı ayrı belirt:**

```
SESTEN GELEN  : ...
GÖRÜNTÜDEN   : ...
AYNI ŞEY     : ...
SADECE GÖRÜNTÜDE OLAN (transcript'te yok): ...
ÇELİŞEN      : ...   <-- başlık "X" diyor, ekran "Y" gösteriyor
```

**"ÇELİŞEN" satırı önemli.** Ölçülen örnek: başlık "Opus 5.5" diyordu,
ekrandaki router `anthropic/claude-opus-4.6` gösteriyordu. Bunu
sessizce geçmek yanıltıcı olurdu.

### ⚠️ İÇERİK GÜVENLİĞİ

Görüntüde **hesap girişi, üyelik açma, şifre alanı** görürsen:
- **Yapma.** Kullanıcının hesabına girme, kimseye kayıt açma.
- Raporda "video şunu öneriyor" diye yaz, **"ben yaptım" değil.**
- ToS riski olan yöntemleri (hesapla erişim gibi) işaretle.

Ölçülen örnek: bir video "API key yok" başlığıyla hesap oturumu
kullanmaya çalışıyordu → raporda **risk olarak işaretlendi, uygulanmadı.**

---

## 1. SES YÖNTEMİ — TEK SATIR UÇ NOKTA (4 Ekim 2026, ölçüldü ✅)

**Tarayıcıya hiç girmeden, tek `fetch` ile TAM transkript gelir.**
Ücretsiz · kayıt yok · anahtar yok · süre sınırı yok.

```
https://youtube-transcript.ai/transcript/VIDEO_ID.txt
```

`VIDEO_ID` = URL'deki `v=` sonrası ya da `youtu.be/` sonrası 11 karakter.

```js
const id = 'dFFokG-5hG8';                       // URL'den alınır
const r  = await fetch('https://youtube-transcript.ai/transcript/' + id + '.txt');
const t  = await r.text();                     // başlık + dil + süre + tam metin
```

### ⚠️ DURUM DEĞİŞTİ — 6 Kasım 2026, ölçüldü: HTTP **401**

```
# API key required
This endpoint needs a free API key (10 requests a day).
Authorization: Bearer YOUR_KEY    |    ...VIDEO_ID.txt?key=YOUR_KEY
```

**Anahtarsız çalışmıyor.** Aşağıdaki tablo 4 Ekim'deki (anahtarsız)
ölçümü gösteriyor — tarihsel kayıt, güncel davranış değil.

**Yerine çalışan yol (aynı gün ölçüldü ✅):** `yt_dlp` ile altyazı indir.
Anahtar yok, hesap yok, video başına ~1 sn.

```python
import yt_dlp
opts = {'quiet': True, 'skip_download': True,
        'writesubtitles': True, 'writeautomaticsub': True,
        'subtitleslangs': ['tr'], 'subtitlesformat': 'vtt',
        'outtmpl': str(klas / 'altyazi')}
yt_dlp.YoutubeDL(opts).download([url])
```

- `info['subtitles']` doluysa **elle yazılmış** altyazı → temiz metin
- `info['automatic_captions']` → ASR, tekrar artefaktı olabilir
- VTT'yi [mm:ss] bloklara çevir, kayan yazı tekrarlarını birleştir
- `info['chapters']` varsa **bölüm ortalarından kare al** — görsel kanal
  zamanlaması bölümlerle hizalanır, rastgele `fps` örneklemesinden iyi

**`fps` filtresinin etiketi yanıltıcı olabilir:** `drawtext %{pts}` çıktı
etiketinin gösterdiği zaman ile karenin gerçek zamanı kayabilir (6 Kasım'da
~13 sn kayma ölçüldü). Kare zamanını **kendi listenden** yaz, etiketten okuma.

**4 video üzerinde ÖLÇÜLDÜ (hepsi HTTP 200, 4 Ekim 2026):**

| Video | Tarayıcıda iz | Uç nokta | Uzunluk |
|---|---|---|---|
| TED — Fei-Fei Li (EN, 15 dk) | 19 iz | ✅ | 11.674 krk · 1.783 kelime |
| TRT anonsu (TR, 5 sn) | **0 iz** | ✅ | 656 krk |
| CNN TÜRK canlı (TR, 44 sn) | **0 iz** | ✅ | 2.122 krk |
| CNN TÜRK Trump (TR, **52 dk**) | **0 iz** | ✅ | **127.886 krk · 17.581 kelime** |

**Bu, eski yöntemin yapamadığını yapıyor:** altyazı izi olmayan videoları
almak. Tarayıcıda 0 iz bulunan 3 videonun **3'ünü** de verdi.

### Yanıtın başlığı ne söyler
```
# Transcript: <başlık>
Source video: <url>
Language: en · Duration: 15:06 · Words: 1783
```

### DİKKAT — ASR tekrar artefaktı
Altyazısı **olmayan** videolarda otomatik ses tanıma devreye girer ve
**tekrar üretir.** Ölçülen örnek:
> "Yani 20.000 liralık liraydı. Yani 20.000 liralık liraydı. Yani 20.000 liralık liraydı."

- Altyazısı olan video → **temiz** metin
- Altyazısı olmayan → **tekrarlı** ama içerik yine kullanılabilir

**Çıktı verirken** hangisi olduğunu `YÖNTEM` satırında belirt.
Tekrar varsa özet yaparken tekrarları birleştir, ham tekrarı aktarma.

### Ne zaman bu yöntem çalışmaz — 404 GÖVDESİ ÖLÇÜLDÜ

3 hatalı ID denendi, **hepsi HTTP 404** ve gövde **makine-okunur sebep** veriyor:

```
# Transcript unavailable

Video ID: XXXXXXXXXXX

Reason: {"error":"YouTube: This video is unavailable"}

Try the interactive tool: https://youtube-transcript.ai/transcript?v=XXXXXXXXXXX
```

```js
if (r.status === 404 || t.startsWith('# Transcript unavailable')) {
  // Reason alanını kullanıcıya **olduğu gibi** aktar — sebebi söylüyorsun
  const sebep = (t.match(/Reason:\s*(.+)/) || [, 'bilinmiyor'])[1];
  return { erleme: true, sebep };
}
```

| Durum | Yapılacak |
|---|---|
| **HTTP 404** | `Reason` alanını oku, kullanıcıya sebebiyle söyle |
| Gövde `# Transcript unavailable` | aynı |
| Gövde `<!doctype html>` | **ID'de geçersiz karakter var** — `v=`'den sonrasını **temizle** |
| Yaş kısıtlı / silinmiş video | `Reason` bunu söyler; §1'e düş, o da olmazsa kullanıcıya bildir |
| YouTube dışı site | Bu skill YouTube içindir |

**Tespit tuzağı:** `{id}.txt` şablonuna **özel karakter koyma** (`*`, `?`).
Geçersiz karakterde uç nokta 404 yerine **HTML sayfası** döndürüyor.

---

## 1.1 YEDEK YÖNTEM — tarayıcıyla oynatıp altyazı oku

**Sadece §0 işe yaramazsa.** Çalıştığı doğrulandı ama kırılgan.

| Adım | Araç | Not |
|---|---|---|
| Başlık / kanal / süre | `webfetch` | Tek satır gelir |
| Altyazı izleri | `browser` | `ytInitialPlayerResponse.captions...captionTracks` |
| Transkript metni | `browser` + oynatma | 25 sn adım, 2,1 sn bekleme |

---

## 1.5 ÖNCE SESSİZE AL — KULLANICI KULAĞI (4 Ekim 2026, zorunlu)

**9 sekme sesli açıldı, EMRE'nin kulağı ağrıdı.** Bu bir kural, istek değil:

```js
// AÇILIR AÇILMAZ, oynatmadan ÖNCE
const v = document.querySelector('video');
v.muted = true;   v.volume = 0;       // ses ASLA açma
```

**Bitince sekmeyi ANINDA kapat** — `browser.tabs.close`. Test bitince
9 sekme birikti, hepsi ses çıkarıyordu.

| | |
|---|---|
| Ses | **KAPALI kalır.** Altyazı metni **görsel** — sesi duymak gerekmez |
| Tab | açıldıktan sonra **en fazla 3-4 medya sekmesi** |
| Bitiş | her `evaluate` sonrası sekmeyi kapat |

---

## 2. Yedek yöntemin ayrıntısı — oynatıp altyazı oku

Bu yöntem bugün 34 saniyelik bir transcript'i güvenilir şekilde çıkardı.

### Ayarlar (atlanırsa hiçbir şey gelmez)

```js
const v = document.querySelector('video');
v.muted = true;   v.volume = 0;       // 1) SESSIZ — her zaman ilk satır
const b = document.querySelector('.ytp-subtitles-button');
if (b && b.getAttribute('aria-pressed') !== 'true') {
  b.click();                          // 2) altyazı kapalıysa aç
  await new Promise(r => setTimeout(r, 1000));
}
try { await v.play(); } catch (e) {}  // 3) PAUSE OLMADAN ÖNCE OYNAT
```

### 2.1 Altyazı izini doğrula — `[]` boş değil, ERKEN OKUMA

**4 Ekim 2026'da ölçüldü:** sayfa açılır açılmaz `captionTracks` okundu,
`[]` geldi — ve "bu videoda altyazı yok" sandım. **YANLIŞT.** Aynı videoda
**19 iz** vardı. Sebep: `captions` nesnesi henüz doldurulmamıştı.

```js
// YANLIŞ: erken okuma -> [] -> "altyazı yok" hükmü (tehlikeli)
const p = window.ytInitialPlayerResponse;
const iz = p.captions.playerCaptionsTracklistRenderer.captionTracks;  // []

// DOĞRU: önce varlığını doğrula, sonra oku
const p = window.ytInitialPlayerResponse;
if (!p?.captions?.playerCaptionsTracklistRenderer?.captionTracks?.length) {
  return { izSayisi: 0, karar: 'bu videoda altyazı izi GERÇEKTEN yok' };
}
```

**Kural:** `[]` gördüğünde önce `p.captions` **var mı** diye bak.
Ayrılma noktası: `p.captions` nesnesi var ama dizi boşsa → gerçekten yok.
`p.captions` **yoksa** → henüz yüklenmedi, 2 sn bekle ve tekrar oku.

### 2.2 Künye satırını tanı ve VAZGEÇ — iz seçilemez

**4 Ekim 2026'da kök neden ölçüldü.** Önce denenen (ve YANLIŞ çıkan) kural:
"iz seç → `kind`ı olmayan = orijinal". Gerçek veri:

```
video: TED konuşması (İngilizce), 19 altyazı izi
izler : 19'unun 19'u da  kind: null     ← HİÇBİRİ otomatik-üretim değil
sıra  : ar, zh-CN, zh-TW, id, fr, ...   ← alfabetik, orijinal İLK DEĞİL
audioTracks: 1 adet, id.simleText = null
```

**Sonuç: YouScript verisi "hangisi orijinal" bilgisini vermiyor.**
`!c.kind` kuralı Arapçayı seçiyor (`orijinalKodu: "ar"`), video İngilizce.
Bu yüzden `setOption('.en')` çağrısı çalışsa bile sonuç boş geldi.

**ÇÖZÜM: iz seçmeye çalışma. Künye satırını tanı ve §0'a dön.**

```js
const KUNYE = /^(Çeviri|Gözden geçirme|TCC|Transcription|Translated by|Subtitles by)/i;
// döngüde ilk 3 örnekte künye satırı varsa → bu iz işe yaramaz
```

**Künye örnekleri (gerçek ölçüm):**
`Çeviri: Ozay Ozaydin  Gözden geçirme: Eren Gokce`

| Tespit | Yapılacak |
|---|---|
| İlk 3 örnek **hep aynı** | bayat metin → künye/yanlış iz |
| Künye satırı görünüyor | yanlış iz |
| Metin boş | iz yüklenmemiş → 2 sn bekle, bir kez daha dene |

Künye yakalanırsa **tarayıcı yolunu bırak → §0 uc noktasına dön.**
Zaten §0 bu tuzağa hiç düşmüyor, altyazı izine bakmıyor.

**Denenmiş ve işe yaramayan (tekrar etme):**
- `movie_player.setOption('captions','track',...)` → çağrılıyor, sonuç boş
- `video.textTracks` → `length: 0` (YouTube doldurmuyor)
- `.ytp-menu-service-renderer` → `0` öğe, `.ytp-settings-menu` yüksekliği `0`
- Ekran görüntüsü → pencere görünmüyorsa alınamıyor

### 2.3 Türkçe videolarda iz genelde yok

**4 Ekim 2026'da 5 video test edildi → 0 iz:**
CNN TÜRK canlı yayın · TRT · Trump CNN Türk röportajı · Aliyev · Big Buck Bunny

Yerli haber/canlı yayınlarda otomatik altyazı üretilmiyor.
**Bu videoda altyazı yok** demek **nadir**, o yüzden önce 2.1'i uygula.

### Çekme döngüsü

```js
const cikti = [];
for (let s = 10; s < v.duration; s += 25) {
  v.currentTime = s;                  // sıralı ileri atla
  await new Promise(r => setTimeout(r, 2100));   // bekleme >= 1800ms
  const c = document.querySelector('.ytp-caption-window-container');
  const t = (c ? c.innerText : '').replace(/\n+/g, ' ').trim();
  if (t) cikti.push('[' + s + 's] ' + t);
}
```

**Adım aralığı:** kısa video 20-25 sn · uzun video 40 sn
**Bekleme:** 1800-2500 ms. Daha azı bayat metin döndürür.

---

## 3. Tuzaklar — bugün hepsine düştüm

| Tuzak | Belirti | Çözüm |
|---|---|---|
| **Duraklatınca cue donar** | Her örnekte aynı metin | **Oynatırken** seek et |
| **Altyazı kapalı** | Boş metin | `.ytp-subtitles-button` → `aria-pressed` kontrolü |
| **`pause()` sırası** | `oynuyor:false` her zaman | Durumu **önce** oku, sonra durdur |
| **Bekleme kısa** | Eski metin tekrarı | 1800 ms altına inme |
| **Adım çok sık** | Hep aynı cümle | 25 sn'den sık gitme |
| **Otomatik oynatma engeli** | `play()` reddedilir | `v.muted = true` **önce** |
| **60 sn tool limiti** | evaluate kesiliyor | Uzun videoyu **parçala** (700 sn + 700 sn) |
| **`hataVar` bayat hata** | Eski hata okunur | Benzersiz işaret koy, ya da sayfayı tazele |

---

## 4. Çalışmayan yollar — tekrar deneme

| Yöntem | Sonuç | Neden |
|---|---|---|
| `captionTracks[].baseUrl` + `fetch` | **200, boş gövde** | Sayfa bağlamında `pot` (proof of origin) jetonu istiyor |
| `&fmt=json3` | **200, boş gövde** | Aynı |
| "Transkripti göster" butonu | Panel açılır, **segment 0** | Panel doldurulmuyor |
| Tıklama simülasyonu | Etkisiz | `pointerdown/mousedown` yeterli değil |

**Bu dördünü deneyip zaman kaybetme.** Oynatıp oku.

---

## 5. Yedek yol — altyazı hiç yoksa

Bazı videolarda iz var (`captionTracks` dolu) ama YouTube isteği atmıyor.
Bugün `HERMES AGENT` videosunda bu oldu: iz `tr/asr` var, `aria-pressed=true`,
**ama hiç `timedtext` isteği yok** ve `googlevideo` istekleri `failed`.

Bu durumda:

```js
// 1. Ağda timedtext isteği var mı?
await tools.browser.network.list({ tabID, limit: 80 })
// url'de 'timedtext' geçiyor mu diye bak

// 2. Varsa yanıt gövdesini oku
await tools.browser.network.get({ tabID, id, includeBody: true, maxBodyChars: 20000 })
```

**İstek hiç yoksa bu videonun içeriğine erişemiyorum.** Bunu uydurma.
Kullanıcıya açıkça: *başlık + açıklama alındı, altyazı erişilemedi.*

---

## 6. Uzun video — parçalama

Tool 60 saniyede kesiyor.

```
1. çağrı: 0 → 700 sn   (~17 örnek × 2.1 sn = 36 sn)
2. çağrı: 700 → son   (~17 örnek)
```

Değişkenler sekmede kalsın, her parçada yeniden tanımlama gerekmez.

---

## 7. Çıktı biçimi

Kullanıcıya şu sırayla ver:

```
BAŞLIK  : <başlık>
KANAL   : <kanal> · <süre>
YÖNTEM  : altyazı ile çekildi / altyazı yok, sadece başlık-açıklama

ÖZET
- 3-6 madde, içerikten çıkarılmış

ÖNEMLİ ALINTILAR
- "[120s] ..." gibi zaman damgalı, öğrenmeye değer kısımlar

BİZE NE EDER
- Bu bilgi hangi işe yarar, somut olarak

DOĞRULANMADI
- Ses tonu, görsel, gösterim · duyulmayan kısımlar
```

**Son bölümü atlamak yanıltıcı olur.** Altyazıdan görsel ve ton bilgisi çıkmaz.

---

## 8. Değerlendirme kalitesi — altyazı sınırları

Otomatik altyazı **adları ve ürünleri bozar.** Örnekler:

| Gerçek | Altyazıda çıkan |
|---|---|
| Claude | "Cloud", "Clarigravity" |
| AntiGravity | "Antigravity", "Gravity" |
| Hermes Agent | "HERMES AGENT" (başlıkla karışabilir) |

**Kurallar:**
- Ürün/model/araç adını transcript'ten değil **başlık ve açıklamadan** doğrula
- Emin olmadığın ismi tırnak içinde yaz
- Altyazı cümlesi anlamsızsa **uydurma düzeltme** — olduğu gibi aktar

---

## 9. Kanal taraması

Kanal sayfası (`/@kanal/videos`) için:

1. `webfetch` **içerik vermez** — tarayıcı şart
2. `document.body.innerText` en kararlı yöntem (DOM sorguları kararsız)
3. `a[href*="watch?v="]` ile ID'leri çıkar, tekrarlıları ele
4. İçerik boş dönerse sayfayı tazeleyip tekrar dene — **YouTube tembel yükler**

```js
Array.from(document.querySelectorAll('a[href*="watch?v="]'))
  .map(a => {
    const h = a.getAttribute('href') || '';
    const i = h.indexOf('v=');
    return i < 0 ? null : (h.slice(i+2).split('&')[0] + ' :: ' +
      (a.getAttribute('title') || a.textContent || '').trim().slice(0,80));
  })
  .filter(Boolean)
  .filter((x,i,a) => a.indexOf(x) === i);
```

**Not:** `document.body.innerText` her zaman çalışır, `innerHTML` ve karmaşık
sorgular sıklıkla boş döner. Basit tut.