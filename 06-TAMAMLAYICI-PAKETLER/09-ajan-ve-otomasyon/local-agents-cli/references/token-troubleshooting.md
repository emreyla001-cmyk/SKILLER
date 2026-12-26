# DeepAI Token & Authentication Troubleshooting

## Common Errors

### 401 Unauthorized
**Cause:** Token missing, expired, or format incorrect
**Solution:**
- Verify `MCP_DEEPAI_CODE_API_KEY` in `.env` (358 chars, `eyJ2Ij...` prefix)
- Restart Hermes gateway after `.env` changes
- **DO NOT use shell environment variable - it overrides `.env`**

### 406 Not Acceptable
**Cause:** Token format rejected by server
**Solution:**
- Use DeepAI Code desktop app's "MCP Access" → "Copy Access Token"
- NOT `deepai.org` web API keys (`deepai-xxx` format)
- Token must be valid JWT

## Token Location

| Environment | Token Source | Format |
|-------------|--------------|--------|
| `.env` file | DeepAI Code app settings | 358 chars, JWT (`eyJ2Ij...`) |
| Shell env | `MCP_DEEPAI_CODE_API_KEY` | Overrides `.env` - avoid |

## DeepAI Token Acquisition

1. Open DeepAI Code desktop app
2. Go to Settings → MCP Access
3. Click "Copy Access Token"
4. Paste into `C:\Users\EMRE\AppData\Local\hermes\.env`
5. **DO NOT** set `MCP_DEEPAI_CODE_API_KEY` in shell environment
6. Restart Hermes gateway

## Fallback Providers

When DeepAI is unavailable:
- **9Router** (`provider: custom:omniroute`, `default: free`) - DeepSeek, Qwen, GLM models
- **Freellmapi** - Various free models
- **Ollama** - Local model inference