---
name: ofis-powerpoint
description: PowerPoint (.pptx) sunumu oluşturmak, mevcut bir .pptx'i düzenlemek (metin değiştirme, slayt ekleme/silme/taşıma, görsel, konuşmacı notu) veya metnini okumak gerektiğinde kullan. Sunum, slayt, toplantı sunumu ve sunum düzeltme isteklerinde devreye girer.
---

# ofis-powerpoint

Model slaytları elle kurmaz. Model sadece **JSON yazar**, script dosyayı üretir veya düzenler.

## Kurulum (bir kere)
    pip install python-pptx

## A) Yeni sunum oluşturma

1. Akışı planla: kapak, 3-8 içerik slaytı, sonuç.
2. JSON yaz (`ornek.json` dosyasına bak).
3. Çalıştır:
       python scripts/ppt_olustur.py girdi.json cikti.pptx

    {
      "slaytlar": [
        {"tur": "kapak", "baslik": "...", "altbaslik": "..."},
        {"tur": "icerik", "baslik": "...", "maddeler": ["...", "..."], "notlar": "konuşma notu"},
        {"tur": "icerik", "baslik": "...", "metin": "madde yerine düz yazı"}
      ]
    }

### İyi slayt kuralları
- Slayt başına en fazla 5-6 madde, her madde tek satıra yakın.
- Başlık kısa ve açıklayıcı. Uzun açıklamayı `notlar` alanına koy.
- İlk slayt kapak, son slayt sonuç ya da sonraki adımlar.

## B) Mevcut .pptx dosyasını düzenleme

Orijinal dosya değişmez, sonuç yeni dosyaya yazılır. Slayt numaraları **1'den** başlar.

    python scripts/ppt_duzenle.py islemler.json cikti.pptx

JSON (`ornek_duzenle.json` dosyasına bak): `{"kaynak": "girdi.pptx", "islemler": [ ... ]}`

| islem | alanlar | ne yapar |
|---|---|---|
| metin_degistir | bul, yeni | tüm slaytlardaki (tablolar dahil) metni değiştirir |
| slayt_ekle | baslik, maddeler veya metin, notlar (ops.), konum (ops.) | yeni slayt ekler; `konum` verilirse o sıraya taşır, yoksa sona |
| slayt_sil | no | slaydı siler |
| slayt_tasi | no, hedef | slaydı yeni sıraya taşır |
| gorsel_ekle | slayt, dosya, sol_cm, ust_cm, genislik_cm | slayta görsel koyar |
| not_yaz | slayt, metin | konuşmacı notunu yazar/değiştirir |

**Şablon kullanımı:** Hazır tasarımlı bir .pptx'i `kaynak` olarak ver. Yeni slaytlar o dosyanın yerleşimleriyle eklenir. Gerekmeyen örnek slaytları `slayt_sil` ile temizle.

### Sınırlar (bilmen gerekenler)
- Birden fazla sunumu tek dosyada **birleştirme yok**.
- Yorum (comment) ekleme/okuma yok.
- `.potx` şablon dosyası doğrudan açılmaz: PowerPoint'te `.pptx` olarak kaydedip öyle ver.
- Uzun metin otomatik küçülmez, taşabilir. Kısa tut.
- `metin_degistir` aranan metin biçim bloklarına bölünmüşse o paragrafın karışık biçimi tek biçime iner.

## C) Mevcut .pptx dosyasını okuma

    python -c "
    import sys
    from pptx import Presentation
    for i, s in enumerate(Presentation(sys.argv[1]).slides, 1):
        print('--- Slayt', i)
        for sh in s.shapes:
            if sh.has_text_frame: print(sh.text_frame.text)
    " dosya.pptx

## Doğrulama
Dosyayı okuma komutuyla aç; slayt sayısını, sırasını ve başlıkları kontrol et.

## Sık hatalar
- JSON'da son elemandan sonra virgül koyma.
- Slayt silince/taşıyınca sonraki işlemlerin numaraları kayar. İşlemleri bu sırayı düşünerek yaz.
