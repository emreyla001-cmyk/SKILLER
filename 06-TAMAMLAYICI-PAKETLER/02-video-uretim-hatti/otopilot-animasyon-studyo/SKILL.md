---
name: otopilot-animasyon-studyo
description: "Otopilot işleri için kod ile tam sahne animasyonu — draw(t) deterministik HTML sahnesi, headless Edge ile kare kare render + FFmpeg, kontakt tablosuyla görsel doğrulama, yerel Whisper kelime zamanlı transkript. Sessiz MP4 çıktısı uretim/<is>/Visuals/<sahne>/ klasörüne konur; node video-yap.js <is> ve kalite-denetle.js hattına girer. HyperFrames'in tamamlayıcısı: kısa kart değil tam sahne/açıklayıcı animasyon gerektiğinde, EMRE'nin krem kâğıt + kalın serif + sarı vurgu stilinde, 0 TL ve tamamen yerel. \"otopilot animasyon\", \"kodla sahne\", \"draw(t)\", \"60 sn pilot\", \"stil videosu\" isteklerinde kullan."
---

# Otopilot Animasyon Stüdyosu — kod ile tam sahne

Video = zamanın saf fonksiyonu: `draw(t)`. Her kare aynı `t` ile aynı
görüntüyü verir; kareler arası durum yoktur. Render ekran kaydı değil,
tarayıcıyla kare kare yapılır — her kare doğrulanabilir.

## HyperFrames ile ilişkisi

- `otopilot-hyperframes-motion`: kısa başlık/alıntı/istatistik kartı (1-2 sahne).
- Bu beceri: tam sahne, açıklayıcı animasyon, 60 sn pilot gibi uzun işler;
  tek HTML dosyası + `draw(t)` sözleşmesi.
- İkisi de isteğe bağlı sahne üreticisidir. Otopilot'un FFmpeg/ses/altyazı/
  kalite/yayın kapıları (`video-yap.js`, `kalite-denetle.js`) her zaman yetkilidir.

## Ne zaman kullan

- Senaryodaki (`uretim/<is>/Voice/SESLENDIRME-TAM-METIN.txt`) bir sahne stok
  görselle anlatılamıyorsa: mekanizma, süreç, karşılaştırma, sayı görselleştirme.
- `Visuals/manifest.json` içindeki sahne için özgün hareketli grafik gerekiyorsa.
- EMRE'nin stili isteniyorsa: krem kâğıt zemin, kalın serif başlık, sarı vurgu,
  el çizimi çizgiler, koddan çizilen kendi maskot (`references/STIL.md`).

## Otopilot entegrasyonu (sıra bozulmaz)

1. İşi seç: `uretim/<is>/` var olmalı; senaryo ve `Visuals/manifest.json` okunur.
   Sahne ve görsel treatment senaryodan seçilir; kullanıcıdan prompt istenmez.
2. Yönetmen brifi + sahne listesi + süreler → kod yazılmadan ÖNCE onay
   (`references/BRIF.md` şablonu, `references/KURALLAR.md` sözleşmesi).
3. Sahne HTML'i işin çalışma klasöründe: `uretim/<is>/animasyon/<sahne>/sahne.html`
   (tek dosya, draw(t) sözleşmesi; çalışan örnek: `assets/prova.html`).
4. Kontakt tablosu: final render'dan önce her sahneden kare alınır, gözle
   incelenir; taşan yazı, çakışma, okunmayan metin düzeltilir.
5. Cilalama: P0 (şart) / P1 / P2, tüm puanlar 8/10 üstü olana dek en fazla 3 tur.
6. Render: `scripts/render.py` → **sessiz** MP4. Çıktıyı manifestteki sahne
   klasörüne koy: `uretim/<is>/Visuals/<sahne-klasörü>/studyo-sahne-NNN-<damga>.mp4`.
   Açıklayıcı benzersiz ad kullan; kullanıcı medyasının üzerine yazma.
   `lib/render-sahne.js` klasördeki her `.mp4/.mov/.m4v/.webm` dosyasını o
   sahnenin video klibi sayar (manifest kaydı yoksa uyarı verir ama ekler).
7. Normal hat: `node video-yap.js <is>` → `node kalite-denetle.js <is>`.
   8 kapının tümü `GECTI` değilse yalnız taslak bildir. `ticari-haklar.json`
   insan incelemesini AI adına doldurma; hak kanıtı yoksa yayın kapısını geçirme.

## Yerel ve 0 TL kuralları

- Ağ servisi, kayıt, anahtar, bulut render YOK. Her şey bu makinede çalışır.
- Python PATH'te `python` adıyla YOK; tam yol kullan:
  `C:/Users/EMRE/AppData/Local/Python/pythoncore-3.14-64/python.exe`
