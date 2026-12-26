---
name: offensive-z-wave
description: "Z-Wave saldırı metodolojisi — Z-Force / EZ-Wave / RTL-SDR + ZniffMobile ile paket dinleme, S0 (eski) ağ anahtarı türetme zafiyeti ve anahtar yeniden kullanımı, S2 (modern) ECDH devreye alma analizi, kimlik doğrulamasız düğümlerde yeniden oynatma/enjeksiyon, test kurulumlarında varsayılan anahtar denemeleri ve ev otomasyonu ağ geçidi (hub) sıçramaları. Akıllı ev cihazlarını (kapı kilitleri, sensörler, garaj kontrolcüleri) hedeflerken kullanılır."
---

# Z-Wave Saldırıları

Z-Wave, 800/900 MHz ISM bandında çalışır (ABD: 908 MHz, AB/TR: 868 MHz). Eski ağlar, sabit türetimli bir ağ anahtarına sahip olan ve zayıflıkları uzun süredir bilinen **S0** güvenlik şemasını kullanırdı. 2017'den itibaren Z-Wave Plus v2 için zorunlu hale gelen **S2** ise ECDH tabanlı devreye alma mekanizması kullanır ve çok daha güçlüdür.

## Hızlı İş Akışı

1. Bölgeyi belirleyin (AB/TR: 868.4 MHz, ABD: 908.4 MHz) — adaptör frekansı eşleşmelidir
2. Cihaz ekleme (inclusion/commissioning) trafiğini dinleyin — anahtarların değiş tokuş edildiği andır
3. Çerçeve biçiminden S0 mı yoksa S2 mi kullanıldığını belirleyin
4. S0 için: anahtarı türetin ve yeniden oynatın; S2 için: ECDH analizi ve uygulama hatalarını arayın

---

## Donanım Seçenekleri

| Adaptör | Kullanım Amacı |
|---|---|
| EZ-Wave (Özel HackRF Firmware) | Modern, tam alıcı-verici |
| Aeotec Z-Stick | Ticari kontrolcü, meşru düğüm testi için faydalı |
| HackRF + Açık Z-Wave Firmware | Çok bantlı SDR yaklaşımı |
| RTL-SDR + ZniffMobile | Yalnızca pasif dinleme için düşük maliyetli sniffer |

## Paket Dinleme (Sniffing)

```bash
# EZ-Wave (HackRF firmware tabanlı)
git clone https://github.com/cureHsu/EZ-Wave
ezwave-sniff -f 868.4MHz -o capture.pcap

# Wireshark'ın dahili Z-Wave ayrıştırıcısı ile inceleme
wireshark capture.pcap
```

Kontrolcünün yeni bir cihaz eklediği "Inclusion" aşamasını yakalayın; ağ anahtarı bu pencerede havadan iletilir.

## S0 Güvenlik Zafiyeti

S0, ilk cihazın eklenmesi sırasında ağ anahtarını tamamen sıfırlardan oluşan (`000000...`) sabit bir PSK ile şifreleyerek türetir. Bu sabit materyal halka açıktır — ağa yeni bir cihaz eklenirken dinlenen tüm S0 trafiği çevrimdışı çözülebilir:

```
S0 Devreye Alma Akışı:
  1. Yeni düğüm katılır → Kontrolcü anahtarı sıfır-PSK şifrelemesiyle gönderir
  2. Saldırgan çerçeveyi dinler → Oturum anahtarını anında türetir
  3. O ağdaki geçmiş ve gelecek tüm S0 iletişimi deşifre edilebilir hale gelir
```

Eğer bir düğümü fabrika ayarlarına sıfırlayarak veya meşru cihaz ekleme anını ~2 saniyelik pencerede dinleyebilirseniz, tüm ağın anahtarını elde edersiniz.

## S2 (Z-Wave Plus / S2 Authenticated)

S2, S0 zafiyetini ECDH kullanarak çözer:
- Her cihaz Curve25519 anahtar çiftine sahiptir
- Ekleme sırasında cihaz üzerindeki QR/etikette basılı DSK (Device Specific Key) bant dışı (out-of-band) doğrulanır
- Ağ anahtarı hiçbir zaman havadan açık veya zayıf şifrelemeyle iletilmez

S2 saldırı yüzeyi çoğunlukla yapılandırma ve uygulama hatalarına odaklanır:
- Kontrolcünün "cihaz ekleme" modunu sürekli açık bırakması
- S2 doğrulama mantığındaki bellenim hataları
- Cihaz üzerindeki etikette yazılı DSK anahtarının fiziksel olarak okunması

## Kimlik Doğrulamasız Düğümlerde Paket Enjeksiyonu

Bazı düşük maliyetli Z-Wave cihazları (eski sensörler, temel prizler) S0 veya S2'yi zorunlu kılmaz ve komutları düz metin kabul eder:

```python
# scapy-zwave ile özel çerçeve enjeksiyonu
from scapy.contrib.zwave import *
frame = ZWave(home_id=0x12345678)/ZWaveBasic(set_value=0xff)
sendp(frame, iface='ezwave0')
```

Bu durum; hedefin şifreleme doğrulaması yapmaması halinde kilitlerin açılmasına, ışıkların tetiklenmesine veya sensörlerin devre dışı bırakılmasına yol açabilir.

## Ev Otomasyonu Ağ Geçitlerine (Hub) Sıçrama

Z-Wave cihazları bir kontrol merkezi (SmartThings, Home Assistant, Hubitat, Z-Wave JS) üzerinden yönetilir. Bu ağ geçitleri Z-Wave ağ anahtarlarını düz metin dosyalarda saklar:
- **Home Assistant:** `~/.homeassistant/zwave_js.json` dosyası doğrudan ağ anahtarlarını barındırır
- **Hubitat:** Web arayüzü varsayılan parolalarla korunmuş olabilir

Ağ geçidi ele geçirildiğinde, bağlı tüm Z-Wave cihazlarının komut yetkisi ve ağ anahtarları elde edilir (bkz. `offensive-iot`).

---

## Temel Referanslar

- EZ-Wave: github.com/cureHsu/EZ-Wave
- Silicon Labs Z-Wave 700 Serisi Şartnamesi
- Kaynak: https://github.com/SnailSploit/offensive-checklist/blob/main/wireless.md
