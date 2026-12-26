---
name: ses-yonetmeni
description: Video anlatıcısı (voiceover) üretimini yönetir — TTS motoru ve konuşmacı seçimi, noktalama ile tonlama, cümle ritmi, okunuş sözlüğü, hız kararı ve dinleme testi protokolü. Bir videoya ses yazarken/seslendirirken, "ses robotik / duygusuz / monoton" dendiğinde, ses örneği karşılaştırırken, VO/SESLENDIRME metnini düzenlerken veya ses/hız/motor ayarını değiştirirken kullan.
---

# Ses Yönetmeni

Amaç: seslendirme "okunmuş metin" gibi değil, **"biri anlatıyor"** gibi çıksın.

Ana fikir: duygu ayardan gelmez, **metnin kurgusundan ve sesin seçiminden** gelir.
Motor ayarı sadece tavanı belirler. Kötü yazılmış metni hiçbir motor kurtarmaz.

---

## 1. Ölçülmüş sözleşme (otopilot, okunarak doğrulandı)

| Ne | Değer | Kaynak |
|---|---|---|
| Girdi metni | `uretim/<is>/Voice/SESLENDIRME-TAM-METIN.txt` | `lib/ses-uret.js#L3` |
| Bölme kuralı | **Paragraflar boş satırla ayrılır** (satır sonu değil) | `lib/ses-uret.js#L116` |
| Çıktı parça | `Voice/parts/NNN.mp3` (paragraf = 1 parça) | `lib/ses-uret.js#L4` |
| Kelime zamanları | `Voice/kelimeler.json` (paragraf başına, parça-göreli ms) | `lib/ses-uret.js#L5` |
| Render'ın okuduğu | `Voice/zamanlama.json` (son yazılan, atomik) | `lib/ses-uret.js#L6` |
| Paragraflar arası nefes | **0,35 sn** — sabit | `lib/ses-uret.js#L24` |
| Hız | **TEK ve global** (`sesHizi`, örn. `+7%`) — paragraf başına hız YOK | `lib/ses-uret.js#L104` |
| Okunuş sözlüğü | `okunus: {"GPU": "G P U"}` — yalnız TTS'e uygulanır, altyazı özgün metinle kurulur | `lib/ses-uret.js#L14` |
| Motor seçimi | `sesMotoru`: `otomatik` \| `edge` \| `azure` \| `piper` | `lib/ses-motor.js#L18` |
| Motor değişimi | TÜM işi baştan seslendirir (karışık motor yok) | `lib/ses-uret.js#L15` |
| Paragraf düşerse | `zamanlama.json` yazılmaz, çıkış kodu **4** (sessiz atlama yok) | `lib/ses-uret.js#L9` |
| Süre sapması uyarısı | %15 | `lib/ses-uret.js#L26` |

**Sonuç:** elindeki gerçek manivelalar şunlardır — (1) konuşmacı sesi, (2) tek global hız,
(3) paragraf kırılımı ve noktalama, (4) okunuş sözlüğü, (5) motor. Başka manivela yok.

## 2. Motorun YAPAMADIĞI (ölçüldü — vaat etme)

- **Edge: SSML duygu stilleri kullanılamaz.** `lib/ses-motor-edge.js#L88` yalnız
  düz metin + `{ rate }` gönderir. `express-as`, `emphasis`, `pitch` jestleri yok.
- Yani "empatik ton", "heyecanlı anlatım" gibi hazır duygu ayarı **beklemeyeceksin**.
  Duygu metinden ve ses seçiminden üretilir.

## 3. Tonlama nasıl üretilir (asıl iş)

**Noktalama = tonlama kumandası.** Motor bunları nefes ve ton olarak okur:

| İşaret | Etki |
|---|---|
| Virgül | kısa nefes, düşen ton |
| Nokta | tam durak, karar tonu |
| Em dash (—) | kesme, anlık yön değişimi |
| Üç nokta (…) | tereddüt, düşünme |
| Soru işareti | yükselen ton |
| İki nokta (:) | "şimdi söyleyeceğim" hazırlığı |

Kurallar:

1. **Anahtar kelimeyi kısa cümlede yalnız bırak.** Vurgu, cümlenin kısalığından doğar.
   Uzun cümleyle aynı işi bir daha yapma.
2. **Uzun/kısa değişimliliği kur.** Art arda aynı uzunlukta cümleler monotonluğun
   bir numaralı sebebidir.
3. **Paragraf = tek düşünce.** Aralarındaki 0,35 sn sabit nefes, ritim kurduğun tek
   büyük duraktır; 3-6 cümlelik paragraflar iyi çalışır.
4. **İlk cümle kısa ve somut olsun** (3 sn kuralı: ilk 3 saniyede kalma sebebi).
5. Konuşma dilini yaz: kısaltmaları aç ("do not" değil "don't"), pasif değil etken.
6. **TTS metninde BÜYÜK HARF yığını yazma** — heceleme riski. Vurgu istiyorsan
   cümleyi kısalt ya da `okunus` kullan.
