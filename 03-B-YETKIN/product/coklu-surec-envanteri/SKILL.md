---
name: coklu-surec-envanteri
description: Bir uygulamanın aynı anda kaç kopyasının çalıştığını, aynı donanım kaynağını (mikrofon, ekran, port, GPU) paylaşıp paylaşmadığını ve tek örnek koruması olup olmadığını ölçer. Ses/görüntü bozukluğu, donmuş pencere, kota ikiye katlanması, "eskisi kapanmıyor" gibi belirtilerde ve uygulama arka planda çalışıyor mu sorusunda kullan.
---

# Çoklu Süreç Envanteri

Uygulamanın bir kopyası çalışıyor sanıyorsan **say**. Göz yanıltır.

## NEDEN

8 Ekim 2026, NEZHA: **4 ayrı `main.py --headless` süreci** aynı anda yaşıyordu.
Dördü de mikrofonu (index 1) açıyordu. Sonuç:

| Belirti | Gerçek neden |
|---|---|
| Transkripsiyon **%91 bozuk** (`Me rha ba`, `Ne ysa`) | Ses akışı 4 sürece bölündü |
| Kazanç ayarı **işe yaramadı** | Sorun ses seviyesi değil, paylaşım |
| Kota **4 kat** harcanıyor | Her süreç Gemini'ye ayrı bağlanıyor |
| `pid` **saatler sonra** tekrar göründü | Süreç hiç ölmemiş |

Tek örnek koruması olmayan bir launcher, her tıklamada bir kopya daha ekler.

## Belirti → şüphe

| Belirti | Şüphelen |
|---|---|
| Ses/transkripsiyon bozuk, kelimeler bölünüyor | Aynı mikrofonu paylaşan süreçler |
| Kota beklenenden hızlı bitiyor | Her kopya ayrı bağlanıyor |
| Uygulama "kilitli", ekran donmuş | Ölü arayüz + yaşayan arka plan |
| Kaynak kullanımı makulden yüksek | Eski kopyalar kapanmamış |
| Kapat deyince hemen geri geliyor | Restart loop / crash-recovery |

## Nasıl ölçülür

### 1. Günlükten PID geçmişi

```python
import re
for l in Path("loglar/gunluk-YYYY-AA-GG.log").read_text(
        encoding="utf-8", errors="replace").splitlines():
    m = re.search(r"OTURUM BASLADI\s+pid=(\d+)", l)
    if m:
        print(l[:8], m.group(1))
```

> **Anahtar sinyal:** aynı `pid` **farklı saatlerde** tekrar geçiyorsa o süreç
> arada ölmemiş demektir. Tek seferlik görünüm yalan söyler.

### 2. Canlı envanter

```python
import json, subprocess
r = subprocess.run(
    ["powershell", "-NoProfile", "-Command",
     "Get-CimInstance Win32_Process | Select-Object ProcessId,"
     "ParentProcessId,CommandLine | ConvertTo-Json -Compress"],
    capture_output=True, text=True, encoding="utf-8", errors="replace",
    timeout=90)
if r.returncode != 0:
    raise SystemExit("süreç listesi alınamadı: %s" % r.stderr[:120])
surec = json.loads(r.stdout)
if isinstance(surec, dict):
    surec = [surec]
```

> **Tuzak:** `Get-Process` sadece **görünür pencere** olanları verir.
> Arka plan süreçlerini görmez. `Win32_Process` gerekir.

### 3. Kaynak paylaşımı

Her sürecin komut satırından **donanım/port argümanları** çıkar:

| Argüman | Paylaşılan kaynak |
|---|---|
| `--headless` + ses aracı | mikrofon |
| `--port 7799` | TCP portu |
| `--screen` / `analyze_screen` | ekran |
| GPU isteyen iş | VRAM |

Aynı argüman iki süreçte → **çakışma var.**

### 4. Ebeveyn zinciri

```
PID 9360  parent=18220   launcher
PID 16308 parent=9360    çocuk  ← /B açtıysa bu normal
PID 16304 parent=6704    ikinci launcher
PID 8228  parent=16304   çocuk
```

İki ayrı kök → **iki bağımsız başlatma.**

## Tek örnek koruması

Launcher'da şu **yoktur** → her çalıştırmada yeni kopya:

| Aranan | Bulunan |
|---|---|
| `tasklist` | 0 |
| `findstr` | 0 |
| PID kontrolü | 0 |
| `mutex` / kilit | 0 |

### `start /B` tuzağı

```bat
start "..." /B "%PY%" -u main.py --headless
```

`/B` **yeni pencere açmaz**, aynı konsola bağlanır. Sonuç: konsol
penceresi kapanınca **her iki süreç de kapanır.** Arayüz penceresini
kapatmakla konsolu kapatmak aynı şey değildir.

## Düzeltme ölçüsü

Koruma ekledikten sonra **doğrula**:

| Kontrol | Beklenen |
|---|---|
| `start` sayısı × çalıştırma | her zaman **1** |
| aynı argümanlı süreç sayısı | **1** |
| konsol kapanınca arka plan | **yaşamaya devam** (taşınabilir ayrı konsola geçerse) |

## El yapımı tuzaklar

| Tuzak | Belirti | Çözüm |
|---|---|---|
| Alıntılama kaçması | `SyntaxError: unterminated string` | Betik dosyası yaz, `-c` ile uğraşma |
| `Get-Process` | Arka plan süreçleri görünmez | `Win32_Process` |
| `/Date(123)` biçimi | Tarih okunamaz | `ConvertTo-Json` sonra ayrıştır |
| `ConvertTo-Json` tek nesne | `dict` gelir `list` değil | `isinstance` kontrolü |

## Preexisting

- `arkaplan-bagimsizlik.py` (NEZHA) — arayüz kapanınca arka plan yaşar mı
- `olcum-guvenligi` — ölçüm aracı kendini doğrula
