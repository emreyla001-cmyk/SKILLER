# STIL.md — EMRE'nin Marka Dosyası

Avenox/Limon tarzının iskeleti, EMRE'nin kendi markasıyla. Kopya değil:
maskot, renk tonları ve içerik bize ait; "kâğıt + serif + kod çizimi"
iskeleti referanstır.

## Palet

| Ad | Hex | Kullanım |
| --- | --- | --- |
| Krem kâğıt | `#F5EFE4` | zemin |
| Beyaz kart | `#FDFBF5` | kartlar, panolar |
| Mürekkep | `#201B14` | başlık, ana metin |
| Sepya | `#8A6D4B` | ikincil çizgi, gölge, not |
| Sarı vurgu | `#F2B705` | TEK vurgu: alt çizgi, ok, maskot aksanı |

## Tipografi

- Başlık: kalın serif — Playfair Display (CDN) → yedek Georgia.
- Gövde/altyazı: Georgia veya tek sans-serif. En fazla 2 font.
- Başlıklar büyük ve az kelimeli; ekranda aynı anda en fazla bir cümle.

## Doku ve çizgi

- Zemin: prosedürel kâğıt dokusu (tohumlu gürültü + lif + köşe kararması).
- Çizgiler hafif titrek ("el çizimi"); mükemmel düz vektör çizgisi yok.
- Vinyet: kenarlar hafif kararır, ışık tek yönden.

## Hareket dili

- Sağa hareket = ilerleme · büyüme = önem · dönme = durum değişikliği.
- Kamera: yumuşak itme/yakınlaşma (sahne başına %3–8), ani zoom yok.
- Geçiş: önceki sahnedeki bir nesne yeni sahnenin parçasına dönüşür.

## Maskot

- EMRE'nin kendi maskotu: ComfyUI + SDXL-Turbo ile yerel üretilecek
  (comfyui-gorsel skill'i). Limon veya başka birinin karakteri DEĞİL.
- Koddaki sahnelerde maskot `drawMaskot(x, y, ifade, t)` fonksiyonuyla
  çağrılır; 3-4 sabit ifade, oranlar hiç değişmez → karakter tutarlı kalır.

## Ekran kaydı ve gerçekçi sahneler

- Kod/panel gösterimi: gerçek ekran kaydı kareleri anlatıyla senkron
  (kesme + hafif çerçeve, kâğıt zemine oturtulur).
- Gerçekçi görüntü gereken anlar: yerel ComfyUI + SDXL-Turbo (0 TL);
  bulut görüntü servisi yok.

## Yasaklar

- Başkasının maskotu, logosu, ekranı birebir alınmaz ("slop" riski).
- Neon, gradyan şablonu, anlamsız parçacık, her yerde elastik zıplama.
- Uydurma arayüz/veri: panel ekranı gerçekten OYS panelinden alınır.
