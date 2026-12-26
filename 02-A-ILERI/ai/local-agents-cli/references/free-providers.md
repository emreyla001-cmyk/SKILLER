# Free Provider Selection Guide

## Decision Flow: Which Free Provider to Use

```
Need AI response ──► API key available? ──YES──► Use provider directly
                         │
                         NO
                         ▼
              Local CLI installed? ──YES──► Test local tool
                         │
                         NO
                         ▼
               Freemium gateway? ──Quota OK? ──YES──► Use freemium
                         │
                         NO
                         ▼
                        Fall back to 9router
```

## 9router Gateway (Local AI Proxy)

### Available Endpoints
| Endpoint | Purpose | Auth | Notes |
|----------|---------|------|-------|
| `http://localhost:20128/v1/chat/completions` | Chat completions | API key required | Works with OpenAI format |
| `http://localhost:20128/models` | List available models | None | May return HTML if web UI active |

### Common Models on 9router
- `deepseek` - DeepSeek models (free tier)
- `qwen` - Qwen models
- `glm` - GLM models

### Authentication
- Check `/c/Users/EMRE/.omniroute/` or port 20128 web UI for credentials
- API key typically stored in environment: `OMNIROUTE_API_KEY`

## DeepAI Free Tier

### Free Models (API available)
| Model | Limits | Endpoint |
|-------|--------|----------|
| `deepai/deepseek-v4.1-flash` | 5M tokens/month | Requires MCP_DEEPAI_CODE_API_KEY |
| `deepai/qwen-3.8-flash` | Shared quota | DeepAI Code MCP |
| `deepai/glm-5.3-flash` | Available | DeepAI Code MCP |

### MCP Server Requirements
1. DeepAI Code desktop app running
2. `pi` CLI: `npm install -g @earendil-works/pi-coding-agent`
3. `MCP_DEEPAI_CODE_API_KEY` in `.env`

## Freellmapi Fallback

**Correct endpoint format**:
```bash
curl -X POST https://freellm.ai/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_KEY" \
  -d '{"model": "auto", "messages": [...]}'
```

## Ollama (Local Installation)

### Quick Start
```bash
winget install Ollama.Ollama
ollama pull qwen2.5:7b
```

### API Access
```bash
curl -X POST http://localhost:11434/api/chat \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen2.5:7b", "messages": [{"role": "user", "content": "OK"}]}'
```

## Provider Selection Script

```python
def test_provider(endpoint, api_key=None):
    import subprocess
    headers = ["-H", "Content-Type: application/json"]
    if api_key:
        headers.extend(["-H", f"Authorization: Bearer {api_key}"])
    cmd = ["curl", "-s", "-X", "POST", endpoint] + headers + ["-d", '{"model":"deepseek","messages":[{"role":"user","content":"OK"}]}']
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
    return result.returncode == 0 and "OK" in result.stdout
```