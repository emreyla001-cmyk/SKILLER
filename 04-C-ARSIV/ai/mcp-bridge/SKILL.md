---
name: mcp-bridge
description: "MCP Bridge: ChatGPT ↔ Hermes ↔ Otopilot integration"
version: 1.0.0
author: Emre
license: MIT
platforms: [windows, linux]
---

# MCP Bridge

ChatGPT'nin Hermes'i çağırarak Otopilot görev motorunu kullanmasını sağlayan Streamable HTTP MCP sunucusu.

## Dosya Yapısı

```
integrations/mcp-bridge/
├── package.json     # NPM paket yapılandırması
├── server.mjs       # Streamable HTTP MCP sunucusu
├── client.mjs       # Hermes istemcisi wrapper'ı
├── security.mjs     # Path traversal, injection korumaları
└── tests/
    ├── server.test.mjs
    ├── client.test.mjs
    └── security.test.mjs
```

## Kullanım

```bash
# Başlat
npm install
node server.mjs

# MCP istemcisiyle test et
curl -X POST http://localhost:8765/rpc \
  -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"send_task","arguments":{"prompt":"test"}}}'
```

## MCP Araçları

| Tool | Açıklama | Parametreler |
|------|----------|-------------|
| `send_task` | Hermes'e görev gönderir | `prompt: string` (gerekli) |
| `get_task_status` | Görev durumunu sorgular | `task_id: string` (gerekli) |
| `get_task_result` | Görev çıktısını alır | `task_id: string` (gerekli) |
| `list_skills` | Mevcut skill'leri listeler | - |
| `cancel_task` | Görevi iptal eder | `task_id: string` (gerekli) |

## Hermes Entegrasyonu

Hermes CLI: `hermes -z "PROMPT"`

**Önemli:** Client.mjs dosyasında `spawn('hermes', ['-z', prompt])` kullanılır. Argümanlar dizi olarak geçir, shell açma.

## Güvenlik

- Path traversal koruması: `../` ve `~` karakterlerini reddet
- Shell injection koruması: argümanlar dizi olarak, shell yok
- Yetkisiz erişim: localhost dışına çıkma
- Zaman aşımı: 5 dakikalık timeout

## Referanslar

- `references/mcp-protocol.md` — Streamable HTTP protokol detayları
- `references/skill-integration.md` — Mevcut skill'lerle entegrasyon