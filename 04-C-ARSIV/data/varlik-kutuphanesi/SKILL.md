---
name: varlik-kutuphanesi
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\varlik-kutuphanesi\\SKILL.md"
---

# Varlık Kütüphanesi

## Altın kural

> Aynı işi iki kez yazma. Bir ikon, bir buton, bir grafik, bir geçiş — bunların hepsi hazır ve ücretsiz. Sıfırdan yazmak zaman kaybı.

**Deneme/öğrenme işinde** sıfırdan yazmak serbest. **Gerçek işte** önce ara, sonra yaz. 30 dakikalık işi 5 dakikada bitirmek kaliteyi düşürmez, süreyi düşürür.

## Araç

```bash
PY="C:/Users/EMRE/AppData/Local/Python/pythoncore-3.14-64/python.exe"
$PY C:/Users/EMRE/AI/sdcpp/varlik.py <komut>
```

| Komut | Ne yapar |
|---|---|
| `ikon lucide:home --size 24 -o out.svg` | tek ikon indir (SVG) |
| `ikon-ara "arrow right" --limit 10` | ikon ara (555 bin ikon içinde) |
| `foto "konu" -n 4 --cc0 -o klasor` | foto indir + `kaynaklar.json` (atıf bilgisi) |
| `font "Instrument Serif" --weights 400 -o klasor` | font + yerel `font.css` + woff2 |
| `cdn` | CDN bağlantılarını canlı doğrula |
| `kaynaklar` | tüm kaynak listesi |

## Kaynak tablosu (anahtarsız — doğrulanmış 2026-11-20)

| İhtiyaç | Kaynak | Ne var | Nasıl |
|---|---|---|---|
| İkon | **Iconify** | 280 koleksiyon · **555.573 ikon** | `varlik.py ikon lucide:home` |
| Marka logosu | Simple Icons | 3.000+ marka | `cdn.simpleicons.org/github` |
| Gerçek fotoğraf | **Openverse** | Wikimedia + Flickr, CC | `varlik.py foto "..." --cc0` |
| Fotoğraf (alternatif) | Wikimedia Commons | sınırsız, anahtarsız | `commons.wikimedia.org/w/api.php` |
| Font | **Google Fonts** | 1.500+ aile | `varlik.py font "Inter"` |
| Font (display) | Fontshare | ticari kullanım serbest | `varlik.py font Satoshi --kaynak fontshare` |
| CSS desen | Hero Patterns | SVG arka plan | kopyala-yapıştır |
| CSS animasyon | Animista | hazır `@keyframes` | kopyala-yapıştır |
| UI bileşeni | shadcn/ui · Aceternity · Magic UI · Hype
