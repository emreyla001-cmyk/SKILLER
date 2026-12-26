---
name: salt-okunur-commit-denetimi
description: Bir commit'te iddia edilen düzeltmeleri yalnız okuyarak doğrular; testleri çalıştırır, her iddiayı dosya:satır ve gerekiyorsa geçici bir betikle ölçer, bulguları sabit biçimde ve kelime sınırında döndürür. "Denetle", "kapanışları doğrula", "bu commit düzeltti mi", "read-only incele" denildiğinde veya önceki turun bulgularının kapandığı iddia edildiğinde kullan.
---

# Salt okunur commit denetimi

Amaç: bir düzeltme turundan sonra "kapandı" iddialarının gerçekten kodda ve testte karşılığı olduğunu kanıtlamak. Kod yazmadan, dosya değiştirmeden, git yazma komutu çalıştırmadan.

## 1. Kapsamı ve yasakları netleştir

Read-only istenmişse: dosya düzenleme, silme, taşıma yok; `git checkout`, `stash`, `reset`, `add`, `commit` yok. Serbest olan `git log`, `git diff`, `git show` ve test komutudur.

Neden: denetim sırasında ağacı değiştirmek, incelenen commit ile ölçülen davranışı ayırır ve kanıtı geçersiz kılar.

## 2. Testi ilk iş çalıştır

Deponun test komutunu çalıştır, toplam sayıyı not et. Ağ veya port kullanan testler tek seferlik düşebilir; düşerse bir kez daha çalıştır, iki düşüşü gerçek hata say.

Neden: geçen test sayısı, sonraki maddelerdeki "test var" iddiasının tabanıdır; testi sona bırakmak, bulgular yazıldıktan sonra tabloyu değiştirir.

## 3. Farkı oku, iddiaları satırlara eşle

Önceki commit ile yeniyi karşılaştır (`git diff <eski> <yeni> -- <dosya>`), sonra her iddia için hedef satırı açıp gerçek kodu gör.

Neden: commit mesajı ve kullanıcı özeti niyeti anlatır, kodu değil; satırı görmeden "kapandı" demek yanlış pozitif üretir.

## 4. Testin ne ölçtüğünü testin içinde doğrula

Yeni testin attığı isteği, karşılaştırdığı alanı ve beklediği kodu oku. Test, düzeltilen yolu gerçekten kullanıyor mu, yoksa başka bir hazırlık adımı sayesinde mi yeşil?

Neden: test, hatayı tetikleyen yolu atlayıp yine geçebilir; o zaman düzeltme kapalı görünür, yol açık kalır.

## 5. Şüpheli yolu geçici betikle ölç

Testin kapsamadığı bir yol şüpheliyse, modülleri doğrudan içe aktaran küçük bir betiği geçici klasörde çalıştır: geçici veritabanı yolu ver, asgari kayıtları ekle, fonksiyonu çağır, dönen alanları yazdır. İş bitince geçici dosyaları sil.

Neden: statik okuma, bir alanın hangi dalda dolduğunu göstermez; gerçek çağrı gösterir. Kalıcı depoya yazmamak denetimi read-only tutar.

## 6. Yan etkiyi ölç

Düzeltmenin dokunduğu alanı paylaşan diğer yolları aynı betikle bir kez çalıştır: eski davranış korunuyor mu, aynı alan başka durumda yanlış değer alıyor mu.

Neden: dar bir düzeltme, aynı alanı okuyan ikinci yolu sessizce bozabilir; testler o yolu kapsamıyorsa yalnız ölçüm yakalar.

## 7. Eşzamanlılık iddiasını ayır

"Paralel istek" testi, istekleri aynı anda atsa bile sunucu işleyicisi senkron ise gerçek yarışı değil sıralı çakışmayı ölçer. Bunu bulgu olarak yaz ama kayıp sayma; asıl riski (kontrol-sonra-yaz aralığı) ayrı belirt.

Neden: testin adı ile ölçtüğü şey farklı olabilir; okuyucu "yarış testi var" diye riski kapanmış sanmamalı.

## 8. Biçimi ve sınırı koru

Her bulgu tek satırda `dosya:satır — durum — gerekçe` (istenirse sorun, neden, öneri). Durum için yalnız `kapandi`, `kismi`, `acik` kullan; şüphe varsa `acik` yaz. Son satır `KARAR: gecerli` veya `KARAR: duzeltme gerekli`. Verilen kelime ve madde sınırını aşma.

Neden: aynı biçim turlar arası karşılaştırmayı ve karar satırının tek bakışta görülmesini sağlar; sınır aşımı mesajı okunmaz yapar.

## 9. Kapanışta yazdıklarını bildir

Read-only işte bile geçici betik veya veritabanı dosyası oluştuysa nerede olduğunu söyle; oluşmadıysa açıkça yaz. Doğrulayamadığın noktayı ayrı belirt.

Neden: kullanıcı read-only derken diskte iz kalmadığını varsayar; sürpriz dosya güven kaybıdır.
