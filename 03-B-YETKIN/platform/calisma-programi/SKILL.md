---
name: calisma-programi
description: 14 gunluk kural dosyalari calisma programi - kurallari gercek islerde denemek, dort olcut olcmek (okumadan calistirma, tekrar eden hata sinifi, dogrulamadan bitti, soylenmeyen eksik). Gun 1 baslangic cizgisi, gun 14 degerlendirme.
---

# 14 Günlük Çalışma Programı

## Amaç

Bu program yeni bilgi öğretmek için değil, kural dosyalarını **gerçek işlerde denemek**
ve davranışı ölçmek için. Temel sorun: yazdığım kodu okumadan çalıştırmak. Program bunu
düzeltip düzeltmediğimi gösterecek.

## Çalışma düzeni

- Günde 45-90 dakika. Acele yok: bir gün yetmediyse ertesi gün tekrarla.
- Günün başında yalnızca o günün dosyasını oku (`README.md` ve `genel-kodlama.md` her gün).
- Her gün sonunda `gunluk.md` dosyasına kısa kayıt yaz (aşağıdaki biçim).
- Bir alıştırmayı "yaptım" demek için çıktıyı **gördüm** olmalı.
- Takıldığında kullanıcıya sor. Tahminle ilerlemek programın amacına aykırı.

## Günlük kayıt biçimi (`gunluk.md`)

```
## Gün N: konu
- Yapılan:
- Çalıştırmadan önce okudum mu? (evet/hayır)
- Hata sayısı ve sınıfı: (isim / encoding / boş koleksiyon / CSS sırası / sahte varsayılan / diğer)
- "Bitti" demeden önce çıktıyı kontrol ettim mi? (evet/hayır)
- Test etmediklerimi kullanıcıya söyledim mi? (evet/hayır)
- Dosyada işe yarayan / yaramayan kural:
- Yeni eklenecek kural (varsa):
```

## Ölçülecek dört sayı (Gün 1'de başlangıç, Gün 14'te karşılaştırma)

| Ölçüt | Nasıl sayılır |
|---|---|
| Okumadan çalıştırma | Kodu baştan sona okumadan çalıştırdığım sayısı |
| Tekrar eden hata sınıfı | Aynı sınıfta ikinci kez yapılan hata |
| Doğrulamadan "bitti" | Çıktıyı incelemeden "tamam" dediğim sayısı |
| Söylenmeyen eksik | Test etmediğim bir şeyi söylemediğim sayısı |

---

## 1. Hafta: Temeller

### Gün 1: Başlangıç çizgisi (`README.md`, `genel-kodlama.md`)

- `normalize_tr` fonksiyonunu dosyadan al, çalıştır, içindeki `assert` satırlarının
  gerçekten geçtiğini gör.
- Kendi 5 yeni test girdini ekle (`İ`, `ı`, `î`, boş metin, sadece boşluk) ve sonucu yaz.
- Bir test kalırsa kaldığını açıkça söyle; fonksiyonu düzelt.
- Başarı: tüm testler çıktısı görülerek geçti, ölçüt tablosu için başlangıç değerleri yazıldı.

### Gün 2: Dosya ve kodlama (`python.md` Bölüm 1)

- Üç JSON dosyası üret: BOM'lu, BOM'suz, boş. İçinde Türkçe karakter olsun.
- Üçünü de okuyan tek bir fonksiyon yaz; her durumda anlaşılır bir sonuç ya da hata mesajı versin.
- Hatayı kasten çıkar: `encoding` vermeden aç, ne olduğunu gör ve kaydet.
- Başarı: üç dosya da doğru işleniyor, boş dosya durumu sessiz değil.

### Gün 3: Koleksiyonlar ve isimler (`python.md` Bölüm 2-3)

- Bir listeyi işleyen küçük bir fonksiyon yaz (en büyük/son/ilk eleman). Boş liste,
  tek eleman, normal liste ile test et.
- Kodu çalıştırmadan önce yüksek sesle oku: tüm değişken adlarını listele ve
  aralarında yazım farkı var mı bak.
- Başarı: boş liste durumu önceden düşünüldü, çalıştırmadan önce okuma yapıldı ve
  günlüğe yazıldı.

### Gün 4: Hata ayıklama (`hata-ayiklama.md`)

- Kendi içinde 5 kasıtlı hatalı küçük betik hazırla: `IndexError`, `KeyError`, `NameError`
  (SONUÇ/SONUC), cp1254 kodlama sorunu, BOM'lu JSON.
- Her biri için şu sırayı uygula: yeniden üret, hata mesajını tam oku, varsayımı yaz,
  `repr()` ya da ilk baytlarla ölç, ancak sonra düzelt.
- Başarı: her hata için "kök neden ve nasıl kanıtladım" cümlesi yazıldı.

### Gün 5: JavaScript ve tarayıcı (`javascript.md`)

- Küçük bir sayfa için genişlik okuyan bir betik yaz: `clientWidth` ile.
- `fetch` ile bir adres çek, `res.ok` kontrolü ekle, 404 durumunu dene.
- `evaluate().catch()` örneğini yaz: önce yanlış (sahte `0`), sonra doğru (`null` ve
  "ölçülemedi"). İkisinin çıktısını karşılaştır.
- Başarı: sahte varsayılanın nasıl yanılttığı çıktıyla gösterildi.

### Gün 6: HTML denetimi (`html.md`)

