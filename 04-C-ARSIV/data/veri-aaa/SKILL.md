---
name: veri-aaa
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\veri-aaa\\SKILL.md"
---

# Veri Analizi (AAA)

En büyük risk sayı uydurmak değil, **doğru sayıyı yanlış bağlamda** sunmak. Bu yüzden her sayı yanında kaynağını taşır.

## 1. Analiz öncesi

- Veri nerede? Tam yol.
- Kaç kayıt, hangi aralık, hangi birim? **Ölç**, tahmin etme.
- Eksik değer var mı? Kaç tane, hangi kolonda?
- Zaman dilimi / para birimi / birim tutarlı mı?

İlk çıktı her zaman şu üç satır olur:
```
Kaynak : <dosya/db> — <satır sayısı> kayıt, <kolon sayısı> kolon
Aralık : <tarih/aralık>
Eksik  : <kolon: adet> ...
```
Bunu yazmadan analize başlama.

## 2. Sayı disiplini

- **Komut çıktısında görmediğin sayıyı yazma.** Format örneği (`1.234,56`) gerçek veri değildir.
- Her kritik sayı için hesaplama komutunu yanında tut.
- Yuvarlama: raporda 2 hane, hesaplamada tam duyarlık. Yuvarlanmış sayıyla tekrar hesap yapma.
- Oran yazarken pay ve paydayı ver: "%37 (14/38)" — tek başına yüzde kanıtsızdır.
- Fark/artış yazarken mutlak değişimi de ver: "+12,4 GB (326,9 → 339,3)".

## 3. Türkçe biçim

| Doğru | Yanlış |
|---|---|
| 1.234,56 | 1,234.56 |
| %37,5 | 37.5% |
| 12.04.2026 | 04/12/2026 |
| 1,2 GB | 1.2GB |

Para birimi belirt: `₺1.234,56` veya `$1,234.56` — karışık kullanma.

## 4. Grafik

matplotlib kurulu (`pythoncore-3.14-64`). Grafik süs değil, kanıt aracıdır.

Kurallar:
- Grafik türü veriye uysun: karşılaştırma → çubuk, zaman → çizgi, dağılım → histogram. Pasta grafik sadece 3-4 parça.
- Eksen etiketi + birim zorunlu. Etiketsiz eksen = grafik değil.
- Sıfır noktası çubukta gösterilir; çizgide gösterilmeyebilir ama belirt.
- Renk: tek seri tek renk, vurgulanan seri farklı renk. 5'ten fazla renk yok.
- Başlık **bulguyu** söyler: "Disk kullanımı 3 ayda %23 arttı" — "Disk grafiği" değil.
- PNG, 150 dpi, `bbox_inches='tight'`.

```p
