---
name: arka-plan-izleyici
description: Uzun süren işleri (indirme, derleme, test, kod çalıştırma) arka planda izler ve bitince haber verir — sesli bildirim ve Windows bildirimi ile. Kullanıcı "bitince haber ver", "ne zaman biter", "kontrol et", "şu ne kadar sürdü", "indirme ilerlemesi" derse ya da uzun bir iş başlatıldığında kullan. Kullanıcı meşgulken ekrana bakamayacağı durumlarda "iş bitince söyle" diyince.
slash: true
---

# Arka Plan İzleyici — iş bitince haber ver

Ben **sürekli aktif olamam.** Kullanıcı konuşmazsam dönmem, oturum kapanırsa susarım.
Ama **bitişte haber verebilirim.** Bunun için izleyiciyi arka planda çalıştırırım.

## Ne zaman kullan

| Durum | Yap |
|---|---|
| "Bitince haber ver" | İzleyici kur |
| 3+ dakika sürecek iş | Kendiliğinden kur |
| Kullanıcı meşgul | İzleyici + bildirim şart |
| Kısa iş (<1 dk) | Kurma, bekle |

## Nasıl

```powershell
cd "C:\Users\EMRE\MASAUSTU_KLASORLERI\ASISTAN\3-BETIKLER"

powershell -WindowStyle Hidden -File izle.ps1 `
  -Ad "iş adı" `
  -Kontrol "(ollama list 2>&1 | Select-String 'qwen2.5:14b') -ne `$null" `
  -Sure 3600 -Aralik 60
```

| Parametre | Ne |
|---|---|
| `-Ad` | İşin adı — bildirimde görünür |
| `-Kontrol` | Kontrol komutu. **TRUE dönerse iş bitti** |
| `-Sure` | En fazla beklenecek saniye (varsayılan 3600) |
| `-Aralik` | Kaç saniyede bir kontrol (varsayılan 60) |

**Bitince:** Windows toast bildirimi + `Ring01.wav` sesi çalar.
**Süre dolarsa ve hâlâ bitmemişse:** uyarı bildirimi gelir.
**Log:** `%TEMP%\izleyici.log`

## Kontrol komutu örnekleri

| İş | Kontrol |
|---|---|
| Ollama model indirme | `(ollama list 2>&1 \| Select-String 'model-adi') -ne $null` |
| Dosya indirme | `Test-Path "$env:USERPROFILE\Downloads\dosya.zip"` |
| Derleme | `Test-Path ".next\BUILD_ID"` |
| Port açılması | `(Test-NetConnection -ComputerName localhost -Port 3000 -WarningAction SilentlyContinue).TcpTestSucceeded` |
| Dosya boyutu | `(Get-Item 'C:\x\y.iso' -EA SilentlyContinue).Length -gt 0` |

## Kurallar

| Kural | Neden |
|---|---|
| Kurduğumda **kaç dakika sürer** söyle | Kullanıcı bilmeli |
| Kurulumdan sonra **bir kez doğrula** çalışıyor | Sessiz hata olmasın |
| Kullanıcı "dur" derse **izleyiciyi kapat** | — |
| Bildirim geldiğinde **sonucu özetle** | Sadece "bitti" demek yetmez, ne oldu |

## Sınır — dürüst ol

İzleyici **süreç bittiğinde** haber verir. Süreç içinde olan biten olayları
(sayfa açıldı, hata çıktı) yakalamaz. Karmaşık işlerde periyodik kontrol gerekir.

Ayrıca: **oturum kapanırsa izleyici de kapanır** (child process). Süreçler
kalıcı olması için `Start-Process` ile ayrı başlatılmalı.

## Kayıt

Loglar: `%TEMP%\izleyici.log` · `izle.ps1` = `C:\Users\EMRE\MASAUSTU_KLASORLERI\ASISTAN`