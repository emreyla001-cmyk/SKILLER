---
name: animasyon-uretim
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\animasyon-uretim\\SKILL.md"
---

# Animasyon Üretimi (kod ile)

Model yerine **kod** ile animasyon: deterministik, tekrar üretilebilir, metin kusursuz. Ağır iş değil, ölçüm işi.

## Hazır promptlar

**15 MG stili, tam prompt + kaynak:** `C:\Users\EMRE\AI\varlik\prompt-kutuphanesi\mg-styles\` — düz vektör, çizgi sanat, izometrik, 3D render, cel-boil, kolaj, likit, morph, bauhaus, synthwave, aurora-cam, vlog altyazı, sticker explainer, piksel, cyberpunk HUD. Her dosya ~7,8 KB, kopyala-uyarla.

**703 kod-üreten animasyon promptu:** `C:\Users\EMRE\AI\varlik\prompt-kutuphanesi\` — 369 motion graphics, 117 3D, 116 explainer, 101 oyun.

Sıfırdan yazma; en yakın olanı al, konuya uyarla.

## 3D stil atlası (100 animasyon + 100 sanat stili)

`C:\Users\EMRE\AI\varlik\3d-style-atlas\` — 12 MB, tamamı kod (three.js), model/doku/görsel dosyası yok.

| Ne | Nerede |
|---|---|
| 100 animasyon stili, 13 aile | `atlas/art/*.js` (her stil tek dosya) |
| 100 sanat stili | `atlas/art.html` |
| Her stilin **matematiği** | `art-styles-math.html` |
| Çalıştırıcı + sahne kiti | `atlas/player.html`, `atlas/kit/{stage,prompt,sound}.js` |
| 100 kapak görseli | `atlas/posters/` |

`file://` ile açılmaz — `fetch` kullanıyor, yerel sunucu gerekir:

```bash
cd "C:/Users/EMRE/AI/varlik/3d-style-atlas/atlas" && python -m http.server 8099
```

Örnek stiller: `art-deco-poster`, `cel-animation`, `chalk-stop-motion`, `blueprint`, `banknote-engraving`, `cave-wall-by-torchlight`, `anaglyph-3d`, `autostereogram`.

Kullanım: yeni bir animasyon istenince önce burada eşleşen stil var mı bak; varsa `art/<stil>.js`'i al ve uyarla, sıfırdan yazma.

## Referansı kare kare klonlama (reanimate)

Elde hazır referans varsa (video, gif, canlı site, Lottie) `reanimate` skill'i: yakalar → `trac
