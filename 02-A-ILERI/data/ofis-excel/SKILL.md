---
name: ofis-excel
description: Excel (.xlsx) dosyası oluşturmak, formüllü tablo hazırlamak, mevcut bir .xlsx'i düzenlemek (hücre, biçim, grafik, veri temizleme) veya okumak gerektiğinde kullan. Bütçe, takip listesi, fiyat tablosu, grafik ve dağınık veri düzeltme isteklerinde devreye girer.
---

# ofis-excel

Model Excel dosyasını elle kurmaz. Model sadece **JSON yazar**, script dosyayı üretir veya düzenler.

## Kurulum (bir kere)
    pip install openpyxl

## A) Yeni Excel dosyası oluşturma

    python scripts/excel_olustur.py girdi.json cikti.xlsx

    {
      "sayfalar": [
        {
          "ad": "Sayfa adı (en fazla 31 karakter)",
          "basliklar": ["Sütun1", "Sütun2"],
          "satirlar": [ ["değer", 5], ["değer2", 7] ]
        }
      ]
    }

(`ornek.json` dosyasına bak.)

### Formül kuralları
- Formül için hücre metnini `=` ile başlat: `"=SUM(B2:B10)"`, `"=B2*C2"`.
- **Rakamı elle hesaplayıp yazma**, mümkünse formül kullan.
- Başlıklar 1. satır, ilk veri satırı 2. satırdır.
- Fonksiyon adları İngilizce (`SUM`, `AVERAGE`, `IF`), ayraç virgül.
- Sayıları tırnaksız (`10`), metinleri tırnaklı (`"A"`) yaz.

## B) Mevcut .xlsx dosyasını düzenleme

Orijinal dosya değişmez, sonuç yeni dosyaya yazılır.

    python scripts/excel_duzenle.py islemler.json cikti.xlsx

JSON (`ornek_duzenle.json` dosyasına bak): `{"kaynak": "girdi.xlsx", "islemler": [ ... ]}`

| islem | alanlar | ne yapar |
|---|---|---|
| hucre_yaz | sayfa, hucre ("B2"), deger | tek hücreye değer/formül yazar |
| satir_ekle | sayfa, degerler (liste) | tablonun sonuna satır ekler |
| bicimlendir | sayfa, aralik ("A1:D1"), kalin, renk, dolgu, sayi_bicimi | renkler 6 haneli HEX ("FFF2CC"); sayı biçimi örn. "#,##0.00" |
| grafik_ekle | sayfa, tur (cubuk/cizgi/pasta), veri_araligi, etiket_araligi, baslik, konum | grafik ekler |
| temizle | sayfa, bosluklari_kirp, tekrarlari_sil, bos_satirlari_sil (true/false) | dağınık veriyi düzeltir |

`sayfa` verilmezse etkin sayfa kullanılır. Yanlış sayfa adında mevcut sayfaları listeleyen hata verir.

### Grafik kuralları
- `veri_araligi` **başlık hücresini de içermeli** (ilk hücre seri adı olur): örn. `B1:B5`.
- `etiket_araligi` başlıksız etiketler: örn. `A2:A5`. İki aralığın veri satır sayısı eşit olmalı.
- `konum` grafiğin sol üst köşesi (örn. `H2`), tablonun üstüne gelmesin.

### Sınırlar (bilmen gerekenler)
- openpyxl, kaynak dosyadaki **mevcut grafik ve görselleri korumayabilir**. Formüller ve hücre biçimleri korunur. Düzenlemeden önce önemli dosyanın kopyasını sakla.
- `temizle` ile satır silinince başka hücrelerdeki formül referansları otomatik kaymaz. Formüllü tabloda dikkat et.
- `tekrarlari_sil` 1. satırı başlık sayar, tüm sütunları karşılaştırır.
- Pivot tablo, koşullu biçimlendirme, makro desteği yok.

## C) Mevcut dosyayı okuma

    python -c "import openpyxl,sys; wb=openpyxl.load_workbook(sys.argv[1]); [print(r) for r in wb.active.iter_rows(values_only=True)]" dosya.xlsx

Formülün hesaplanmış sonucu için `load_workbook(dosya, data_only=True)` (dosya Excel'de en az bir kez açılıp kaydedilmiş olmalı).
CSV için: `python -c "import csv,sys; [print(r) for r in csv.reader(open(sys.argv[1],encoding='utf-8'))]" dosya.csv`

## Doğrulama
Dosyayı geri oku, başlıkları, formüllerin doğru hücrede olduğunu ve (grafik eklendiyse) `ws._charts` sayısını kontrol et.

## Sık hatalar
- Son elemandan sonra virgül koyma (JSON hatası).
- Her satırda sütun sayısını tutarlı tut.
- Sayfa adında `/ \ ? * [ ]` kullanma.