- Gerekenler kurulu: Playwright (msedge kanalı), ffmpeg, faster-whisper
  (modeller HF önbelleğinde; transkript.py çevrimdışı), PIL.
- Sahne HTML'i tek dosya; uzak CDN/font yok, yerel sistem fontları
  (Playfair Display → Georgia yedeği). Harici kütüphane ancak gerçekten
  gerekliyse ve lisansı doğrulanmışsa.
- Rastgelelik yalnız tohumlu üreteçle (mulberry32); `Math.random` yasak.
- Render koşarken prompt değiştirme; bitir → kontakt tablosunda incele →
  tek komutta düzelt.
- Gerçek veri gereken sahnede uydurma yok; verilmeyen bilgi ekrana yazılmaz,
  eksik kısım ayrıca listelenir. Anlatı alıntıları senaryodan AYNEN kopyalanır.
- Kare dizini iş klasöründe kalır (`uretim/` gitignored); yüzlerce PNG disk
  doldurabilir, iş bitince MP4 saklanıp kareler silinebilir.

## Render sözleşmesi (kritik maddeler)

- `window.__duration` ve `window.__setTime(t)` sayfada bulunur; URL'de
  `?t=3.2` verilirse o anı çizer ve durur (tek kare kontrolü).
- Sabit çözünürlük ve fps (varsayılan 1920x1080 @ 30; Shorts için 1080x1920).
- Sahne zamanları adlı olaylarla yazılır (`olaylar = {giris: 0, kapak: 2.9, ...}`);
  bir olayı kaydırmak sonrasını otomatik kaydırır. Whisper kelime zamanları
  hazır olay setidir.
- Görünüm yasakları: şablon gradyan, anlamsız parçacık, her yerde elastik
  easing, 2 yazı tipi + 1 vurgudan fazlası YOK. Geçişler sahnede zaten görünen
  bir nesneden doğar. Büyük andan önce 300–600 ms durgunluk.
- Türkçe karakterler (İ Ş Ğ Ü Ö Ç) test karesinde mutlaka gösterilir.

## Maskot kuralı (karakter tutarlılığı)

Maskot koddan çizilir (`drawMaskot(x, y, ifade, t)`) — görsel üretim
modellerindeki karakter drifti kod çiziminde matematiksel olarak imkânsızdır.
ComfyUI/SDXL çıktısı yalnız tasarım referansıdır. Başkasının maskotu
(örn. Avenox'un limonu) KOPYALANMAZ. Ayrıntı: `references/TEKNIKLER.md`.

## Motor komutları

```bash
PY="C:/Users/EMRE/AppData/Local/Python/pythoncore-3.14-64/python.exe"
SK=".opencode/skills/otopilot-animasyon-studyo/scripts"
IS="uretim/<is>"; SAHNE="animasyon/<sahne>"

# kelime zamanlı transkript (ses varsa; tamamen yerel, ağ çağrısı yok)
$PY $SK/transkript.py --girdi "$IS/Voice/ses.m4a" --dil tr --model small --cikti "$IS/$SAHNE/tr.json"

# kare kare render (headless Edge + FFmpeg; --altyazi tr.json'u window.__altyazilar'a enjekte eder)
$PY $SK/render.py --html "$IS/$SAHNE/sahne.html" --sure 60 --fps 30 \
  --boy 1920x1080 --kare-dizini "$IS/$SAHNE/kare" \
  --cikti "$IS/Visuals/<sahne-klasörü>/studyo-sahne-001-$(date +%s).mp4" --altyazi "$IS/$SAHNE/tr.json"

# kontakt tablosu (gözle incelemeden final render YOK)
$PY $SK/kontak.py --kare-dizini "$IS/$SAHNE/kare" --fps 30 --sure 60 \
  --cikti "$IS/$SAHNE/KONTRAK.png" --adet 12
```

## Dosya haritası

| Dosya | İçerik |
|---|---|
| `references/KURALLAR.md` | Üretim sözleşmesi: hat, render, yasaklar, ses, kontrol, maskot (iş başında oku) |
| `references/STIL.md` | EMRE markası: palet, tipografi, hareket dili, ekran kaydı |
| `references/BRIF.md` | 7 parçalı yönetmen brifi + kare dili |
| `references/TEKNIKLER.md` | İnternetten öğrenilen teknikler (3 video, 2026-11-10) |
| `assets/prova.html` | draw(t) sözleşmesinin çalışan örneği (12 sn stil kanıtı) |
| `scripts/` | render / kontakt / transkript motorları |

Kaynak: global `animasyon-studyo` becerisinin bayt-bayt kopyası + Otopilot
uyarlaması (2026-11-10). Motor değişikliği gerekirse önce stüdyo/global
beceride yap, sonra buraya kopyala ve diff ile doğrula.