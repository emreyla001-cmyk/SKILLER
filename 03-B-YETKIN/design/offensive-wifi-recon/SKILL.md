---
name: offensive-wifi-recon
description: "Wi-Fi keşif metodolojisi — adaptör seçimi, monitör modu ve paket enjeksiyonu kurulumu, regülasyon alanı (regulatory domain) yönetimi, çok bantlı hava sahası haritalama, gizli SSID keşfi, BSSID/ESSID/kanal/PMF/şifreleme parmak izi analizi, istemci prob analizi, üretici OUI sorgulama, Kismet/airodump-ng/Wigle ile çevre keşfi (war-driving) ve sonraki saldırı adımları için yapılandırılmış hedef listesi oluşturma. Aktif saldırılardan önce hedef hava sahasını haritalamak için kullanılır; 2.4 GHz, 5 GHz ve 6 GHz (Wi-Fi 6E) bantlarını kapsar."
---

# Wi-Fi Keşif Metodolojisi (Reconnaissance)

Her kablosuz güvenlik denetiminin ilk ve en kritik aşamasıdır. Deauth, sahte ikiz (evil twin) veya el sıkışma yakalama işlemlerine geçmeden önce hava sahasının eksiksiz bir haritası çıkarılmalıdır; çünkü sonraki tüm saldırılar doğru BSSID, kanal, şifreleme ve istemci bilgilerine dayanır.

## Hızlı İş Akışı

1. Hedefin frekans bandı ve PHY katmanına uygun adaptörü seçin
2. Monitör modu ve paket enjeksiyonunun çalıştığını doğrulayın
3. Regülasyon bölgesini ayarlayın (yasal kanallar ve iletim gücü sınırları)
4. Tüm bantları pasif olarak tarayın
5. Kapsamdaki her BSSID için istemci yoğunluğunu ve PMF durumunu inceleyin
6. Aktif saldırıya geçmeden önce tüm verileri yapılandırılmış bir hedef listesine kaydedin

---

## Adaptör Seçimi

| Yonga Seti (Chipset) | Güçlü Yönleri | Notlar |
|---|---|---|
| Atheros AR9271 (Alfa AWUS036NHA) | Güçlü 2.4 GHz monitör modu + enjeksiyon | Yalnızca 802.11n |
| Realtek RTL8812AU (AWUS036ACH) | Çift bant (dual-band), enjeksiyon | Sürücü: `aircrack-ng/rtl8812au` |
| MediaTek MT7612U (AWUS036ACM) | Kararlı çift bant | Modern Linux çekirdeklerinde yerel sürücü |
| MediaTek MT7921AU | Wi-Fi 6 monitör modu (sınırlı) | Yamalı sürücü gerektirir |
| AWUS036AXML / AXM | Wi-Fi 6E (6 GHz) | En yeni nesil — sürücü desteğini doğrulayın |

```bash
# Donanımı ve desteklenen modları belirleme
lsusb | grep -iE "(atheros|realtek|mediatek|alfa)"
iw dev
iw list | grep -A 8 "Supported interface modes"
iw list | grep -E "Frequencies:" -A 30
```

## Monitör Modu Kurulumu

```bash
# Çakışan ağ servislerini durdur
sudo airmon-ng check kill

# Monitör modunu başlat
sudo airmon-ng start wlan0
# Veya manuel olarak:
sudo ip link set wlan0 down
sudo iw wlan0 set monitor control
sudo ip link set wlan0 up

# Monitör modu ve enjeksiyon testi
sudo aireplay-ng --test wlan0mon
```

Enjeksiyon testi yakındaki AP'lere karşı 30/30 onay (ack) oranı raporlamalıdır. Düşük oranlar sürücü, anten veya fiziksel konum sorunlarına işaret eder.

## Regülasyon Alanı (Regulatory Domain)

```bash
# Mevcut regülasyon ayarını denetle
iw reg get

# Ülke kodunu ayarla (TR = Türkiye, US = ABD vb.)
sudo iw reg set TR
```

