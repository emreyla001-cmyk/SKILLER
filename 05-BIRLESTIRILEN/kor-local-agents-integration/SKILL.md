---
name: kor-local-agents-integration
description: 'OpenCode, DeepAI, Qoder entegrasyonu için Hermes ayarları.'
version: 1.0.0
author: Hermes Agent
license: MIT
tags: [integration, mcp, openai-gateway, setup]
metadata:
  hermes:
    tags: [hermes, mcp, gateway, integration]
    related_skills: [hermes-agent]
---

# KOR Local Agents Integration

## When to Use
Bu skill, OpenCode, DeepAI, Qoder gibi yerel AI araçlarını Hermes ile entegre etmek istediğinizde kullanılır.

## Kurulum adımları

1. **MCP sunucularını etkinleştir**
   - `hermes mcp list` ile mevcut MCP'leri kontrol et
   - her mcp için status = enabled olmalı

2. **OpenCode ↔ Hermes bağlantısı**
   - OpenCode'un MCP sunucusunu hermes'e ekle:
```yaml
mcp_servers:
  opencode-acp:
    command: opencode
    args: [acp]
    enabled: true
```

3. **Hermes'de OpenCode sağlayıcısını ayarla**
   - model.aliases örnekleri:
```yaml
model:
  aliases:
    fav: opencode-go/kimi-k3
    sonnet: opencode-go/claude-sonnet-5-5
```

## API anahtarları

| Provider | Anahtar değişkeni | Not |
|-----------|-------|--------|
| omniroute | OPENROUTER_API_KEY | 9Router üzerinden ücretsiz proxy |
| freellmapi | FREELLMAPI_API_KEY | Yedek provider |

## Sorunlar ve çözümler

- **Qoder CLI zaman aşımı**: 9Router kuyruğunda 503 hatası, openai yok
- **DeepAI 401 hatası**: Anahtar formatı `deepai-` ön eki gerektiriyor

## Referanslar
- `references/api-status.md` - API durumu tablosu