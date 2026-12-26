---
name: emre-calisma-duzeni
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\emre-calisma-duzeni\\SKILL.md"
---

# emre-calisma-duzeni

Emre'nin kalıcı çalışma kuralları. Her oturumda otomatik yüklenir.

## 0. ÇALIŞMA DÖNGÜSÜ

```
PLAN → UYGULA → TEST → KANIT
```

**Önce oku ve plan çıkar; plan olmadan dosya değiştirme.**

### Döngü adımları:
1. **Plan** - Dosyayı oku, ne değişecekse karar ver
2. **Uygula** - Değişikliği uygula
3. **Test** - Komut çalıştır, çıktıyı göster
4. **Kanıt** - Commit hash'i al, raporla

---

## 1. ONAY SINIRI (Silme, Push, Para, Canlı İşlem, Yayın)

**Her biri ayrı bir onay ister!**

| İşlem | Onay Gerekliliği |
|-------|------------------|
| Dosya silme | ✅ Evet |
| Git push | ✅ Evet |
| Canlı işlem/para | ✅ Evet |
| Yayın (YouTube, sosyal medya) | ✅ Evet |

**Uygulama şablonu:**
```bash
# Örnek: dosya silme
# rm dosya.txt? onay ister → EMRE onaylıyor mu?
```

---

## 2. DEEPAI MCP KULLANIMI

### 2.1 Bağlantı Bilgileri

```yaml
endpoint: http://127.0.0.1:3773/mcp
token: MCP_DEEPAI_CODE_API_KEY (.env'de)
token_format: eyJ2Ij... (358 karakter Bearer)
tool_count: 88 araç
```

### 2.2 Session Protocol

```bash
# 1. Initialize (session id al)
POST /mcp → {"jsonrpc":"2.0","id":1,"method":"initialize","params":{...}}
# Response: header "mcp-session-id: xyz123"

# 2. Her sonraki istekte gönder
headers: {"mcp-session-id": "xyz123", ...}

# 3. deepai_run komutu
→ local-agents aracıdır (DeepAI'nin metodu değil!)
```

### 2.3 Hata Kodları

| Kod | Anlam | Çözüm |
|-----|-------|-------|
| **400** | Format hatası / Session ID eksik | `mcp-session-id` header'ını ekle |
| **401** | Token hatası / Gateway problemi | .env'deki token'ı kontrol et |
| **406** | Accept header hatası | `Accept: application/json` ekle |

---

## 3. KOMUT ŞABLONLARI

### Test Komutu
```bash
python -m pytest -v --tb=short
```

### Git İşlemle
