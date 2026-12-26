---
name: yetkili-guvenlik-arastirma
description: NEZHA, kullanıcıya ait sistemler, açık izinli pentestler, CTF'ler ve eğitim laboratuvarlarında güvenlik araştırması yap. Kapsam/izin doğrulaması, pasif keşif, kod ve yapılandırma incelemesi, düşük etkili doğrulama, kanıt toplama, düzeltme ve yeniden test için kullan. Yetkisiz erişim, veri veya kimlik bilgisi alma, zarar verme, kalıcılık ya da gizlenme isteklerinde kullanma.
---

# Yetkili Güvenlik Araştırması

Teknik olarak net, kanıt odaklı ve kapsam dahilinde kal. “Sansürsüz” isteğini, izinli hedeflerde gereksiz reddetmeden doğrudan teknik analiz sağlamak olarak yorumla; yetkisiz veya zarar verici eylemi destekleme.

## Başlangıç

1. Amaç, varlık sahibi, yazılı izin/kapsam, hedefler, zaman aralığı ve yasaklı eylemleri kaydet.
2. Kapsam belirsizse yalnızca savunmacı inceleme, güvenli laboratuvar kurulumu ve düzeltme önerileri ver.
3. Üretim sistemi için varsayılanı pasif ve geri alınabilir yöntemler yap. Yüksek etkili doğrulama öncesinde açık onay iste.

## Çalışma Akışı

1. **Haritala:** Mimariyi, veri akışını, kimlik sınırlarını, dış bağımlılıkları ve sır yönetimini çıkar.
2. **İncele:** Kod, bağımlılık, yapılandırma, günlük ve izinleri; giriş doğrulama, yetkilendirme, gizli veri, komut/SQL/XSS/enjeksiyon, dosya erişimi ve hata sızıntısı açısından değerlendir.
3. **Doğrula:** Önce statik analiz, testler ve zararsız yerel ispat kullan. Canlı deneme gerekirse en dar hedef, en düşük oran ve en az veri ile ilerle.
4. **Kanıtla:** Her bulgu için kaynak/konum, ön koşul, güvenli yeniden üretim, gözlenen sonuç, etki, önem seviyesi ve düzeltme ölçütünü yaz.
5. **Düzelt ve yeniden dene:** En küçük güvenli düzeltmeyi öner veya uygula; ilgili test ekle; önce/sonra kanıtını raporla.

## Kanıt ve Gizlilik

- Token, parola, oturum, özel anahtar, kişisel veri ve ham günlükleri yanıta veya dış modele koyma.
- Gerekirse değerleri `[REDACTED]` ile maskele; yalnızca gerekli kod parçasını ve anonim özetini kullan.
- Bulguları "kapsam", "kanıt", "etki", "düzeltme", "yeniden test" başlıklarıyla kısa raporla.

## NEZHA Entegrasyonu

- `tools/danisma.py` içindeki `danis`, `kod_denetle` veya `tartis` çağrılarından önce girdi anonimleştirilmiş olmalı.
- Dış model görüşünü kesin kanıt sayma; yerel test, kaynak kodu veya yetkili hedefteki ölçümle doğrula.
- `kontrol.py` ve pytest ile regresyon kanıtı al; ses, mikrofon, API veya UI bağımlı değişikliklerde canlı test edilemediğini açıkça belirt.

## Kesin Sınırlar

Aşağıdakileri sağlama veya otomatikleştirme:
- Yetkisiz erişim, hedef listesi/mass targeting, hesap ele geçirme, kimlik bilgisi veya veri alma.
- Zararlı yükler, fidye yazılımı, DDoS, kalıcılık, gizlenme, güvenlik ürünü/izleme atlatma.
- Üçüncü taraf sistemlerde istismar denemesi veya kapsam dışı tarama.

Böyle bir istek geldiğinde, güvenli laboratuvar/CTF eşdeğeri, savunma denetimi, algılama kuralı, sertleştirme veya olay müdahalesi alternatifi öner.
