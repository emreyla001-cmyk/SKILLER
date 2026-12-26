---
name: local-agents-cli
description: Use opencode, perch, qoder, deepai CLI tools via MCP. v1.0 | Birleştirilen tetikleyici: OpenCode, DeepAI, Qoder entegrasyonu için Hermes ayarları.
version: 1.1.0  # Updated for tool access troubleshooting, DeepAI 401/406 fixes, 9Router fallback
author: Hermes Agent
license: MIT
platforms: [windows, macos, linux]
metadata:
  hermes:
    tags: [MCP, CLI, opencode, perch, qoder, deepai, agent-bridge, tool-access]
    related_skills: [claude-code, codex]
---

# Local Agents CLI Bridge — Hermes Integration Guide

Connect local AI coding agent command-line tools to Hermes via the MCP Agent CLI Bridge (`agent_cli_bridge.py`).

## Overview

The bridge exposes four tools:

| Tool | Description |
|------|-------------|
| `opencode_run` | Run prompts through OpenCode CLI |
| `perch_run` | Run prompts through Perch CLI |
| `qoder_run` | Run prompts through Qoder CLI |
| `deepai_run` | Run prompts through DeepAI Code (requires MCP server running) |

## Prerequisites

- **Python 3.8+** for the bridge script
- **Node.js** for CLI tools
- All CLIs must be on PATH

### CLI Installation

```bash
# OpenCode
npm install -g opencode

# Perch
npm install -g perch

# Qoder
npm install -g qoder

# DeepAI Code
# Download from https://deepai.org/code (desktop app)
# pi CLI for headless automation:
npm install -g @earendil-works/pi-coding-agent
```

## MCP Server Connection

The bridge runs as a stdio MCP server. Hermes auto-discovers it at:

```
C:\Users\EMRE\AppData\Local\hermes\mcp\agent_cli_bridge.py
```

## Tool Usage Patterns

### opencode_run

**Pitfall:** opencode v2.x runs in TUI mode by default, outputting ANSI escape codes and box drawing characters that cause encoding errors on Windows. The bridge strips ANSI codes and extracts clean text output.

**Usage:**
```json
{"name": "opencode_run", "arguments": {"prompt": "Analyze auth.py for vulnerabilities"}}
```

**Flags used:** `--print-logs` (redirects TUI noise to stderr), `--` to separate flags from prompt, `--run --auto` for non-interactive execution.

### perch_run

Clean JSON output. Use `--json` flag automatically.

**Usage:**
```json
{"name": "perch_run", "arguments": {"prompt": "Write a test for the login function", "cwd": "/project/test"}}
```

### qoder_run

**Pitfall:** Uses `-p` (print) mode with `--permission-mode dont_ask` and `--no-session-persistence` to avoid interactive prompts and session file writes. Default 60s timeout may be too short for complex tasks.

**Usage:**
```json
{"name": "qoder_run", "arguments": {"prompt": "Debug this error", "timeout": 120}}
```

### deepai_run

**Requirements:**
1. DeepAI Code desktop app running in background (port 3773)
2. `pi` CLI installed (`npm install -g @earendil-works/pi-coding-agent`)
3. `MCP_DEEPAI_CODE_API_KEY` in `.env` or environment

**Usage:**
```json
{"name": "deepai_run", "arguments": {"prompt": "Implement a REST API", "model": "deepai/deepseek-v4.1-flash"}}
```

## Environment Variables

| Variable | Purpose | Required |
|----------|---------|----------|
| `MCP_DEEPAI_CODE_API_KEY` | DeepAI MCP authentication | For deepai_run only |

## Output Processing

The bridge applies tool-specific output parsing:

- **opencode**: Strips ANSI codes, removes box drawing characters, extracts assistant response
- **perch**: Parses JSON, extracts `assistantText` field
- **qoder**: Returns raw output (may be truncated at 60s)
- **deepai**: Calls MCP server, extracts assistant message from thread

## Troubleshooting

### opencode encoding errors
- Bridge handles ANSI stripping; update bridge if errors persist
- Check terminal encoding with `chcp` (should be 65001 for UTF-8)

### Qoder timeouts
- Increase timeout: `"timeout": 120`
- Qoder may be stuck in interactive mode; check if `qodercli -p` works

### DeepAI no credential / 401 Unauthorized
- Verify DeepAI Code app is running on port 3773: `curl http://127.0.0.1:3773/health`
- Check `.env` has `MCP_DEEPAI_CODE_API_KEY` (358 characters, starts with `eyJ2Ij`)
- **CRITICAL:** Environment variable `MCP_DEEPAI_CODE_API_KEY` in shell must NOT be empty - it overrides `.env`
- Restart Hermes gateway after changing `.env`: `hermes restart` or kill/restart the gateway process

### DeepAI 406 Not Acceptable / Format errors
- Token must be valid JWT (358 chars, `eyJ2Ij...` prefix)
- **Pitfall:** `deepai.org` web API keys (`deepai-xxx` format) do NOT work for MCP endpoint - use MCP Access Token from DeepAI Code app settings
- Use DeepAI Code desktop app's "MCP Access" / "API Token" section, NOT the web dashboard

### DeepAI provider constraint: pi CLI not found
- Install: `npm install -g @earendil-works/pi-coding-agent`
- Restart DeepAI Code app after installation
- Verify: `pi --version` returns version

### 400 Bad Request (session_id missing)
**Cause:** Manual HTTP requests to DeepAI MCP endpoint require `mcp-session-id` header after `initialize` call
**Solution:**
1. Call `initialize` first: `{"jsonrpc": "2.0", "method": "initialize", "params": {...}}`
2. Extract `mcp-session-id` from response headers
3. Include header in all subsequent calls: `"mcp-session-id": "<session-id>"`
4. Hermes handles this automatically; manual tests must include session ID

**Pitfall:** tools/list and deepai_run return 400 without session_id after initialize succeeds. The session ID is valid for the lifetime of the MCP connection.

## References

- [OpenCode CLI Docs](https://opencode.ai/docs/cli)
- [Perch CLI Docs](https://perch.ai/docs/cli)
- [Qoder CLI Docs](https://qoder.com/docs/cli)
- [DeepAI Code Docs](https://deepai.org/code/docs)
- [Free Providers Reference](references/free-providers.md) - Guide to selecting free AI providers (9router, DeepAI, Freellmapi, Ollama)
- [Token Troubleshooting](references/token-troubleshooting.md) - DeepAI token errors, 401/406 fixes, provider fallback options

## Birleştirilen kaynak: `kor-local-agents-integration`
> Önceki B/C becerisinden korunan benzersiz talimatlar ve tetikleyiciler.

# KOR Local Agents Integration
## When to Use
Bu skill, OpenCode, DeepAI, Qoder gibi yerel AI araçlarını Hermes ile entegre etmek istediğinizde kullanılır.
## Kurulum adımları
1. **MCP sunucularını etkinleştir**
- `hermes mcp list` ile mevcut MCP'leri kontrol et
- her mcp için status = enabled olmalı
2. **OpenCode ↔ Hermes bağlantısı**
- OpenCode'un MCP sunucusunu hermes'e ekle:
mcp_servers:
opencode-acp:
command: opencode
enabled: true
3. **Hermes'de OpenCode sağlayıcısını ayarla**
- model.aliases örnekleri:
fav: opencode-go/kimi-k3
sonnet: opencode-go/claude-sonnet-5-5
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