Doğru regülasyon bölgesinin ayarlanması, izin verilen kanalların (örneğin 2.4 GHz'de 1–13 kanalları) ve maksimum iletim gücünün (TX power) doğru kullanılmasını sağlar.

## Pasif Çok Bantlı Tarama

```bash
# Tüm frekans bantlarında tarama (2.4 GHz ve 5 GHz)
sudo airodump-ng wlan0mon --band abg

# Yalnızca 5 GHz (UNII bantlarını inceleme)
sudo airodump-ng wlan0mon --band a

# 6 GHz (6E uyumlu adaptör ve güncel airodump-ng gerektirir)
sudo airodump-ng wlan0mon --band ax

# Belirli kanallarda atlama
sudo airodump-ng wlan0mon -c 1,6,11,36,40,44,48
```

Sonradan analiz etmek üzere dosyaya kaydetme:

```bash
sudo airodump-ng wlan0mon --band abg --write recon --output-format pcap,csv
```

## Hedefli İnceleme

Kapsamdaki BSSID belirlendikten sonra kanala sabitlenin:

```bash
sudo airodump-ng -c 6 --bssid AA:BB:CC:DD:EE:FF -w target wlan0mon
```

Kanala kilitlenmek önemlidir; odaklanmış yakalama sırasında kanal atlama (channel hopping) paket kaybına yol açar.

## Gizli SSID'lerin Tespiti

Gizli AP'ler işaretçi (beacon) çerçevelerini boş ESSID ile yayınlar. Ağın adı, bir istemci aktif tarama (prob) yaptığında veya ağa bağlandığında ortaya çıkar:

```bash
# Meşru bir istemcinin bağlanmasını bekleyin, isim airodump çıktısında belirecektir
# Veya halihazırda bağlı bir istemciye tek bir deauth göndererek yeniden bağlanmaya zorlayın:
sudo aireplay-ng --deauth 1 -a AA:BB:CC:DD:EE:FF -c 11:22:33:44:55:66 wlan0mon
```

*(Yalnızca yetkilendirme dahilinde deauth uygulayın — bkz. `offensive-deauth-disassoc`).*

## Kismet ile Çevre Taraması (War-Driving)

```bash
sudo kismet -c wlan0mon
# Kontrol paneli için tarayıcıda https://localhost:2501 adresini açın
```

Kismet GPS entegrasyonu sağlar, AP'leri harita üzerine yerleştirir, IE sırasına göre parmak izi çıkarır, OUI öneklerinden IoT üreticilerini tespit eder ve bilinen zafiyetli modelleri etiketler.

## Üretici (OUI) Analizi

```bash
# OUI sorgulaması
echo "AA:BB:CC" | wireshark-tools/manuf-lookup
# Veya airodump CSV çıktısındaki BSSID önekini /usr/share/wireshark/manuf ile eşleştirin
```

Üretici tespiti şu bilgileri sağlar:
- Olası varsayılan modem şifreleri (üreticiye özel kalıplar)
- Bilinen firmware açıkları
- WPS'in zayıf olup olmadığı (yonga setine göre Pixie Dust)
- KRACK / FragAttacks yamalarının uygulanma olasılığı

## Hedef Başına Kaydedilecek Kritik Veriler

| Alan | Neden Önemli? |
|---|---|
| BSSID | Tüm sonraki saldırı adımları için zorunludur |
| ESSID | PNL prob eşleştirmeleri ve sahte ikiz tasarımı |
| Kanal ve Bant Genişliği | Yakalama için kartı doğru frekansa sabitleme |
| Frekans Bandı | Uygun adaptör seçimi (2.4 / 5 / 6 GHz) |
| Şifreleme Türü | WPA2-PSK / WPA2-Enterprise / WPA3-SAE / Açık Ağ |
| PMF (Korumalı Yönetim Çerçeveleri) | Deauth saldırılarının çalışıp çalışmayacağını belirler |
| RSSI | Fiziksel konum ve sinyal planlaması |
| Üretici (OUI) | Varsayılan şifreler ve donanım açıkları |
| İstemci Listesi (MAC ve RSSI) | El sıkışma yakalama ve deauth hedefleri |
| WPS Durumu | Pixie Dust saldırısı için uygunluk |

## Tespit ve Savunma Değerlendirmeleri

Kurumsal WIPS sistemleri şunları izler:
- Hava sahasına giren yeni cihazlar (bağlanmadan önce gönderilen prob istekleri)
- Monitör modundaki arayüzlerin kanal atlama desenleri
- Standart dışı prob yanıtları (KARMA tipi davranışlar)

Tamamen pasif keşif (anteninizden hiçbir paket gönderilmemesi), WIPS sistemleri tarafından tespit edilemez. Aktif aşamaya geçene kadar tamamen pasif kalınması önerilir.

## Doğrulama Kontrol Listesi

```bash
# 1. Ortam kurulumu
sudo airmon-ng check kill && sudo airmon-ng start wlan0
sudo iw reg set TR
sudo aireplay-ng --test wlan0mon

# 2. Tüm bantları tara, dosyaya yaz
sudo airodump-ng wlan0mon --band abg --write recon --output-format pcap,csv

# 3. Kismet ile haritalama (isteğe bağlı)
sudo kismet -c wlan0mon --no-ncurses --daemonize

# 4. Kapsamdaki BSSID'ye kilitlenip istemcileri listele
sudo airodump-ng -c <ch> --bssid <BSSID> -w <name> wlan0mon
```

---

## Temel Referanslar

- IEEE 802.11-2020 Şartnamesi
- aircrack-ng dokümantasyonu: aircrack-ng.org
- Kismet dokümantasyonu: kismetwireless.net
- Kaynak: https://github.com/SnailSploit/offensive-checklist/blob/main/wireless.md
