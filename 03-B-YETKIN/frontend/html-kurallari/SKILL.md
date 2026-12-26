---
name: html-kurallari
description: HTML yazma ve denetleme kuralları — semantik yapı, başlık hiyerarşisi, erişilebilirlik, form etiketleri, meta viewport, güvenli içerik kaynakları. HTML sayfası yazarken, sayfa denetlerken veya erişilebilirlik sorunu çözülürken oku.
---

HTML Kuralları

Bilgi düzeyim yüksek (~82), uygulama düzeyim iyi (~76). Güçlü yanım anlamsal yapı,
erişilebilirlik ve tablo düzeni. Bu dosya sayfa iskeleti, başlık hiyerarşisi ve
erişilebilirlik kontrollerini toplar.

Önce `genel-kodlama.md` kurallarını uygula.

---

## 1. Sayfa iskeleti (her sayfada)

```html
<!DOCTYPE html>
<html lang="tr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sayfa Başlığı | Site Adı</title>
  <meta name="description" content="Sayfanın 1-2 cümlelik özeti.">
</head>
<body>
  <header>...</header>
  <nav aria-label="Ana menü">...</nav>
  <main>
    <h1>Sayfanın ana başlığı</h1>
    ...
  </main>
  <footer>...</footer>
</body>
</html>
```

- `lang="tr"`: ekran okuyucu ve tarayıcı doğru dili bilir.
- `<meta charset="utf-8">` dosyanın ilk 1024 baytı içinde olsun. Dosya da UTF-8 kaydedilmeli
  (kodlama uyuşmazlığı Türkçe karakterleri bozar).
- Viewport etiketi yoksa mobilde sayfa masaüstü genişliğinde çizilir.
- Her sayfanın benzersiz bir `<title>` değeri olsun.

## 2. Başlık hiyerarşisi

- Sayfada **bir tane** `<h1>` olsun; sayfanın ana konusunu söylesin.
- Seviye atlama: `h1` altında `h2`, onun altında `h3`. `h2`'den `h4`'e atlama.
- Başlığı yazıyı büyütmek için kullanma; görünümü CSS belirler, anlamı HTML.
- Giriş kapısı (gate) / karşılama mesajı olan sayfalarda: mesaj kendi başına bir başlık
  değildir, ama sayfanın yine de bir ana başlığı (`h1`) olmalı. Bunu gerekçesiyle kur:
  "giriş mesajı başlık değil, ama sayfanın ana başlığı yine de var".
- `h1` görsel olarak gizlenecekse `display: none` değil, ekran okuyucuya açık kalan
  "yalnızca ekran okuyucu" sınıfı (visually-hidden) kullan.

## 3. Anlamsal öğeler

| Amaç | Kullan | Kullanma |
|---|---|---|
| Sayfa bölgeleri | `header`, `nav`, `main`, `section`, `article`, `aside`, `footer` | Her yerde `div` |
| Tıklayınca işlem yapan | `<button>` | Tıklanan `div` / `span` |
| Başka sayfaya/adrese giden | `<a href>` | `<button onclick="location...">` |
| Liste | `ul` / `ol` + `li` | Satır sonlu metin (`<br>`) |
| Vurgu | `em`, `strong` | Sadece görünüş için `<b>`, `<i>` |
| Tarih | `<time datetime="2026-10-04">` | Düz metin |

- `main` sayfada bir tane.
- `section` kullanıyorsan içinde bir başlık olsun.
- Tıklanabilir `div` gerekliyse `role`, `tabindex` ve klavye olayı eklemek gerekir; en
  doğrusu zaten `button` kullanmak.

## 4. Görseller ve medya

- Her `<img>` için `alt` yaz. Anlamlı görsele açıklayıcı alt, süs görseline boş alt
  (`alt=""`).
- `width` ve `height` ver (ya da CSS ile en-boy oranı); sayfa kayması (layout shift) azalır.
- Ekranın altındaki görsellere `loading="lazy"`; ilk ekrandaki ana görsele verme.
- Video/ses için `controls` ve mümkünse altyazı/transkript.
- Görselin içine metin gömme; metin gerçek metin olsun (arama, çeviri, okuyucu için).

## 5. Formlar

- Her girdi için `<label for="id">` ile eşleşen `id`.
- Doğru `type`: `email`, `tel`, `number`, `date`, `url`. `autocomplete` özniteliği ekle.
- Zorunlu alan için `required`; hata mesajı ekran okuyucuya ulaşsın (`aria-describedby`).
- Gönder düğmesi `<button type="submit">`, diğer düğmeler `type="button"`
  (aksi halde formu yanlışlıkla gönderir).
- Yer tutucu (`placeholder`) etiketin yerine geçmez.

## 6. Tablolar

- Tablo sadece tablo verisi için; sayfa düzeni için kullanma.
- `<caption>`, `<thead>`, `<tbody>`, başlık hücreleri için `<th scope="col">` /
  `scope="row"`.
- Mobilde geniş tablo taşıyorsa kapsayıcıya yatay kaydırma (`overflow-x: auto`) ver.

## 7. Erişilebilirlik hızlı kontrol

- Klavyeyle (Tab) tüm etkileşimli öğelere erişilebiliyor mu, odak görünür mü?
- Renk kontrastı yeterli mi (metin için en az 4.5:1)?
- Bilgi sadece renkle mi veriliyor? (Renk körlüğü için ikinci bir işaret ekle.)
- Bağlantı metni anlamlı mı? "Buraya tıklayın" yerine "Fiyat listesini indir".
- Atlama bağlantısı (skip link) uzun menülü sayfalarda: `<a href="#icerik">İçeriğe geç</a>`.
- `aria-*` yalnızca anlamsal HTML yetmediğinde. Yanlış ARIA, hiç ARIA olmamasından kötüdür.

## 8. Sık hatalar

- Aynı `id` iki kez kullanmak.
- Kapatılmamış etiket (`<div>` sayısı eşleşmiyor).
- `<a>` içine `<a>` ya da `<button>` içine `<a>` koymak.
- `<p>` içine blok öğe koymak.
- Satır içi `style` ile her şeyi yazmak; bakım zorlaşır, CSS dosyasına taşı.
- Başlıkları atlayarak sıralamak ya da birden çok `h1` koymak.
- Dosyayı BOM'lu ya da farklı kodlamada kaydedip `charset` ile uyuşmamak.

## 9. Bitirmeden önce

- [ ] `lang="tr"`, `charset`, `viewport` ve `title` var.
- [ ] Sayfada tek `h1`, başlık seviyeleri sıralı.
- [ ] Görsellerde `alt`, formlarda `label` var.
- [ ] Düğme / bağlantı doğru öğeyle yapılmış.
- [ ] Kapanmamış etiket ve tekrar eden `id` yok.
- [ ] Tarayıcıda açıp Tab ile gezdim.
- [ ] Mobil genişlikte baktım (ya da neyi görmediğimi belirttim).
