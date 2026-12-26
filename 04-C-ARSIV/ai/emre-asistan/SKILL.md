---
name: emre-asistan
description: "Emre'nin kişisel alt ajan sistemi. Orkestratör + 4 profil."
version: 1.0.0
author: Emre via Hermes
tags: [orchestrator, agent, system, workflow]
---

# 🎯 EMRE'NİN ALT AYAN SİSTEMİ

## 0. SİSTEMİN YAPISı

```
Kullanıcı → emre-asistan (default) → Profil Seçimi → İş
```

## 1. MAVLUL PROFİLLER

| Profil | İş | Skill |
|--------|-----|-------|
| **kodcu** | Kod yaz, test et, git | write_file, patch, shell |
| **araştır** | Web araştırma, veri toplama | web_search, web_extract |
| **rapor** | Rapor yaz, özetle, görsel | humanizer, document-to-action-items |
| **zaman** | Sabah/kapanış kontrol, cron | cron, todo_list, shell |

## 2. KULLANIM ŞABLONLARI

### Kodcu profiline görev verme:
```
/handoff kodcu Bu dosyayı iyileştir ve test et.
```

### Araştır yap:
```
/armet-araştır "Son AI trendleri"
```

### Rapor oluştur:
```
/armet-rapor "KOR test sonuçlarından özet çıkar"
```

### Zaman kontrolü:
```
/armet-zaman sabah-raporu
```

## 3. ORKESTRATÖR KURALLARI

```markdown
1. İsteği oku
2. İş türünü belirle
3. Uygun profili seç
4. İşi onayla (gerekirse)
5. Sonucu raporla
```

## 4. HATA YÖNLENDİRME

- **Eksik bilgi** → sor
- **Yetersiz model** → Claude/Codex'e yönlendir
- **Canlı işlem** → onay ister

## 5. KOMUT ÖRNEKLERİ

```bash
# Tüm profilleri listele
/emre-asistan list

# Kodcu'ya iş devri
/emre-asistan devret kodcu "test_fix.py"

# Araştır
/emre-asistan araştır "GitHub Copilot özellikleri"

# Rapor
/emre-asistan rapor "AI trendleri özeti"

# Zaman
/emre-asistan zaman sabah
```