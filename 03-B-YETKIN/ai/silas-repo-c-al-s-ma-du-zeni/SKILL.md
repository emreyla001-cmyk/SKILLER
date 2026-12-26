---
name: silas-repo-c-al-s-ma-du-zeni
description: "Silas deposunda (C:\\Users\\EMRE\\AI\\projeler\\silas) verilen
  görevi güvenli biçimde uygular: yalnızca görevde adı geçen dosyalara dokunur,
  `bun run test` ile doğrular, git durumunu salt-okunur kontrol eder ve sonucu
  kısa raporlar. Silas'ta kod değişikliği, test veya doğrulama isteyen işlerde
  kullan."
---
# Silas repo çalışma düzeni

## Yordam

1. Depoyu ve çalışma ağacını doğrula: `git -C C:\Users\EMRE\AI\projeler\silas status --short`. Kirli dosyalar senin dışında da olabilir; kural: yalnızca görevde adı geçen dosyalara dokun, çünkü başka oturumların değişikliklerini bozmak risklidir.
2. Görevdeki dosya listesini çıkar ve kapsamı sabitle. Listede olmayan API, test, modül dosyalarını değiştirme, silme, geri alma, çünkü kapsam dışı dokunuş geri döndürülemez kayıp yaratır.
3. Değişiklikten önce ilgili kodu oku (dosyayı oku veya `rg` ile simge ara): mevcut deseni, dil ve stili (Türkçe, küçük harf başlıklar) eşle, çünkü uyumsuz ekleme mevcut ekranları bozar.
4. Düzenlemeyi yap. Araç çağrısında zorunlu alanları tam ver (yol, aranan metin, yeni metin); eksik argüman hatası işi yarıda keser, o yüzden önce hedefi netleştir.
5. Regex yazarken kaçışları kontrol et: `rg` deseninde `{`, `(` gibi karakterleri düzgün kaçır, çünkü bozuk desen "repetition quantifier" hatası verir ve yanlış izlenim bırakır.
6. Yeni bağımlılık ekleme, harici CDN kullanma, çünkü bu depo stdlib ve mevcut dosyalarla çalışır.
7. Testleri çalıştır: `bun run test` (depo kökünde). Sonucu geçen/toplam olarak al; toplam beklenenden farklı olabilir, ölçüt kırık test olmamasıdır.
8. Söz dizimi hatası ayıklarken bile geçmişe dönük komut çalıştırma. Kural: `git commit/push/stash/reset/checkout` yasak; yalnızca `git status` ve `git diff` serbest, çünkü bir kez `git checkout` kirli ağaçtaki değişiklikleri sessizce sildi.
9. Doğrula: `git status --short` ile yalnızca beklenen dosyaların değiştiğini, `git diff` ile içeriğin doğru olduğunu göster.
10. Servisi yeniden başlatma, commit atma; iş bitince kısa raporu ver.

## Sonuç biçimi

Kısa, madde madde, kod bloğu kopyalamadan:
- değişen dosyalar (yol + ne eklendiği),
- eklenen/değişen fonksiyonların adları,
- test sonucu: geçen/toplam,
- `git status` özeti (yalnızca beklenen dosyalar),
- kural ihlali olduysa açıkça bildir.

## Kontrol

- `git status` çıktısında görevde adı geçen dosyalardan başkası görünmüyorsa kapsam korunmuş.
- `bun run test` kırık test vermiyorsa iş tamam.
- Test toplamı bekleneden farklıysa kırık yokluğunu belirt, sayıyı uydurma.
