# KURALLAR.md — Kod ile Animasyon Stüdyosu

Bu dosya stüdyodaki her animasyon işinin uyması gereken üretim sözleşmesidir.
Sahne kodu yazan her ajan/model önce bu dosyayı okur. Beğenmediğin kuralı
değiştir — bu dosya EMRE'nin zevkinin yazılı hali.

## ÜRETİM HATTI (sıra bozulmaz)

1. **Ses/metin** → Whisper ile kelime zamanlı transkript (varsa ses kaydı).
2. **Yönetmen brifi** (BRIF.md) → hedef cümlesi, sahne listesi, süreler.
3. **Onay** → kod yazılmadan ÖNCE sahne listesi ve süreler onaylanır.
4. **Sahneler** → tek HTML dosyası, her kare `draw(t)` fonksiyonu.
5. **Kontak sayfası** → final render'dan önce her sahneden kare alınır,
   gözle incelenir; taşan yazı, çakışma, okunmayan metin düzeltilir.
6. **Cilalama** → P0 (şart) / P1 (büyük iyileştirme) / P2 (cila);
   tüm puanlar 8/10 üstü olana kadar en fazla 3 tur.
7. **Render** → headless Edge ile kare kare PNG → FFmpeg ile MP4 → ses eklenir.

## 1) RENDER SÖZLEŞMESİ

- Ekrandaki her şey zamanın saf fonksiyonudur: `draw(t)`. Kareler arası
  biriken durum yok; aynı `t` her zaman aynı kareyi verir.
- Rastgelelik yalnız tohumlu üreteçle (mulberry32 vb.). `Math.random` yasak —
  beğendiğin kareyi tekrar görebilmelisin.
- Sayfada `window.__duration` ve `window.__setTime(t)` bulunur; dışarıdan
  kare kare sürülebilir. URL'de `?t=3.2` verilirse o anı çizer ve durur
  (tek kare kontrolü).
- Sabit çözünürlük ve fps (varsayılan 1920x1080 @ 30; gerekirse 60).
- Sahne zamanları **adlı olaylarla** yazılır (`olaylar = {giris: 0,
  kapak: 2.9, icerik: 6.0, ...}`); draw(t) bu sözlüğü okur. Ham saniye
  yalnız olay tanımında bulunur — bir olayı kaydırmak sonrasını otomatik
  kaydırır (Motion Canvas `waitUntil` fikri, internetten öğrenildi).
  Whisper kelime zamanları hazır olay setidir.
- Tek dosya HTML. Harici kütüphane şartsa CDN'den, ama önce "gerçekten
  gerekli mi" diye sor — saf Canvas çoğu işi yapar.
- MP4: tarayıcıyla kare kare PNG alınır, FFmpeg birleştirir
  (`motor/render.py`). Ekran kaydı yalnız hafif sahnelerde son çare.

## 2) GÖRÜNÜM YASAKLARI

- Ortalanmış başlık + mor/mavi gradyan "şablon" görünümü yok.
- Anlam taşımayan parçacık, lens flare, neon parlama, RGB kayması, sürekli
  kamera sallantısı yok. Her efekt ekranda görünen bir olayın sonucudur.
- Her şeyin zıpladığı elastik easing yok. Easing işe göre seçilir:
  arayüzde sıkı yay, kamerada yumuşak gir-çık, büyük anda kontrollü
  yavaşlama.
- En fazla 2 yazı tipi + 1 vurgu rengi (STIL.md'deki palet).
- Her sahnenin tek bir işi var. Metin okunacak kadar ekranda kalır
  (en az 1,2 sn).
- Geçişler bir önceki sahnede zaten görünen bir nesneden doğar
  (çizgi ufka, buton karta, top güneşe dönüşür). Sahneler birbirini
  doğurur, birbirini kesmez.
- Büyük anlardan önce 300–600 ms durgunluk bırak.
- Türkçe karakterler (İ Ş Ğ Ü Ö Ç) test karesinde mutlaka gösterilir.

## 3) SES

- Ses dosyası verilmezse Web Audio ile sentezlenir; her ses ekranda
  görünen bir olaya bağlıdır (tık, çizgi cızırtısı, geçiş hışırtısı).
- Müzik verilirse önce haritası çıkarılır (BPM, vuruş, enerji, bölümler);
  görüntü bu haritayı okur, canlı analiz etmez. Küçük hareket vuruşta,
  geçiş güçlü vuruşta, en büyük an nakaratta.
- Seslendirme varsa Whisper ile kelime düzeyinde zaman damgalanır;
  sahne süreleri ve altyazı bu zamanlara uyar.

## 4) KONTROL DÖNGÜSÜ

- Kod yazmadan önce sahne listesi ve süreleri gösterilir, onaylanır.
- Final render'dan önce her sahneden kare alınıp kontakt tablosu yapılır.
- "Kod çalışıyor" ile "görüntü doğru" aynı şey değildir. Görüntüyü gözle.
- Gerçek veri/arayüz gereken sahnede uydurma yok: verilmeyen bilgi
  ekrana yazılmaz, eksik kısım ayrıca listelenir.
- Render koşarken prompt'u değiştirme (internetten öğrenildi: üretimi
  kesmek çıktıyı bozar). Bitir → kontakt tablosunda incele → tek komutta
  düzelt.

## 5) KARAKTER TUTARLILIĞI (maskot)

- Görsel üretim modellerinde **karakter drifti** vardır: modelin hafızası
  yoktur, her üretimde yüzü sıfırdan kurar; referans görsel 15-20 üretimden
  sonra kayar.
- Bizim çözümümüz radikal: maskot son karede **koddan çizilir**
  (`drawMaskot(x, y, ifade, t)`). Drift matematiksel olarak imkânsızdır;
  referans sayfası, LoRA, Soul ID gerekmez.
- ComfyUI/SDXL çıktısı yalnız **tasarım referansıdır** (maskot nasıl
  görünecek); kareleri üreten koddur.
- Görsel-üretim tarafında bir karakter serisi gerekirse (kapak,
  thumbnail): tek ana kare → video üretimine ver, kafasını çevirt →
  klipten 8-10 kare çıkar (aynı kişi garantili, açılar bedava) →
  yan yana koyup benzemeyenleri at ("atmak bedava; zayıf kare eğitimi
  bozar").

## 6) YAYIN TARAFI NOTLARI (stüdyo tekniği değil, karar EMRE'nin)

- Düzenli periyot şart (ör. 2 günde bir); düzensizlik algoritmada negatif
  sinyaldir.
- Thumbnail/kapak her videoda aynı tarzda (aynı kart düzeni, aynı vurgu
  rengi) olmalı.
- Kanal kimlik paketi: isim/handle/slogan/renk/profil/banner hep aynı
  kimlikten.

## 7) EMRE'NİN MARKASI (STIL.md'den özet)

Krem kâğıt zemin, kalın serif başlıklar, sarı vurgu, el çizimi çizgiler,
kendi maskotumuz (ComfyUI ile üretilir — başkasının maskotu KOPYALANMAZ).
Ayrıntı: STIL.md. Ekran kaydı kareleri (OYS paneli vb.) anlatıyla senkron
araya girer; gerçekçi sahneler gerektiğinde yerel ComfyUI + SDXL-Turbo.
