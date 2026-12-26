# SKİLLER-NHAİ — Tek Birleşik Beceri Paketi

> arena.site ölçüm standardına göre düzenlenmiş, kalite birleştirmesi ve tamamlayıcı iş akışlarıyla tamamlanmış son hâl.
> Kaynak ölçümler: `https://01a2b454-3e5e-71b6-a3d6-4621fc9d0c9b.arena.site/`
> Referans depo: `github.com/emreyla001-cmyk/SKILLER` (ilk 10 ZIP seti)

**1.587 kayıt · ortalama 72,2/100 · 25 S / 374 A / 856 B / 332 C**
Birleştirme sonrası **1.538 aktif beceri** + **49 arşivlenen donör** + **12 tamamlayıcı iş akışı paketi** (103 benzersiz beceri, 120 kopya).

```text
SKİLLER-NHAİ/
├── README.md · MANIFEST.json · index.json · KAYITLAR.txt · listeler.md
├── 01-OZET.md · 02-YETENEK-MATRISI.md · 05-SINIRLAR.md · 06-KALITE-KONTROLU.md
├── DENETIM-RAPORU.md            ← arena.site 5 bulgusu (F1–F5) + kontrollü son ölçüm
├── MERGE-LOG.md · MERGE-MANIFEST.json   ← 49 gerçek içerik birleştirmesi
├── PAKET-REHBERI.md             ← 12 tamamlayıcı iş akışının rehberi
├── ayiristir.ps1 · ayiristir.sh ← kaynak silmeden kopyalayan betikler
├── 00-YENI-PAKETLER/            ← 4 yeni paket, değer sırasıyla (85 / 81 / 76 / 64)
├── 01-S-UZMAN/<alan>/           ← S kademesi (92–100)
├── 02-A-ILERI/<alan>/           ← A kademesi (80–91)
├── 03-B-YETKIN/<alan>/          ← B kademesi (65–79)
├── 04-C-ARSIV/<alan>/           ← C kademesi (0–64)
├── 05-BIRLESTIRILEN/<donör>/    ← 49 donör, BIRLESTIRILDI.md göstericisiyle (silinmedi)
└── 06-TAMAMLAYICI-PAKETLER/     ← 12 rol bazlı iş akışı (kopya; S/A/B/C bozulmadı)
```

## Okuma sırası
1. `DENETIM-RAPORU.md` — ölçüm bulguları ve birleştirme öncesi/sonrası kontrollü karşılaştırma
2. `01-OZET.md` — kademe ve alan dağılımı
3. `MERGE-LOG.md` — hangi B+C donörünün hangi S/A gövdesine ne kattığı
4. `PAKET-REHBERI.md` — birbirini tamamlayan 12 iş akışı ve roller
5. `02-YETENEK-MATRISI.md` — en yüksek 25 beceri
6. `listeler.md` / `KAYITLAR.txt` / `index.json` — tüm 1.587 kayıt

## Notlar
- Kademe ve alan klasörleri **asıl kütüphanedir**; `05-` arşiv, `06-` ise kullanım kolaylığı için eklenmiş kopya katmanıdır.
- Canlı ajan becerileri (`C:\Users\EMRE\.agents\skills`, 1.770 SKILL.md), `SKİLLER-SABC` ve diğer klasörler **değiştirilmedi**.
- Paketler kopyadır; aynı beceri birden fazla iş akışında görev alabilir.
