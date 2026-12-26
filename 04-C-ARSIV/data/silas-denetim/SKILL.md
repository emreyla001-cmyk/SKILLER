---
name: silas-denetim
description: SILAS guvenlik urununu salt okunur denetler; testleri calistirir, saglik ve denetim zincirini kontrol eder, bulgulari dosya:satir ile raporlar.
---

# SILAS denetimi

Amac: SILAS'ta yazmadan once durumu kanitlamak. Bu beceri dosya degistirmez.

## Adimlar
1. `cd C:\Users\EMRE\AI\projeler\silas`
2. `bun run test` calistir; tum testlerin gectigini ve sayisini kaydet.
3. `Invoke-RestMethod http://127.0.0.1:3110/api/saglik` ile servisin ayakta oldugunu dogrula.
4. Yerel yonetici anahtarini `veri/dev-anahtarlar.json` dosyasindan al; anahtari yazma veya loglama.
5. `/api/ozet` ve `/api/denetim/dogrula` cagir; olay, alarm, vaka, varlik ve zincir sayilarini kaydet.
6. Kod incelemesi gerekiyorsa `apps/api/api.js`, `detect.js`, `db.js`, `cases.js`, `server.js` oku.
   - Kiracı filtresi her sorguda var mi?
   - Alim tek transaction mi?
   - Pencere sayaci yalniz yeni olaylari mi sayiyor?
   - Kural regex'i hataliysa ne oluyor?
7. Rapor: test sonucu, canli sayaclar, zincir durumu, bulgular (dosya:satir, kanit, oneri).

## Sinirlar
- Yazma, silme, restart yok; sadece okuma ve test.
- Sirlari maskele; token, parola, anahtar yazma.
- Emin olmadigin bulguyu `dogrulanmadi` olarak isaretle.