7. Sembol ve sayıyı okunacağı gibi yaz: `%50` → "yüzde elli", `3.5` → "üç buçuk".
   Kısaltmayı (GPU, AI) metinde bırak, `okunus` sözlüğüne karşılığını yaz.
8. Aynı cümlede üçten fazla yan cümle kurma — motor uzun bağımlılıkta tonu düşürür.

## 4. Hız kararı

- İngilizce anlatıda **+0% … +5% doğal**, `+7%` (otopilot varsayılanı) üst taraftır.
- **Süre tutmuyor diye hızı +10'un üstüne çıkarma — metinden kelime at.** Hızlandırmak
  anlaşılırlığı bozar; kelime silmek bozmaz.
- Ölçülen kök neden (5 Ekim): eski nesil ses + yüksek hız = "robotik" algısı.
  Bir örneği robotik bulduysan **önce sesi değiştir**, sonra hızı düşür.
- Konuşma hızı hedefi: **4,0–4,7 kelime/sn** (ölçülmüş reels ortalaması,
  aşağıda §8 kaynağı). Ölç: `kelime sayısı / süre`.

## 5. Ses seçimi — ölçülmüş durum (5-6 Ekim 2026)

| Seçenek | Türkçe fonem (ı/ü/ş) | Kelime zamanı | Durum |
|---|---|---|---|
| Edge `en-US-*` | — (İngilizce) | var | Çalışıyor; **resmî değil**, ticari netlik zayıf |
| Edge `tr-TR-*` | doğru | var | Çalışıyor |
| Piper (ONNX) | **eksik** — yabancı aksan | yok | Yerel, hızlı ilk ses (0,35 sn) |
| Facebook MMS-TTS TR | doğru | yok | Yerel VITS, hafif sentetik ton |
| Kokoro TR ONNX | doğru (espeak-ng tr) | yok | Yerel |
| XTTS-v2 | — | — | **Kurulamadı** (Python sürüm sınırı + torch cpu derlemesi) |

Karar kuralı: **tek ses** — videoda ses değişmez. Kararı EMRE'nin kulağı verir (§6).

## 6. Dinleme testi protokolü (zorunlu)

Kıyas adil olsun diye **aynı metin, aynı hız, yalnız ses değişir**.

1. Test cümlesi sabit: `lib/ses-uret.js#L60-L66` içindeki `ORNEK_METIN` kullanılır.
2. Hazır örnekler: `C:\Users\EMRE\Desktop\Projelerim\Otopilot Projesi\kopru\ses-ornek\` (8 dosya, 5,74–6,91 sn).
3. **Ses çalmadan ÖNCE haber ver** ("N ses dinleyeceksin, hazır ol") — AGENTS 6.28.
4. Ben sesi **duyamam**. Teknik ölçüm (süre, boyut, seviye, eksik paragraf) benim işim;
   "kulağa nasıl geldi" EMRE'nin işi. Ölçümü beğeni sanmayacağım.
5. Dinlerken sorulacak 5 soru: (a) robotik mi, (b) vurgu doğru kelimede mi,
   (c) nefes duyuluyor mu, (d) telaffuz doğru mu, (e) son kelime kesik mi.

## 7. Doğrulama — yayına çıkmadan

| Ölçüm | Komut / yol | Geçme ölçütü |
|---|---|---|
| Eksik paragraf | `seslendir.js` çıkış kodu | 4 değil |
| Süre + hız | `kelimeler.json` / `zamanlama.json` | 4,0–4,7 kelime/sn |
| Parça bütünlüğü | `Voice/parts/NNN.mp3` sayısı = paragraf sayısı | tam eşit |
| Loudness / tepe | ffmpeg `loudnorm` / `ebur128` (miks sonrası) | ≈ −14 LUFS, ≤ −1,5 dBTP |
| Metin ses uyumu | mümkünse yeniden transkript edip script ile karşılaştır | kelime kaybı yok |

- **Son kelimeyi fade etme.** (Ölçülmüş hata: kuyruk kırpılırsa kelime yarım duyulur.)
- Anlatıcıyı, gerçek bir kişinin konuştuğu görüntünün üstüne bindirme.
- Metni değiştirdiğin an ses **geçersiz** olur (`guncelMi` özet karşılaştırır,
  `lib/ses-uret.js#L71`); değişiklikten sonra seslendirmeyi yeniden koş.

## 8. Kaynak ve atıf

- `nateherkai/herk-edit-kit` (MIT) — `docs/EDITING-PLAYBOOK.md`: 4,0–4,7 kelime/sn,
  nefes 0,2–0,4 sn, "sesi asla hızlandırma", ses satırlarını eşit seviyeye getir,
  son kelimeyi fade etme, anlatıcıyı konuşan kişinin üstüne bindirme, −14 LUFS.
  Kurulmadı; salt okunur incelendi (17 Ekim 2026).
- otopilot sözleşmesi: `lib/ses-uret.js`, `lib/ses-motor-edge.js` (kendi kodumuz).
- Ses motoru ölçümleri: Gemini `TTS-3-KARSILASTIRMA.md`, `XTTS-OLCUM.md` (5 Ekim 2026).
