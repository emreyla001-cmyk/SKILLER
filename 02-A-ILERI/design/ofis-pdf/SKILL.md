---
name: ofis-pdf
description: "PDF ile ilgili her iş için kullan: metin okuma, OCR (taranmış PDF), birleştirme, sayfa ayırma/bölme/sıralama, döndürme, filigran, parola ekleme/kaldırma, gömülü görsel çıkarma, form doldurma ve JSON'dan yeni PDF üretme."
---

# ofis-pdf

İsteğe uyan scripti seç. Hepsi `scripts/` klasöründe, komut satırından çalışır.

## Kurulum (bir kere)
    pip install pypdf reportlab pillow cryptography
OCR için ayrıca Tesseract programı kurulu olmalı (Windows: UB Mannheim kurulumu, Türkçe dil paketi seçili).

## İş → script tablosu

| İş | Komut |
|---|---|
| Metin okuma | `python scripts/pdf_metin.py dosya.pdf` |
| Taranmış PDF'i okuma (OCR) | `python scripts/pdf_ocr.py dosya.pdf [--pdf aranabilir.pdf] [--dil tur+eng]` |
| Birleştirme | `python scripts/pdf_birlestir.py cikti.pdf a.pdf b.pdf c.pdf` |
| Sayfa ayırma / yeniden sıralama | `python scripts/pdf_bol.py girdi.pdf cikti.pdf 1-3,5` |
| Her sayfayı ayrı dosyaya bölme | `python scripts/pdf_bol.py girdi.pdf klasor --tek-tek` |
| Döndürme | `python scripts/pdf_dondur.py girdi.pdf cikti.pdf 90 [1-3,5]` |
| Filigran | `python scripts/pdf_filigran.py girdi.pdf cikti.pdf "TASLAK"` |
| Parola ekleme | `python scripts/pdf_sifre.py sifrele girdi.pdf cikti.pdf PAROLA` |
| Parola kaldırma | `python scripts/pdf_sifre.py coz girdi.pdf cikti.pdf PAROLA` |
| Gömülü görselleri çıkarma | `python scripts/pdf_gorsel_cikar.py girdi.pdf klasor` |
| Form alanlarını listeleme | `python scripts/pdf_form.py listele form.pdf` |
| Formu doldurma | `python scripts/pdf_form.py doldur form.pdf degerler.json cikti.pdf` |
| Yeni PDF üretme | `python scripts/pdf_olustur.py girdi.json cikti.pdf` |

Sayfa numaraları **1'den** başlar. `1-3,5` = 1, 2, 3 ve 5. sayfalar; verdiğin sıra korunur.

## Yeni PDF üretme (JSON)
Format **ofis-word ile aynıdır** (`ornek.json`). Blok türleri: `baslik` (metin, seviye), `paragraf` (metin), `liste` (ogeler, numarali), `tablo` (basliklar, satirlar), `sayfa_sonu`.

## Form doldurma adımları
1. Önce `listele` ile alan adlarını öğren.
2. `degerler.json` yaz: `{"ad_soyad": "Ahmet", "sehir": "Adana"}` (anahtarlar alan adları).
3. `doldur` çalıştır. Formda olmayan bir alan adı verirsen script hata verir.

## Sınırlar (bilmen gerekenler)
- **OCR:** sadece sayfası gömülü görsel olan (taranmış) PDF'lerde çalışır. Kalite taramanın kalitesine bağlı; sonucu gözle kontrol et.
- **Filigran:** sadece yazı filigranı (görsel filigran yok), tüm sayfalara uygulanır.
- **Parola:** unutursan PDF'i açmanın yolu yok. Parolalı PDF'in üstünde başka işlem yapmadan önce `coz` ile aç.
- **Form:** düz doldurulabilir (AcroForm) formlar içindir. Doldurulmuş alanları görüntüleyici yeniden çizer; bazı görüntüleyiciler alanı hemen göstermeyebilir.
- Görsel/imza ekleme, sayfa kırpma, sıkıştırma gibi işler yok.
- Taranmış PDF'te `pdf_metin.py` metin çıkaramaz ve uyarır; o zaman `pdf_ocr.py` kullan.

## Doğrulama
Çıktıyı `pdf_metin.py` ile geri aç; sayfa sayısını ve Türkçe karakterlerin (ş, ğ, ü, ö, ç, ı, İ) doğruluğunu kontrol et.

## Sık hatalar
- JSON'da son elemandan sonra virgül koyma.
- Var olmayan sayfa numarası verirsen script kaç sayfa olduğunu söyler.
- Tablo satırlarındaki hücre sayısı `basliklar` sayısıyla aynı olsun.
