---
name: offensive-krack-fragattacks
description: "KRACK (CVE-2017-13077..082) ve FragAttacks (CVE-2020-24586..588 + 26139-26147) — WPA2 istemcilerine (supplicant) yönelik anahtar yeniden yükleme, çerçeve parçalama ve birleştirme saldırı metodolojisi. Vanhoef'in test betikleri, modern yamalanmış sistemlere karşı uygulanabilirlik, güncellenmeyen gömülü IoT cihazları ve modern denetimlerdeki pratik sınırları kapsar. Eski istemcileri, gömülü sistemleri veya yama döngüsü zayıf üreticileri değerlendirirken kullanılır."
---

# KRACK ve FragAttacks

WPA2 istemci uygulamalarını hedef alan iki temel saldırı ailesidir. Her ikisi de ayrıntılı olarak belgelenmiş (KRACK 2017, FragAttacks 2021) ve modern işletim sistemlerinde büyük ölçüde yamalanmıştır; ancak gömülü sistemler ve IoT cihazları bu açıkları uzun süre barındırmaya devam etmektedir.

## Ne Zaman Geçerlidir?

| Saldırı Ailesi | Hedef | Yama Durumu |
|---|---|---|
| KRACK | 4 yönlü el sıkışma / GTK / FT / TDLS içindeki WPA2 istemcileri | Büyük işletim sistemlerinde 2017–2018'de yamalandı |
| FragAttacks | WPA2/WPA3 genelinde çerçeve parçalama/birleştirme mekanizması | Çoğu ağ yığınında 2021–2022'de yamalandı |

Günümüzde başarı olasılığı şu hedeflerde yüksektir:
- Gömülü OEM cihazları (güvenlik kameraları, sensörler, POS terminalleri)
- Eski Android telefonlar (yamalanmamış Android < 8)
- Endüstriyel / SCADA Wi-Fi istemcileri
- Wi-Fi özellikli akıllı oyuncaklar, akıllı ampuller ve isimsiz IoT donanımları

Modern Windows 11, iOS 16+, Android 13+ ve hostapd-2.10 sistemleri bu saldırılara karşı korumalıdır.

## KRACK — Anahtarın Yeniden Yüklenmesi (Key Reinstallation)

4 yönlü el sıkışmanın M3 mesajının yeniden iletimi, istemcinin sıfırlanmış sayaçlar (nonce/replay counters) ile aynı PTK anahtarını yeniden yüklemesine neden olur. Yeniden kullanılan anahtar akışı altında şifrelenen çerçeveler çözülebilir hale gelir.

```bash
# Vanhoef'in resmi test betikleri
git clone https://github.com/vanhoefm/krackattacks-scripts
cd krackattacks-scripts/krackattack
sudo ./krack-test-client.py --interface wlan0
# Bağlı istemcinin güvenlik durumunu test eder
```

Çıktı, istemcinin hangi CVE varyantlarına karşı savunmasız olduğunu listeler.

### Pratik Sonuçlar

Başarılı olduğunda:
- İstemci ile AP arasındaki WPA2 şifreli çerçevelerin deşifre edilmesi
- TKIP'e düşürme ile paket enjeksiyonu yapılabilmesi
- İlgili anahtar döngüsü süresince oturum anahtarlarının elde edilmesi

*Not: Bu bir PSK kırma saldırısı değildir; ağın Wi-Fi parolasını doğrudan açığa çıkarmaz.*

## FragAttacks — Çerçeve Birleştirme Zafiyetleri

FragAttacks, 802.11 parçalama (fragmentation) ve birleştirme (aggregation) özelliklerini suistimal ederek şifreli ve düz metin parçaları karıştıran veya meşru çerçevelere sahte veriler ekleyen bir saldırı modelidir.

```bash
git clone https://github.com/vanhoefm/fragattacks
cd fragattacks
sudo ./test-fragattacks.py wlan0 --interface wlan0
# Tüm varyantları kapsayan yaklaşık 12 testlik paket
```

| CVE | Mekanizma |
|---|---|
| CVE-2020-24588 | A-MSDU sahteciliği — özel hazırlanmış A-MSDU alt çerçeveleri enjekte etme |
| CVE-2020-24587 | Karışık anahtarlı parça önbelleği zehirleme |
| CVE-2020-24586 | Bağımsız parça önbelleği → yeniden kullanım |
| CVE-2020-26139 | Kimlik doğrulamadan önce düz metin çerçevelerin iletilmesi |
| CVE-2020-26140 | Korumalı ağda düz metin çerçevelerin kabul edilmesi |

### Pratik Sonuçlar

- İstemcinin meşru olarak kabul ettiği sahte çerçeveleri enjekte etme (HTTP yönlendirme, DNS zehirleme)
- Önbellek durumundan deşifre edilmiş veri parçalarını okuma
- Özel A-MSDU yapıları üzerinden veri sızdırma

## Hedefleme İş Akışı

1. Kapsamdaki istemciyi tanımlayın (MAC adresi, işletim sistemi, üretici)
2. Yama olasılığını değerlendirin — modern işletim sistemleri genellikle yamalıdır, gömülü sistemler savunmasız olabilir
3. Test paketini kontrollü bir AP düzeneği üzerinden çalıştırın
4. Tespit edilen her zafiyeti ilgili CVE numarasıyla ayrı olarak raporlayın

```bash
# Testi yöneten sahte AP
sudo hostapd-mana /tmp/krack_test_ap.conf

# İstemciyi bağlanmaya zorlayın (gerçek AP'ye deauth uygulayarak)
sudo aireplay-ng --deauth 5 -a <real-BSSID> -c <client-MAC> wlan0mon

# Bağlandıktan sonra testi başlatın
sudo ./krack-test-client.py --interface wlan0
```

## Tespit ve Savunma

- WIPS sistemleri, saldırgan AP'ye yapılan deauth kaynaklı geçişleri alarm olarak işaretleyebilir
- Test betikleri belirgin çerçeve desenleri oluşturur; kurumsal WIPS Vanhoef'in araç imzalarını tanır
- Protokol seviyesinde başarılı sömürü neredeyse tamamen sessiz gerçekleşir

## Raporlama

Savunmasız bulunan her CVE için:
- İstemci donanım modeli ve firmware sürümü
- Test edilen varyant ve sonuç (savunmasız / yamalı / kısmi)
- Denetim bağlamındaki pratik etkisi (yalnızca şifre çözme mi, enjeksiyon mümkün mü?)
- İyileştirme adımları: Üretici yama bağlantıları, WPA3 + PMF yapılandırması

---

## Temel Referanslar

- KRACK: krackattacks.com (Vanhoef)
- FragAttacks: fragattacks.com (Vanhoef)
- USENIX Security 2017 (KRACK), USENIX Security 2021 (FragAttacks) akademik makaleleri
- Kaynak: https://github.com/SnailSploit/offensive-checklist/blob/main/wireless.md
