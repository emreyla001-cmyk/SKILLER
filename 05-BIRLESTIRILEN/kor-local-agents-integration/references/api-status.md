# KOR API Durumu Tablosu

## Aktif ücretsiz sağlayıcılar

| Sağlayıcı | Durum | Notlar |
|-----------|-------|--------|
| omniroute | ✅ Aktif | 9Router üzerinden ücretsiz proxy, DeepSeek v4.1-flash aktif |
| freellmapi | ✅ Aktif | Yedek provider, `auto` mode |

## Sorunlu/yetkin olmayan sağlayıcılar

| Sağlayıcı | Sorun | Çözüm önerisi |
|-----------|-------|-------------|
| Qoder CLI | Zaman aşımı (60s) | 9Router kuyruğunda 503 hatası, openai yok |
| DeepAI MCP | 401 hatalı kimlik | API key formatı `deepai-` ön eki gerektiriyor |
| OpenRouter | Yapılandırılmamış | Cerebras/OpenRouter kota/tamamlandı |

## Önerilen akış

1. **Öncelik**: omniroute → freellmapi (her ikisi de çalışıyor)
2. **Alternatif**: DeepAI hesabı aç, doğru formattaki anahtar ekle
3. **Uzun vadeli**: OpenCode Go hesabı aç, OPENCODE_GO_API_KEY ekle