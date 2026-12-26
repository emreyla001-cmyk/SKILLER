---
name: offensive-lorawan-sub-ghz
description: "LoRaWAN ve sub-GHz (433 / 868 / 915 MHz) saldırı metodolojisi — LoRaWAN ABP/OTAA katılım saldırısı, ağ/oturum anahtarı yeniden kullanımı, çerçeve sayacı yeniden oynatma, TTN/Helium tipi ağlarda downlink enjeksiyonu, sub-GHz protokol yeniden oynatma (KeeLoq garaj kapıları, sabit kodlu kumandalar, TPMS sahteciliği, akıllı priz telemetrisi), HackRF / RTL-SDR / Flipper Zero iş akışları, Inspectrum / Universal Radio Hacker ile sinyal analizi ve özel paket formatlarının analizi. LoRaWAN dağıtımları (akıllı şehirler, varlık takibi, endüstriyel telemetri) veya lisanssız 433/868/915 MHz bantlarını kullanan tüm kablosuz cihazlar için kullanılır."
---

# LoRaWAN ve Sub-GHz Saldırıları

LoRaWAN, IoT cihazları için uzun menzilli ve düşük bant genişlikli iletişim sağlar — akıllı şehirlerde, varlık takibinde ve endüstriyel telemetride yaygındır. LoRaWAN dışında kalan 433 / 868 / 915 MHz ISM bantları ise garaj kapıları, kapı zilleri, akıllı prizler, hava istasyonları ve araç lastik basınç sensörleri (TPMS) tarafından kullanılır; bu cihazların çoğunda şifreleme zayıftır veya hiç yoktur.

## Hızlı İş Akışı

1. Frekans bandını ve modülasyonu belirleyin (LoRa CSS veya basit OOK/FSK)
2. Uygun donanımla iletimleri yakalayın (HackRF / RTL-SDR / Flipper Zero)
3. LoRaWAN için: katılım (join) ve yukarı yönlü (uplink) paketleri yakalayın; anahtar türetimini inceleyin
4. Özel sub-GHz protokolleri için: demodüle edin, paket formatını çıkarın, yeniden oynatın (replay) veya özel paket üretin

---

## Donanım Seçenekleri

| Araç | Frekans Aralığı | Kullanım Amacı |
|---|---|---|
| RTL-SDR | Yalnızca Alıcı (RX), 24 MHz–1.7 GHz | Düşük maliyetli pasif keşif |
| HackRF One | Alıcı/Verici (RX/TX), 1 MHz–6 GHz | Tam özellikli SDR alıcı-verici |
| Flipper Zero | Alıcı/Verici (RX/TX), sub-GHz | Hızlı yeniden oynatma ve sabit kodlu analizler |
| LimeSDR / BladeRF | Alıcı/Verici (RX/TX), geniş bant | LoRaWAN için yüksek doğruluklu SDR |
| YARD Stick One | Verici (TX) odaklı sub-GHz | Hedefli paket enjeksiyonu |
| Özel LoRa Ağ Geçidi (RAK / Heltec) | LoRaWAN çift yönlü | Standartlara tam uyumlu LoRaWAN güvenlik testleri |

## LoRaWAN Güvenlik Analizi

LoRaWAN, fiziksel LoRa katmanı üzerinde çalışan bir MAC protokolüdür. Cihazlar iki şekilde ağa dahil olur:
- **OTAA** (Over-the-Air Activation) — katılım sırasında oturum anahtarlarını dinamik türetir
- **ABP** (Activation By Personalization) — anahtarlar cihaza üretimde sabit yazılmıştır

### OTAA Katılım (Join) Yakalama

```bash
# HackRF + Inspectrum ile LoRa paketlerini yakalama
hackrf_transfer -r capture.iq -f 868000000 -s 1000000 -n 60000000

# PHY + MAC yığını ile deşifre etme
git clone https://github.com/Lora-net/LoRaMac-node
# Veya dinleme ağ geçidi olarak ChirpStack kullanımı
```

Join-Request ve Join-Accept paketleri cihazın AppKey anahtarıyla şifrelenir. Eğer AppKey cihazın belleniminden (firmware) çıkarılabilirse (bkz. `offensive-iot`):
- Join-Accept çözülerek `NwkSKey` ve `AppSKey` anahtarları kurtarılır
- Sonraki tüm veri trafiği çözülebilir ve sahte paketler enjekte edilebilir

### ABP — Sabit Kodlanmış Anahtarlar

