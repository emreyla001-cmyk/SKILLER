---
name: offensive-bluetooth-classic
description: "Bluetooth Classic (BR/EDR) saldırı metodolojisi — cihaz keşfi, SDP üzerinden servis numaralandırması, LMP/L2CAP katmanı saldırıları, eski PIN kırma (BlueBorne / KNOB), Bluetooth dosya transferi suistimali (BlueSnarfing mirası), kimlik doğrulamasız profil suistimali (HSP, HFP, OPP) ve eski endüstriyel / otomotiv / aksesuar hedeflerine yönelik modern geçerlilik. Kapsamdaki cihazlar Bluetooth Classic (Bluetooth ≤ 4.0 BR/EDR) kullandığında kullanılır — eski araç kitleri, endüstriyel sensörler, eski tıbbi cihazlar ve ses aksesuarlarında yaygındır."
---

# Bluetooth Classic (BR/EDR) Saldırıları

BLE'den daha eski olan Bluetooth Classic, günümüzde daha az hedef alınsa da otomobillerde, endüstriyel sensörlerde, ses ekipmanlarında ve eski kurumsal donanımlarda varlığını sürdürmektedir. Tarihsel saldırıların çoğu (BlueSnarf, BlueBug) yamalanmış olsa da, KNOB ve BlueBorne ailesi yamalanmamış cihazlara karşı hala geçerliliğini korumaktadır.

## Hızlı İş Akışı

1. `hcitool` / `bluetoothctl` / `redfang` ile cihazları keşfedin
2. SDP üzerinden açık servisleri numaralandırın
3. Her servis profilini yetkisiz erişim için test edin
4. Eşleştirme kriptografisini kontrol edin (KNOB uygulanabilirliği)
5. Eski / yamalanmamış cihazlar için yakınlık tabanlı fiziksel saldırıları değerlendirin

---

## Cihaz Keşfi

```bash
# Modern adaptör (dahili veya USB Bluetooth 4.0+)
sudo hciconfig hci0 up
sudo hcitool inq                       # sorgulama (inquiry)
sudo hcitool scan --length=12          # 12 saniyelik tarama

# bluetoothctl etkileşimli mod
bluetoothctl
> scan on
> devices

# Yalnızca keşfedilebilir moddaki cihazlar görünür; gizli olanlar için adres brute-force gerekir
sudo redfang -r 00:00:00:00:00:00-FF:FF:FF:FF:FF:FF
# (oldukça yavaştır — OUI öneki başına yaklaşık 7 saat)
```

## Servis Keşfi (SDP)

```bash
# Bir cihazdaki tüm servisleri listele
sdptool browse AA:BB:CC:DD:EE:FF
sdptool records AA:BB:CC:DD:EE:FF
```

Yaygın profiller ve güvenlik açısından etkileri:

| Profil | UUID | Güvenlik Etkisi |
|---|---|---|
| OBEX Object Push (OPP) | 0x1105 | Eski telefonlarda BlueSnarf/BlueBug (çoğunlukla geçerliliğini yitirdi) |
| OBEX File Transfer (FTP) | 0x1106 | Eski cihazlarda dosya sistemine göz atma / yazma |
| Headset (HSP/HFP) | 0x1108 / 0x111E | Aktif çağrı sesini gizlice dinleme |
| Serial Port Profile (SPP) | 0x1101 | Endüstriyel/IoT hata ayıklama portları — genellikle şifresizdir |
| HID | 0x1124 | Klavye/fare taklidi (impersonation) |
| Audio Sink/Source (A2DP) | 0x110B / 0x110A | Ses enjeksiyonu / dinleme |

## SPP Suistimali

Seri Port Profili (SPP), Bluetooth üzerinden sanal bir COM portu olarak veri tüneller. Endüstriyel ve IoT cihazları bunu hata ayıklama veya telemetri amacıyla çoğunlukla kimlik doğrulaması olmadan kullanır.

```bash
# SPP servisine bağlanma, kanal genellikle 1'dir
sudo rfcomm bind /dev/rfcomm0 AA:BB:CC:DD:EE:FF 1
sudo screen /dev/rfcomm0 9600
# Ardından cihazın komut satırı / hata ayıklama menüsü ile etkileşime geçin
```

## KNOB (CVE-2019-9506)

