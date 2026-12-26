# 11 — Teslim rubrigi (puanli, kanit temelli)

Rubrik **kendini kandirmeyi** engeller: her puan bir **kanit** ister, "iyi hissettim" puan
sayilmaz. Toplam 100; **>=80 ve kapilarin tamami yesilse** teslim.

| # | Olcut | Puan | Kabul kaniti (ornek) |
|---|---|---|---|
| 1 | Kapsam net (ne cikacak, nasil dogrulanacak) | 10 | kapsam cumlesi + olcut dosyasi |
| 2 | Kabul olcutu olculebilir | 15 | `kabul-olcutu-denetir.js` yesil (her madde >= %60) |
| 3 | Kod calisti | 15 | komut ciktisi (exit kodu + ozet) |
| 4 | Otomatik dogrulama (test/olcum) | 15 | test cikti dosyasi / kalite.json |
| 5 | Bagimsiz ikinci goz | 15 | bulgu listesi + kapatma kanitlari |
| 6 | Yapisal saglik | 10 | `kalite-taramasi.js` esik uyarisi yok; yeni dosya <400 satir |
| 7 | Kanit dosyalari yerinde | 10 | olcum/rapor/ekran goruntusu depoda |
| 8 | Geri alinabilirlik + temizlik | 5 | commit var, calisma agaci temiz, kapsam disi yazili |

## Puanlama kurallari
- Bir olcut icin **kanit yoksa 0** (kismi puan yok).
- "Olcummedim" diyebilirsin ama o zaman o olcut **0** ve "Yapilmadi"ya yazilir.
- Ayni kanit iki olcutu **sayilmaz** (orn. test ciktisi hem 3 hem 4'e yazilmaz).
- Kendi kodunu **kendin** onaylama; 5. olcut icin **baska** bir goz gerekir.

## Degerlendirme araci
```
node scripts/teslim-kapisi.js <repoKok> --olcut <kabul-olcutu.md> --not <teslim-notu.md> --kapsam <not.md>
```
→ 9 mekanik kapinin gecti/kaldi durumu + kanit metni.
Puanlama **insanin/ajanin** isidir; arac yalniz **kapilari** kontrol eder.

## Opus 5.5 ortusunda nasil durur?
| Kriter | Opus ciktisi (olculdu) | Hedef |
|---|---|---|
| Bagimsiz ikinci goz | var (12/12 kapandi) | var |
| Otomatik dogrulama | var, **repo disinda** (320 sn soak) | var, **repo icinde** |
| Kanit dosyalari | var (README, .wan.json, build) | var |
| Yapisal saglik | moduller 11-18, medyan 264 satir | yeni dosya <400 satir |
| Geri alinabilirlik | 0 (tek oturum, git yok) | commit + temiz agac |
