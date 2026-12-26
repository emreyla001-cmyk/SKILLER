---
name: hermes-config-help
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\hermes-config-help\\SKILL.md"
---

# Hermes Configuration Help

When Hermes fails to connect to an API or model, check:
1. API key format (many providers require specific prefixes)
2. Environment variable name matches exactly
3. Token is active and not expired

## API Key Formats & Troubleshooting

### DeepAI Token Format
- **Correct format:** 358 karakter JSON Web Token (eyJ2Ij... prefix)
- **Location:** `C:\Users\EMRE\AppData\Local\hermes\.env`
- **Env variable:** `MCP_DEEPAI_CODE_API_KEY`
- **Verification:** `$v=(Get-Content "$env:LOCALAPPDATA\hermes\.env" | Where-Object {$_ -like 'MCP_DEEPAI_CODE_API_KEY=*'}) | Write-Host "length=$($v.Length) prefix=$($v.Substring(0,6))"`
- **Expected result:** `length=358 prefix=eyJ2Ij`
- **NOT valid:** `deepai-xxx` format (web API key, not MCP token)

### Common Provider Status (Current)
|| Provider | Active? | Notes |
||----------|---------|-------|
|| omniroute | ✅ | Free mode active, routes to DeepSeek via 9Router |
|| freellmapi | ✅ | Auto mode active, local proxy |
|| DeepAI | ✅ | 358 karakter JWT token (eyJ2Ij...) |
|| OpenRouter | ⚠️ | API key available but payment required |

## Quick Test Commands

```bash
# Test DeepAI MCP HTTP endpoint
curl -s -X POST http://127.0.0.1:3773/mcp \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "test", "version": "1.0"}}}'

# Test with deepai_run tool
hermes -z "deepai_run aracını kullanarak 'test' görevini çalıştır."

# Check Hermes model config
hermes model

# Health check
hermes doctor

# Test DeepAI MCP connection
hermes mcp test deepai-code
```

## S