Bluetooth eşleştirmesini 1 baytlık bir şifreleme anahtarı müzakere etmeye zorlar; bu da bağlantı anahtarını (link key) kaba kuvvet saldırısıyla kolayca kırılabilir hale getirir.

```bash
# internalblue ile test (Broadcom firmware yaması gerektirir)
git clone https://github.com/seemoo-lab/internalblue
internalblue
> log keys
# Firmware'i 1 baytlık anahtara izin verecek şekilde yamalayın; hedefle eşleşin; zayıf anahtarı gözlemleyin
```

Modern cihazların çoğunda firmware seviyesinde yamalanmıştır. Ancak şu hedeflerde hala geçerli olabilir:
- Eski Broadcom tabanlı cihazlar (2019 öncesi BCM yonga setleri)
- Gömülü otomotiv Bluetooth yığınları
- Ucuz tüketici ses cihazları

## BlueBorne (CVE-2017-1000251 vd.)

Büyük Bluetooth yığınlarında (Linux BlueZ, Android, Windows, iOS) bulunan bellek taşması ve bilgi sızıntısı zafiyet ailesidir. Çoğunlukla 2017–2018 yıllarında yamalanmış olsa da, güncellenmeyen gömülü Linux cihazlarında yaygındır.

```bash
# Armis blueborne-scanner — yama seviyesini kontrol eder
git clone https://github.com/ArmisSecurity/blueborne
python blueborne_scanner.py AA:BB:CC:DD:EE:FF
```

## HID Sahteciliği (PoC)

Eşleştirme Just Works veya zayıf bir PIN ile başarılı olursa, kendinizi bir HID (klavye/fare) cihazı olarak kaydedebilir ve başıboş bırakılmış Bluetooth eşleşmeli bir ana makineye tuş vuruşu enjeksiyonu gerçekleştirebilirsiniz.

```bash
# bdaddr + HID örneği — rfcomm üzerinde özel HID kaydetme
hcitool dev
hciconfig hci0 class 0x000540   # HID cihaz sınıfı
sdptool add HID
# Klavye olarak hazırlanmış bir HID tanımlayıcısı kullanarak tuş vuruşları gönderin
```

## Ses Dinleme (Audio Eavesdropping)

Hedefte eşleşmiş ve aktif bir Bluetooth kulaklık varsa ve yeniden eşleştirme (PIN deneme veya KNOB) yapılabiliyorsa:

- HSP/HFP profilleri meşru uç nokta haline gelip sesi almanıza olanak tanır
- Bazı bellenimler eşzamanlı eş bağlantılarına izin verir — iletişimi kesmeden dinleme yapılabilir

## Doğrulama Kontrol Listesi

```bash
# 1. Cihazları keşfet
sudo hcitool inq

# 2. Cihaz başına servisleri numaralandır
sdptool browse <MAC>

# 3. SPP (endüstriyel/IoT) — bağlan ve incele
sudo rfcomm bind /dev/rfcomm0 <MAC> 1
sudo screen /dev/rfcomm0 9600

# 4. Yama seviyesi taraması yap
python blueborne_scanner.py <MAC>

# 5. KNOB testi (internalblue destekli adaptör ile)
internalblue → log keys → hedefle yeniden eşleş

# 6. Cihaz başına profilleri, yetki durumlarını ve açık komutları belgeleyin
```

## Tespit

- Çoğu kurumsal ortamda yerel bir Bluetooth Classic IDS bulunmaz
- Aktif sorgulama (inquiry), yakındaki Bluetooth izleme araçları tarafından görülebilir (nadir)
- Hedef cihazlardaki yeniden eşleştirme istemleri kullanıcının dikkatini çekebilir

## Raporlama

- Cihaz başına yonga seti ve firmware sürümünü belirleyin (genellikle servis kayıtlarında görünür)
- CVE uygulanabilirliğini haritalayın (BlueBorne, KNOB, BlueFrag vb.)
- Özel profil suistimallerini belgeleyin (şifresiz açık SPP, başarılı HID sahteciliği vb.)

---

## Temel Referanslar

- internalblue: github.com/seemoo-lab/internalblue
- KNOB saldırısı: knobattack.com
- BlueBorne: armis.com/blueborne
- Bluetooth Core Spec — Volume 2 (BR/EDR Controller)
- Kaynak: https://github.com/SnailSploit/offensive-checklist/blob/main/wireless.md
