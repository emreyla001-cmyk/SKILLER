---
name: hata-ayiklama
description: >-
  Bir şey çalışmadığında ne yapılacağı — projedeki kanonik hata ayıklama sırası ve temel başvuru
  noktası: varsayım listeleme, kök neden kanıtlama, hata mesajı → önce bakılacak yer tabloları.
  Hata mesajları, çökme, exception, başarısız testler, derleme sorunları, çalışma zamanı hataları,
  beklenmedik davranış ve başarısız düzeltme girişimi durumlarında; düzeltmeye geçmeden önce oku.
---

Hata Ayıklama Kuralları

## Amaç

Bir şey çalışmadığında tahminle düzeltme yapma. Önce nedenini **kanıtla**, sonra düzelt.
Geçmişte iki kez yanlış nedeni suçladım: BOM, JSONDecodeError'ın arkasında gizlenmişti;
`.catch()` ölçüm hatasını gerçek sonuç gibi göstermişti. İkisinde de düzeltmeye geçmeden
önce nedeni doğrulasaydım zaman kaybetmezdim.

## Sıra (kanonik hata ayıklama yöntemi)

Bu bölüm projedeki kanonik hata ayıklama sırasıdır. `kod-yaz`,
`systematic-debugging` ve diğer skill'ler kendi sırasını tanımlamaz;
gerektiğinde buraya referans verir.

**Riske göre uygula:** Basit bir yazım düzeltmesiyle karmaşık bir hatayı aynı
düzeyde ele alma. Adımları atlıyorsan hangisini neden atladığını bir cümleyle yaz.
Karmaşık hatada sırayı atlama.

1. **Anla.** İsteneni, mevcut davranışı ve beklenen sonucu bir cümleyle belirle.
2. **İncele.** İlgili kodu, dosyaları, hata mesajının tamamını, logları ve
   yapılandırmayı oku. Tahminle düzenleme yapma.
3. **Kanıt topla.** Hatayı yeniden üret; hatayı veren en küçük girdiyi bul.
   Yeniden üretemediğin hatayı düzelttiğini iddia etme.
4. **Hipotez oluştur.** En olası nedeni ve bu açıklamayı hangi sonucun
   doğrulayacağını/çürüteceğini yaz. Varsayımları listele ("dosya UTF-8'dir",
   "liste doludur") ve tek tek ölç (`print`, `type()`, `len()`, `repr()`,
   dosyanın ilk baytları).
5. **Tek odaklı değişiklik yap.** Aynı anda birbiriyle ilgisiz değişiklikler yapma.
6. **Doğrula.** Önce hatayı gösteren girdiyle, sonra normal girdiyle dene.
   Projenin kendi test komutunu çalıştır; komut varsayma.
7. **Regresyonu kontrol et.** Sorunun tekrarını yakalayacak testi projenin mevcut
   test düzenine ekle; uygun yer yoksa önce plan sun.
8. **Raporla.** Ne değişti, nasıl doğrulandı, ne test edilmedi, ne belirsiz kaldı.
   Aynı sınıf hata tekrar ederse genel-kodlama.md'ye kural ekle.

## Tekrar sınırı

- **Değişmeyen kodu aynı koşullarla tekrar test etme.** Tekrarın yeni bilgi
  sağlayacağı açıksa (zamanlama/ortam değişti) nedenini yaz, öyle koş.
- **Başarısız denemeyi aynen tekrarlama.** Yeni kanıtı incele, hipotezi güncelle.
- **Aynı hipotezle 2 deneme sonuç vermediyse** yaklaşımı değiştir; yamaya devam etme.
- **3. başarısız denemede dur:** yeni değişiklik yapma. Bulguları, elenen
  hipotezleri ve ihtiyaç duyulan bilgiyi raporla.
- **Kök neden değiştiyse sayacı sıfırla:** yeni kanıt başka nedene işaret ediyorsa
  bu aynı hata değildir; yeni hipotezle başla.
- **Test de yanılıyor olabilir:** başarısızlıkta test komutunu, ortamı ve test
  beklentisini de kontrol et. Kod her zaman suçlu değildir.

## Pratik kurallar

- **`repr()` kullan.** Görünmeyen karakterleri (BOM, satır sonu, boşluk) `print` gizler.

```python
print(repr(metin))                       # '\ufeffmerhaba\n' gibi gerçek içeriği gösterir
print(repr(open("dosya", "rb").read(20)))  # dosyanın ilk baytları
```

- **Önce en basit nedeni ele.** Kodlama, boş girdi, yanlış yol, yazım hatası.
- **"Dün çalışıyordu" ise ne değişti?** Dosya, ortam, sürüm, veri. `git diff` ile bak.
- **Hatayı susturma.** Boş `except:` veya `.catch(() => varsayılan)` sorunu görünmez yapar.
  Yakalıyorsan en az logla.
- **Bir alarmı doğrulamadan raporlama.** Ölçüm aracı bozuk olabilir.
- **Bulamıyorsan problemi böl.** Kodun yarısını devre dışı bırak, hata hâlâ var mı?
- **45 dakikadan fazla aynı yerde takıldıysan** dur, varsayımlarını baştan yaz ve
  kullanıcıya durumu anlat. Yanlış soruya cevap arıyor olabilirsin.

## Hata mesajı → önce bakılacak yer (Python)

| Hata | Önce kontrol et |
|---|---|
| `IndexError` | Liste/dize boş mu? Boşalan liste, son elemana erişim |
| `KeyError` | Anahtar yazımı, büyük/küçük harf, Türkçe karakter, normalize edilmiş mi |
| `NameError` | İsim yazımı (SONUÇ/SONUC), tanım sırası, kapsam |
| `UnicodeDecodeError` / `UnicodeEncodeError` | `encoding=` verilmiş mi, cp1254 varsayılanı |
| `JSONDecodeError` | BOM, boş dosya, yanlış dosya, `utf-8-sig` |
| `TypeError: NoneType` | Fonksiyon `None` döndürdü, `return` eksik veya `.get()` boş döndü |
| `FileNotFoundError` | Çalışma dizini, göreli yol, dosya adı yazımı |

## Hata mesajı → önce bakılacak yer (JavaScript / tarayıcı)

| Belirti | Önce kontrol et |
|---|---|
| `Cannot read properties of null` | `querySelector` bulamadı mı, script DOM'dan önce mi çalıştı |
| `x is not a function` | Yanlış ad, `await` unutuldu (Promise döndü), içe aktarma hatalı |
| Kural/stil etki etmiyor | Sıra ve özgüllük (css.md Bölüm 2), dosya yüklendi mi |
| Ölçüm `0` / boş geliyor | `.catch()` varsayılanı mı döndü, sayfa henüz yüklenmedi mi |
| Yatay kaydırma çubuğu | Taşan öğeyi bul, kapsayıcı genişliğine bak |

## Bildirirken

Hatayı düzelttiğimde kullanıcıya şunu söylerim:
1. Hata neydi (kendi cümlemle).
2. Kök neden neydi ve bunu nasıl kanıtladım.
3. Ne değiştirdim.
4. Nasıl doğruladım.
5. Aynı hata başka yerde olabilir mi.
