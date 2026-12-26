# TEKNİKLER.md — internetten öğrenilen, stüdyoya işlenen teknikler

Kaynak: 3 video, iki kanallı inceleme (görsel kontakt tablosu + transkript).
Tarih: 2026-11-10. Her teknik için: **ne** / **bizde karşılığı** / **kural**.

---

## V1 — XField akışı (JMu3BPG123w, 24 dk, TR)

Tek sohbette animasyon üretimi: Claude + XField MCP.

| # | Teknik | Bizde karşılığı |
|---|---|---|
| 1 | **Plan → onay → üret.** Model önce plan sunar, insan onaylar, sonra üretir. Koşarken araya girme — üretimi kesmek çıktıyı bozar | BRIF.md zaten "sahne listesi onaylanmadan kod isteme" der. EK: render koşarken prompt'u değiştirme; bitir, kontakt tablosunda incele, sonra tek komutta düzelt |
| 2 | **Karakter referans sayfası:** her videoda aynı karakteri kullandıran referans görsel | Biz daha radikaliz: maskot `drawMaskot()` ile **koddan** çiziliyor → drift matematiksel olarak imkânsız. Referans sayfası gerekmez. Bunu avantaj olarak yaz |
| 3 | **Kompozisyon: %60 durağan görsel + %40 video klip.** Durağan görseller yavaş zoom ile hareketlendirilir | Bizim tarz zaten bu: kart + zoom (prova.html s1'de 2.4→1 zoom). Kural: klip gerekirse gerçek panel ekran kaydı (STIL.md) |
| 4 | **Kare başına farklı video modeli:** Seedance 2.5 / Kling 3.0/4.0 karışık | N/A — biz video üretimi için kod kullanıyoruz, model karışımı yok. Yerine: sahne başına farklı draw tekniği (kart/çizim/zoom) |
| 5 | **Seslendirme:** Eleven Labs V4 | Biz: yerel faster-whisper ile transkript, ses sentezi yerel (MMS-TTS / F5-TTS-Turkish önbellekte) veya EMRE sesi. Bulut ses API'si yok |
| 6 | **Senaryodan önce gerçek veri araştırması:** anlatılacak konu hakkında gerçek bilgi topla, sonra yaz | KURAL: OYS paneli gerçek veri (salt-okuma). Uydurma sayı yok — "gerçek veri" videosunun tam da dediği bu |
| 7 | **Kanal kimlik paketi:** isim/handle/slogan/renk/profil/banner/thumbnail hep aynı tarz | STIL.md paleti zaten sabit. EK: her videoda aynı kart düzeni + aynı vurgu rengi + aynı kapanış sahnesi |
| 8 | **Algoritma kuralları:** düzenli periyot (2 günde bir), düzensizlik = negatif sinyal, thumbnail tutarlılığı şart | Not olarak kayıt: yayın tarafı kararı, stüdyo tekniği değil |

---

## V3 — Karakter tutarlılığı / Soul ID (evkFtjqsBHQ, 12 dk, TR)

Problem: **karakter drifti** — görsel üretim modelinin hafızası yok; her
üretimde yüzü sıfırdan kurar. Referans versen bile "sonsuz yüzden birini"
üretir.

**Eski 3 çözüm ve sınırları:**

| Çözüm | Sınır |
|---|---|
| Detaylı yüz promptu | Garanti yok; prompt'un yarısı yüze gider, sahneye yer kalmaz |
| Referans görsel | İlk üretimler tutar, 15-20 üretimden sonra kayar |
| LoRA eğitimi | En sağlam ama GPU + veri seti + teknik iş; çoğu kişi giremez |

**Soul ID yöntemi:** 20-80 fotoğraf → karakter eğit (~5 dk) → hem görselde
hem videoda "element" olarak kullan. Aynı karakter kafasını çevirirken bile
bozulmuyor.

**Kare seti toplama hilesi (bize lazım olabilecek tek kısım):**
ana kareyi video üretimine ver → kafasını yavaşça çevirt → 5 sn klipten
8-10 kare çıkar. Aynı videodan çıkan kareler zorunlu olarak aynı kişi,
farklı açılar bedava gelir.

**Ayıklama:** 20 kareyi yan yana koy, benzemeyeni at. "Zayıf kare eğitimi
bozar. Atmak bedava, atın."

**Dürüst sınırlar (videonun en değerli kısmı):**
- Kimlik tutarlılığı sihir değil; kompozisyon kurmaz, kötü promptu iyileştirmez
- Çıktı kalitesi büyük ölçüde yüklediğin 20 fotoğrafa bağlı
- Çok uzak plan / yüzün yarısının kapandığı karede hiçbir sistem garanti vermez

**Test yöntemi:** aynı 5 prompt, tek değişken Soul ID açık/kapalı → kaçı tuttu
say. (Bu, bizim "ölçmeden iddia yok" kuralımızın aynısı.)

**Bizim dersimiz:** maskot için drift problemi **koddan çizerek** çözülüyor —
`drawMaskot(x, y, ifade, t)` her karede deterministik. ComfyUI'dan üretilecek
maskot görseli sadece **tasarım referansı**; final kareler kodun çizdiği.
Görsel-üretim tarafında bir karakter serisi yapılırsa (kapak, thumbnail):
tek kare → kafa çevirt → kare çıkar hilesi + ayıklama geçerli.

---

## V2 — Motion Canvas generator'ları (wGkazw8x1Dg, 12 dk, EN)

GÖRSEL KANAL (kontakt tablosundan):
- "Make videos programmatically" — kodla video üretimi (Remotion/Motion Canvas)
- `yield* rect().position.x(300, 1)` — generator söz dizimiyle tween
- "CRASH COURSE GENERATORS" — `function* generator(i) {...}` yapısı
- `export class SillyEmoji extends Node` — sahne öğesi = sınıf, davranış = metod
- GitHub "Motion Canvas Examples" deposu

SES KANALI (yerel Whisper, EN, small model — altyazı 429 yediği için):
- Neden kod: Premiere 3 kez çöktü + aylık $70 → kodla video
- Adaylar: Manim (Python, matematik animasyonu) → ret; Remotion (React +
  headless, `useCurrentFrame` kare numarası bazlı) → "işleri taşırken
  dağınıklaşıyor" → ret; **Motion Canvas** (TypeScript, sıralı akış) → seçim
- 5 temel kavram: Sahne · Düğümler (JSX veya düz örnek; metin/daire/dikdörtgen/
  görsel/video/kod bileşeni; özel düğüm yazılabilir) · Yerleşim (Flexbox
  benzeri layout) · Animasyon (generator) · Sinyaller (reaktif durum)
- **Generator modeli:** `function*` içinde `yield`; her kare bir yield.
  Değişiklik iki yield arasında uygulanır. `position.x(300, 1)` = 1 saniyede
  x=300'e git; 3. argüman easing.
- **Sinyaller:** konum/opaklık/ölçek zaten sinyal; özel düğüme özel sinyal
  eklenebilir (`silliness` → dil uzunluğu). `createSignal` ile türetilmiş
  değer: yarıçap sinyali değişince dairenin alanı da ekranda güncellenir.
- **Zaman olayları (en özgün özellik):** `waitFor(saniye)` yerine
  `waitUntil('olayAdi')` → olay editörde görünür, sürüklenerek taşınır;
  taşıyınca SONRAKİ olaylar da kayar (kurgu kesince istenen bu); tek olayı
  taşımak için Shift; olaylar kodda bitişik yazılmaz; `useDuration()` ile
  "sonraki olaya kadar süren animasyon".
- **İş akışı kazanımı:** zaman olayları sayesinde seslendirme EN SONA
  alınabiliyor (klasikte ses önce kaydedilir, kurguda değişince yeniden
  kayıt). Animasyon önce + ses sonra = yeniden kayıt derdi biter.
- **Dürüst sancılar:** elle konumlama/zoom zahmetli (değeri değiştir,
  tekrar render, tekrar bak; sürükle-bırak yok); topluluk Premiere/AE kadar
  büyük değil.

### Bizim dersimiz (V2)

Kod = deterministik video felsefesi aynı. Fark: onlar `yield*` ile **zaman
akışı** (tween listesi), biz `draw(t)` ile **saf fonksiyon** (her t anında
ekran ne gösterir). Bizim model geri sarmada ve tek kare doğrulamada (`?t=`)
üstün; kare numarası bazlı olmanın Remotion eleştirisi (düzenleme dağınıklığı)
bizde sahne listesiyle çözülü — her sahnenin kendi zaman penceresi var,
bir sahneyi taşımak kendi sayılarını değiştirir.

**Alınacak 3 fikir:**

1. **Adlı zaman olayları:** sahne zamanlarını ham saniye yerine adlı
   olaylarla yaz (`olaylar = {giris: 0, kapak: 2.9, icerik: 6.0, ...}`).
   `draw(t)` bu sözlüğü okur; bir olayı kaydırınca sonrası otomatik kayar.
   Whisper kelime zamanları zaten hazır olay seti.
2. **Türetilmiş değer deseni:** ekranda tekrar eden sayıyı sinyal gibi
   türet (`alan = PI * r(t) ** 2`), kopyala-yapıştır sabit yok.
3. **Ses sonra iş akışı:** EMRE'nin sesi geç gelirse animasyon adlı
   olaylarla önce üretilir; ses geldiğinde kelime zamanları olaylara
   bağlanır (transkript.py + `window.__altyazilar`). Yeniden kurgu derdi
   kalmaz.
