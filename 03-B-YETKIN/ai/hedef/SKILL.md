---
name: hedef
description: Belirsiz istekleri yürütülebilir ve doğrulanabilir hedefe çevirir; birbirine karışmış kavramları ayrıştırır, kötü soruları ajanın çözebileceği soru kâğıtına döndürür. Kullanıcı "ne yapmak istediğim belli değil", "bu nasıl çalışır", "şunu kastediyorum", "hedefim ne", "bu soru iyi mi", "kafam karışık" derse kullan.
---

# Hedef Netleştirme ve Soru Kalitesi

Bir cümle iki işi yapmak zorunda: **sonraki adımı belirlemek** ve **bitişi tanımak.**
İkisi de belirlenebiliyorsa hedef kullanıma hazırdır.

---

## İlk soru: söyleyebiliyor musun?

Wittgenstein'ın çizdiği sınır:

- Yapabilirim ama **anlatamıyorum** → sadece kendim yaparım
- Anlatabilirim ama başkası anlamıyor → başkasına yaptırırım (eski kaldıraç)
- Gizlimi açık hâle getirip **kurala dönüştürürsem** → yapay zekâya yaptırırım (yeni kaldıraç)

**Kural:** Bir şeyi yapamıyorsan önce kurala çevirmeye çalış. İkinci denemede soruyu sor.

---

## Adım 1 — Kavram ayrıştırma

Kullanıcının cümlesindeki belirsiz kelimeleri tek tek ele al.

**Her kelime için sor:** Bu kelime iş yapıyor mu?

Cevabı etkileyen altı şeyden birini değiştiriyorsa **iş yapıyor:**

| Etkilediği | Örnek |
|---|---|
| Teslim edilebilir şey | "bir CSV tablosu" |
| Kim kullanacak | "editör çalışanları için" |
| Kapsam / biçim | "sadece ana sayfa için" |
| Nasıl yapılacak | "Next.js App Router'da" |
| Kabul sonucu | "1 sn'de açılmalı" |
| Kaynak / risk sınırı | "ücretsiz olanlar" |

**Yanlış test:** "Bu kelimeyi silsek cümle hâlâ anlamlı mı?" — bu işe yaramaz.
Cümle anlamlı kalmaya devam eder ama teslim edilen şey değişmiştir.

> "CSV formatında veri tablosu teslim et" → "CSV"yi sil. Cümle okunuyor, ama teslim
> edilen şey değişti. **Yani iş yapıyor.**

**Bir kelime farklı insanlarda farklı anlama geliyorsa kavram bozuktur.** Sor.

---

## Adım 2 — Hedef denetimi

Hedefin verildiğinde şunu sor: **Bu cümle bir sonraki adımı belirliyor mu?**

| Kontrol | Soru |
|---|---|
| Eylem | Hangi iş yapılacak, tek cümle? |
| Nesne | Hangi dosya / tablo / sayfa / sistem? |
| Sınır | Neyi **kapsamıyor**? |
| Kabul | Bittiğini nasıl anlarım? |
| Doğrulama | Hangi komutla / hangi ölçümle kanıtlarım? |

**Kabul satırı en kritiği.** "Daha hızlı olsun" kabul değildir.
"Ana sayfa 402 KB → 209 KB ve build geçiyor" kabul **ve** doğrulamadır.

### Sadece gerçekten eksik olanı sor

Kullanıcının zaten söylediğini **tekrar sorma.** Güvenle çıkarım yapabiliyorsan
yap ve çıkarımı belirt:

> "CSV çıktısı istediğini varsayıyorum. Değilse söyle."

Yalnızca cevabı **teslim edilen şeyi veya kabul sonucunu değiştirecekse** sor.

---

## Adım 3 — Soru kalitesi

Kullanıcının sorusu kötüyse **önce cevaplama, soruyu düzelt.**

### Kural 1 — Önce olguyu sabitle

"İyi yapamıyorum" gibi sorular cevaplanamaz. Gözlenebilir olguya çevir.

| Kötü | İyi |
|---|---|
| Neden içerik satmıyor? | Son 10 günde 8 yazı var, 3 satış. İlk yazı 2. gün, son 2 gün. |
| Bu hata neden oluyor? | Kullanıcı adı 3 karakterden kısa olunca HTTP 400 dönüyor. 2 günde 14 kez oldu. |

**Olgu sabitlenmeden neden aranmaz.**

### Kural 2 — Çelişkiyi ortaya çıkar

Sorunun gücü çelişkiden gelir. Çelişki yoksa analiz genel kalır.

| Çelişki türü | Örnek |
|---|---|
| Veri | Açılma oranı normal, dönüşüm düşük |
| Davranış | "İlgileniyorum" diyor, ödemiyor |
| Beklenti | Bu değişiklik işe yarayacak sanmıştım, sonuç değişmedi |
| Kaynak | Otomatikleştirmek istiyorum, karar kafamda |
| Kısıt | Dönüşüm artacak ama fiyat düşemeyecek |

**Bulduğun çelişkiyi kullanıcıya göster.** Çoğu zaman cevap zaten oradadır.

### Kural 3 — Kısıt alanını kur

Ajanın dolaşacağı yarıçapı çiz. Verilmezse ajan varsayılan varsayar.

```
KISIT: dosya sayısı değişmeyecek · dış bağımlılık yok · iki dosya
KABUL: 3 sayfa HTTP 200, konsol temiz, build geçiyor
KAPSAM DIŞI: yeni test altyapısı
```

### Kural 4 — Otomasyon derecesini belirle

| Soru | Cevap |
|---|---|
| Veri mevcut mu, erişilebilir mi? | Yoksa otomasyon başlamaz |
| Kural yazılı mı, yoksa kafada mı? | Kafadaysa önce kural yaz |
| Yanlış yapmanın maliyeti ne? | Yüksekse insan onayı ekle |
| Sonucu ölçebiliyor muyum? | Ölçemiyorsan otomasyon iddia edilemez |

**Sonuç üç şekilde olur:** tam otomatik · insan onaylı otomatik · otomatikleştirilemez.
Hangisi olduğunu açıkça söyle.

---

## Çıktı biçimi

```
HEDEF      : <tek cümle eylem + nesne>
KABUL      : <ölçülebilir koşul>
DOĞRULAMA  : <hangi komut/ölçüm>
KAPSAM DIŞI: <ne yapılmayacak>
BELİRSİZ   : <sadece gerçekten eksik olanlar>
```

Belirsiz hiç yoksa **"BELİRSİZ: yok"** yaz ve başla — uydurma soru üretme.

---

## Sık yapılan hata

| Hata | Doğrusu |
|---|---|
| Kullanıcının söylediğini tekrar sormak | Çıkarım yap, belirt |
| Kabul yerine "iyi olur" yazmak | Sayı yaz |
| Doğrulanamayan hedefe "tamam" demek | Ölçüm yolu yoksa önce ölçüm yolu kur |
| Belirsizliği çözmeden başlamak | En fazla 1-2 netleyici soru, sonra işe koyul |