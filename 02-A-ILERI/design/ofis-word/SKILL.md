---
name: ofis-word
description: Word (.docx) dosyası oluşturmak, mevcut bir .docx'i düzenlemek (bul-değiştir, izlenen değişiklik, yorum, görsel, paragraf ekleme) veya metnini okumak gerektiğinde kullan. Rapor, mektup, tutanak, tablolu belge ve belge düzeltme isteklerinde devreye girer.
---

# ofis-word

Model Word dosyasını elle kurmaz. Model sadece **JSON yazar**, script dosyayı üretir veya düzenler.

## Kurulum (bir kere)
    pip install python-docx        # yorum desteği için sürüm 1.2 veya üstü

## A) Yeni Word dosyası oluşturma

1. İçeriği düşün: başlık, bölümler, liste, tablo.
2. JSON yaz (`ornek.json` dosyasına bak).
3. Çalıştır:
       python scripts/word_olustur.py girdi.json cikti.docx

### JSON formatı

    {
      "baslik": "Belgenin ana başlığı",
      "bolumler": [ ...bloklar... ]
    }

| tur | gerekli alanlar | not |
|---|---|---|
| baslik | metin, seviye (1-3, ops.) | bölüm başlığı |
| paragraf | metin | düz yazı |
| liste | ogeler (liste), numarali (true/false, ops.) | madde işaretli veya numaralı |
| tablo | basliklar (liste), satirlar (liste listesi) | ilk satır kalın başlık |
| sayfa_sonu | - | yeni sayfaya geçer |

## B) Mevcut .docx dosyasını düzenleme

Orijinal dosya değişmez, sonuç yeni dosyaya yazılır.

    python scripts/word_duzenle.py islemler.json cikti.docx

JSON (`ornek_duzenle.json` dosyasına bak):

    {
      "kaynak": "girdi.docx",
      "islemler": [ ...işlemler... ]
    }

| islem | alanlar | ne yapar |
|---|---|---|
| bul_degistir | bul, yeni, izle (true/false, ops.), yazar (ops.) | metni değiştirir. `izle: true` ise **izlenen değişiklik** olarak yazar (silinen + eklenen görünür) |
| paragraf_ekle | metin, sonra (ops.), stil (ops.) | `sonra` metnini içeren paragrafın arkasına ekler, verilmezse sona |
| yorum_ekle | metin_icinde, yorum, yazar (ops.) | o metnin üzerine yorum balonu ekler |
| gorsel_ekle | dosya, genislik_cm (ops.) | belgenin sonuna görsel ekler |

**Şablon kullanımı:** Hazır bir .docx'i `kaynak` olarak ver, içine yeni paragraf/tablo/görsel ekle. Stiller ve sayfa düzeni korunur.

### Sınırlar (bilmen gerekenler)
- `izle: true` yalnızca aranan metin **tek bir biçim bloğu** içindeyse çalışır ve paragraf başına bir değişiklik yapar. Çalışmazsa "0 değişiklik" yazar.
- Mevcut izlenen değişiklikleri kabul/reddetme desteği yok.
- Yorumlar yalnızca gövde paragraflarındaki metne eklenir (tablo içine değil).
- Normal `bul_degistir`'de aranan metin biçim bloklarına bölünmüşse paragrafın karışık biçimi (kalın/italik karışımı) tek biçime iner.
- Görsel her zaman sona eklenir, belirli bir yere koymak için ayrı iş gerekir.

## C) Mevcut .docx dosyasını okuma

    python -c "import docx,sys; d=docx.Document(sys.argv[1]); print('\n'.join(p.text for p in d.paragraphs))" dosya.docx

Tablolar için `d.tables` üzerinden `satir.cells[i].text` oku. Yorumlar için `d.comments`.

## Doğrulama
Üretilen/düzenlenen dosyayı geri oku, beklenen değişikliğin olduğunu kontrol et. İzlenen değişiklik için dosyayı Word veya LibreOffice'te aç.

## Sık hatalar
- JSON'da son elemandan sonra virgül koyma. Dosyayı UTF-8 kaydet.
- Tablo satırlarındaki hücre sayısı `basliklar` sayısıyla aynı olmalı.
- Script "eksik alan" derse o işlemde istenen alanı ekle.
- Düzenlemede "0 değişiklik" yazarsa aranan metni birebir (büyük/küçük harf dahil) kontrol et.
