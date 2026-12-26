---
name: obsidian-memory-sync
description: "Obsidian vault'dan en önemli bilgileri Hermes memory'sine senkronize eder."
version: 1.0.0
author: Hermes Agent
tags: [memory, obsidian, sync, workflow]
---

# Obsidian Memory Sync

Bu skill, Obsidian vault'undaki kritik bilgileri Hermes memory'sine otomatik olarak ekler.

## Kullanım

```bash
hermes -z "obsidian_run ile kutuphane.md oku"
```

Veya oturum başında otomatik çalıştır:

```bash
hermes -z "obsidian_run ile kutuphane-sync yap"
```

## Senkronize Edilen Bilgiler

1. **Kullanıcı Profili** - isim, ilgi alanları, iletişim tarzı
2. **Araç Ayarları** - provider ve servis ayarları (şifre/token yazılmaz)
3. **Korunacak Projeler** - aktif proje listesi
4. **Geçmiş Kararlar** - son kararlar ve sonuçlar

## Konfigürasyon

`scripts/config.json`:
```json
{
  "vault_path": "C:/Users/EMRE/AI/beyin",
  "memory_categories": ["user", "config", "projects", "decisions"]
}
```

## Otomatik Başlangıç

Hermes'in `config.yaml`'ına ekle:
```yaml
skills:
  creation_nudge_interval: 0  # otomatik senkronize için devre dışı
```

Veya cron job olarak:
```bash
# Her gün sabah 08:00'de senkronize et
hermes schedule add "obsidian_run ile kutuphane-sync yap" "0 8 * * *"
```

## Çalışma Mantığı

1. Belirtilen dosyayı okur
2. İlgili başlıkları (##) ayrıştırır
3. Memory'e kısa özet ekler
4. Uzun detayları işaretler (okuma referansı)