ABP cihazlarında `NwkSKey` ve `AppSKey` üretim sırasında cihaza gömülür. Yaygın zafiyetler:
- Binlerce cihazda aynı fabrika çıkışlı anahtarın kullanılması
- Çerçeve sayacı (frame counter) sıfırlanma/aşım korumasının olmaması → geçmiş paketlerin yeniden oynatılabilmesi
- Tahmin edilebilir DevAddr (ardışık atamalar)

```bash
# NwkSKey + AppSKey + DevAddr biliniyorsa enjeksiyon:
git clone https://github.com/IoTsec/loraserver-attack-tools
python lora_inject.py --nwkskey <NWKS> --appskey <APPS> --devaddr <ADDR>
```

### Çerçeve Sayacı Yeniden Oynatma (Frame Counter Replay)

Eski LoRaWAN 1.0.x sürümlerinde sayaç denetimi her sunucu yazılımında katı uygulanmaz. Yakalanan bir uplink paketi farklı bir zaman damgasıyla yeniden gönderildiğinde sunucu bunu yeni veri olarak işleyebilir.

### Aşağı Yönlü (Downlink) Komut Enjeksiyonu

AppSKey ve NwkSKey anahtarlarına sahip olunduğunda, sahte konfigürasyon değişiklikleri ve uzaktan komutlar cihazlara downlink olarak enjekte edilebilir.

## Özel Sub-GHz Protokolleri

### Hızlı Yakalama ve Yeniden Oynatma (Flipper Zero / HackRF)

```bash
# RTL-SDR canlı izleme
rtl_433 -f 433.92M -A     # bilinen protokolleri otomatik ayrıştır
gqrx                       # spektrum analizörü ile frekansı bul

# Flipper Zero Sub-GHz menüsü: Read → modülasyonu tespit et → yakala → kaydet
# Ardından kaydedilen dosyayı verici olarak yeniden oynat

# HackRF ham RF yakalama
hackrf_transfer -r garage.iq -f 433920000 -s 8000000 -n 80000000
# Inspectrum ile görselleştir, OOK / FSK modülasyonunu incele, bitleri çöz
```

### KeeLoq (Eski Garaj Kapıları ve Araç Kumandaları)

KeeLoq, üretici anahtarına sahip 32-bitlik bir blok şifreleme algoritması kullanır. Üretici anahtarları geçmişte sızdırılmıştır:
- Değişen kod (rolling code) çözülebilir → sonraki geçerli kod tahmin edilebilir
- Sinyal yakalama ve yeniden oynatma ile kumanda ele geçirilebilir

### Sabit Kodlu (Fixed-Code) Kumandalar

Birçok ucuz garaj kapısı, kapı zili ve akıllı priz sabit kodlar kullanır — butona her basıldığında tam olarak aynı paket gönderilir. Bir kez yakalandığında süresiz olarak yeniden oynatılabilir:

```bash
# HackRF ile yeniden oynatma:
hackrf_transfer -t replay.iq -f 433920000 -s 8000000
```

### Lastik Basınç Sensörü (TPMS) Sahteciliği

Araç lastik basınç sensörleri 315/433 MHz bandında kimlik doğrulamasız yayın yapar. Sahte düşük basınç alarmları üretilebilir:

```bash
# Meşru TPMS verilerini yakala
rtl_433 -f 315M -F json | grep TPMS

# HackRF ile sahte uyarılar sentezleyin
```

### Bilinmeyen Protokolleri Çözümleme (Universal Radio Hacker)

```bash
# Universal Radio Hacker (URH)
urh
# .iq kaydını yükleyin, modülasyonu görsel olarak belirleyin,
# sembolleri otomatik tespit edin, bitleri çözün ve paket yapısını çıkarın
```

## Doğrulama Kontrol Listesi

```bash
# 1. Bandı ve modülasyonu belirle
rtl_433 -f <freq> -A
gqrx

# 2. LoRaWAN için:
#    - Ağ geçidini dinleme moduna al
#    - Katılım (join) ve uplink paketlerini topla
#    - Bellenimden (firmware) anahtarları çıkar

# 3. Özel sub-GHz cihazlar için:
#    - HackRF / RTL-SDR ile yakala
#    - Inspectrum veya URH ile analiz et
#    - Sabit kod veya zayıf şifrelemeyi yeniden oynatarak doğrula
```

---

## Temel Referanslar

- rtl_433 protokol veritabanı: github.com/merbanan/rtl_433
- Universal Radio Hacker: github.com/jopohl/urh
- RollingPwn (KeeLoq araştırması): github.com/AndrewMohawk/RollingPwn
- LoRaWAN Şartnamesi: lora-alliance.org
- Kaynak: https://github.com/SnailSploit/offensive-checklist/blob/main/wireless.md