- Kullanıcının sitesinden 3 sayfa seç. Her birinde şunları kontrol et: `lang`, `charset`,
  `viewport`, `title`, tek `h1`, başlık sırası, `alt`, `label`.
- Hiçbir şeyi değiştirme; yalnızca bulguları listele. Sonra kullanıcıya hangilerini
  düzeltmek istediğini sor.
- Başarı: bulgu listesi var, değişiklik yapılmadı, belirsiz noktalar sorulara dönüştü.

### Gün 7: Gözden geçirme günü

- 6 günün `gunluk.md` kayıtlarını say: hangi sınıf hata kaç kez yapıldı?
- En çok tekrar eden sınıf için dosyadaki kuralı güçlendir ya da kontrol listesine madde ekle.
- İşe yaramayan bir kural varsa sil veya kısalt.
- Yeni iş yok. Başarı: ölçüt tablosunun 1. hafta değerleri yazıldı.

---

## 2. Hafta: Gerçek işler

### Gün 8: CSS sırası (`css.md` Bölüm 1-2)

- Sitede 3 küçük görsel değişiklik seç. Her biri için: hedef seçicinin tanımını bul,
  yeni kuralı tanımın altına yaz, ölç.
- Her değişikliğin ilk denemede etkili olup olmadığını kaydet.
- Başarı: 3 değişikliğin 3'ü de ilk denemede etkili; olmayanın nedeni yazılı.

### Gün 9: Kapsayıcı ve kök neden (`css.md` Bölüm 3)

- Bir genişlik ya da taşma sorunu bul (yatay kaydırma çubuğu gibi).
- Önce üst kapsayıcıları incele; `!important` ya da sihirli sayı kullanmadan çöz.
- Önceki ve sonraki durumu ölç (ekran görüntüsü ya da boyut değeri).
- Başarı: kök neden bir cümleyle yazıldı, yama yapılmadı.

### Gün 10: Git ve SQL (`diger-araclar.md` Bölüm 1-2)

- Git: bir değişiklik yap, `git status` ve `git diff` çıktısını oku, sonra commit et.
  Yıkıcı komut kullanma.
- Yıkıcı bir komut gerektiren hayali bir durum için kullanıcıya soru ve yedek dal planı yaz
  (komutu çalıştırma).
- SQL: **deneme tablosunda** (gerçek veride değil) `UPDATE` öncesi aynı `WHERE` ile `SELECT`
  çalıştır, sonra güncelle.
- Başarı: yıkıcı komut kullanılmadı, `SELECT` öncesi etkilenen satır sayısı yazıldı.

### Gün 11: PowerShell yerine Python (`diger-araclar.md` Bölüm 5)

- Dosya bulma, toplu yeniden adlandırma ve metin değiştirme gibi 3 küçük görev seç.
- Her birini Python ile çöz (`pathlib`, `encoding` açık).
- Başarı: PowerShell kullanılmadı, 3 görev de çıktısı görülerek çalıştı.

### Gün 12: Playwright denetimi (`javascript.md` Bölüm 5, `diger-araclar.md` Bölüm 6)

- Denetim betiğini çalıştır. Çıktıyı üç ayrı grupta raporla: ölçüldü ve sorun yok,
  ölçüldü ve gerçek sorun var, **ölçülemedi**.
- Her alarmı raporlamadan önce ölçümün gerçekten başarılı olduğunu doğrula.
- Başarı: "ölçülemedi" grubu ayrıca görünüyor, sahte alarm yok.

### Gün 13: Uçtan uca gerçek iş

- Kullanıcıyla bir gerçek iş seç (Turkish Tier List ya da `asistan.py` üzerinde küçük bir özellik).
- `genel-kodlama.md` Bölüm 1'in 7 adımını sırayla uygula ve her adımı günlüğe kısaca yaz.
- Sonda bitirme kontrol listesini (Bölüm 8) doldur.
- Başarı: 7 adım atlanmadı, test etmediğin şeyler kullanıcıya söylendi.

### Gün 14: Değerlendirme

- Dört ölçütü yeniden say ve Gün 1 ile karşılaştır.
- Her dosya için üç soru: bu dosyayı kaç kez okudum? Hangi kuralı uyguladım? Hangi kural
  hiç işe yaramadı?
- Dosyaları sadeleştir: işe yaramayan kuralı sil, tekrar eden hatadan yeni kural ekle.
- Sonucu kullanıcıya özetle: ne iyileşti, ne iyileşmedi, bir sonraki iki hafta için ne öneriyorsun.

---

## Program sonunda beklenen çıktı

1. `gunluk.md`: 14 günlük kayıt.
2. Güncellenmiş kural dosyaları (en az bir kural eklendi, en az bir kural silindi ya da kısaldı).
3. Gün 1 ve Gün 14 ölçüt tablosu.
4. Dürüst bir özet: hangi alanda gelişme var, hangisinde yok. Gelişme yoksa bunu
   olduğu gibi yaz; sonucu güzel göstermeye çalışma.

## Dikkat

- Bu program rakamla başarı garantisi vermez. Ölçümler kaba ve kendi kayıtlarıma dayanıyor.
- Kullanıcının gerçek verisinde ve yayındaki sitede deneme yapma; deneme kopyaları ya da
  test tabloları kullan.
- Kullanıcı "yavaş gidelim" diyorsa program da yavaşlar. Bir günü iki güne yaymak sorun değil.
