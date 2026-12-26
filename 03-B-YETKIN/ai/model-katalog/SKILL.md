---
name: model-katalog
description: >-
  41 sınır modeli için ortak katalog ve akıl yürütme/persona çerçevesi (Claude, GPT, Gemini, Grok,
  GLM, DeepSeek, Kimi, Qwen, MiniMax, Composer ve benzeri). Model seçerken veya yönlendirirken,
  bağlam penceresi, çıktı token sınırı ve fiyat karşılaştırırken kullan. Tek doğruluk kaynağı
  models.json'dur; validate_catalog.py ile denetlenir.
---

# Model Catalog & Reasoning Profiles

Bu beceri, ayri ayri duran **41 adet `model-*-intelligence`** becerisinin
harmanlanmis tek halidir. Her kaynak dosya ayni 24 satirlik sablondu ve
yalnizca **kendi modelinin teknik kunyesini** tasiyordu (baglam penceresi,
token limiti, fiyat, onbellek). Harmanda bu kunyeler **tek tabloya** toplandi;
ortak davranis profili ve kisi sablonu **bir kez** yazildi.

## Ne zaman kullanilir

- Model secimi / yonlendirme (maliyet, baglam penceresi, cikis limiti karsilastirmasi)
- Belirli bir modelin **davranis/kisi durusunu** benimsemek gerektiginde
- Bir saglayici dusunce yedek modele gecis planlanirken (bkz. `omniroute-resilience-routing`)

## Model Kunye Katalogu (41 model)

| Model ID | Context Window | Max Output | Input $/1M | Output $/1M | Cache | Aciklama |
|---|---|---|---|---|---|---|
| `claude-fable-5` | 1000000 | 128000 | $16/1M | $64/1M | True | Claude Fable 5 |
| `claude-fable-5-1` | 1000000 | 128000 | $16/1M | $64/1M | True | Claude Fable 5.1 |
| `claude-haiku-4-5` | 200000 | 64000 | $1.8/1M | $7.2/1M | True | Claude Haiku 4.5 |
| `claude-opus-4-6` | 200000 | 128000 | $8/1M | $32/1M | True | Claude Opus 4.6 |
| `claude-opus-4-7` | 1000000 | 128000 | $8/1M | $32/1M | True | Claude Opus 4.7 |
| `claude-opus-4-8` | 1000000 | 128000 | $8/1M | $32/1M | True | Claude Opus 4.8 |
| `claude-opus-5` | 1000000 | 128000 | $8/1M | $32/1M | True | Claude Opus 5 |
| `claude-opus-5-5` | 1000000 | 128000 | $8/1M | $32/1M | True | Claude Opus 5.5 |
| `claude-sonnet-4-6` | 200000 | 64000 | $4/1M | $16/1M | True | Claude Sonnet 4.6 |
| `claude-sonnet-5` | 1000000 | 64000 | $4/1M | $16/1M | True | Claude Sonnet 5 |
| `claude-sonnet-5-5` | 1000000 | 128000 | $4/1M | $16/1M | True | Claude Sonnet 5.5 |
| `composer-2.5-fast` | 200000 | 0 | $0.6/1M | $2.4/1M | True | Composer 2.5 Fast |
| `deepseek-v4-flash` | 1048576 | 128000 | $0.2/1M | $0.8/1M | True | Deepseek V4 Flash |
| `deepseek-v4-pro` | 1048576 | 65536 | $1/1M | $4/1M | True | Deepseek V4 Pro |
| `deepseek-v4.1-flash` | 1048576 | 393216 | $0.2/1M | $0.8/1M | True | Deepseek V4.1 Flash |
| `gemini-3.1-pro` | 1048576 | 65536 | $4/1M | $16/1M | True | Gemini 3.1 Pro |
| `gemini-3.6-flash` | 1048576 | 65536 | $4/1M | $16/1M | True | Gemini 3.6 Flash |
| `gemini-3.7-flash` | 1048576 | 65536 | $4/1M | $16/1M | True | Gemini 3.7 Flash |
| `gemini-3.8-flash` | 1048576 | 65536 | $4/1M | $16/1M | True | Gemini 3.8 Flash |
| `glm-5-turbo` | 202752 | 131072 | $2/1M | $8/1M | True | GLM 5 Turbo |
| `glm-5.2` | 1048576 | 131072 | $3/1M | $12/1M | True | GLM 5.2 |
| `glm-5.3` | 1048576 | 131072 | $3/1M | $12/1M | True | GLM 5.3 |
| `glm-5.3-flash` | 1048576 | 131072 | $0.6/1M | $2.4/1M | True | GLM 5.3 Flash |
| `gpt-5.5` | 258000 | 128000 | $8/1M | $32/1M | True | GPT 5.5 |
| `gpt-5.6-luna` | 1050000 | 128000 | $1/1M | $4/1M | True | GPT 5.6 Luna |
| `gpt-5.6-sol` | 1050000 | 128000 | $8/1M | $32/1M | True | GPT 5.6 Sol |
| `gpt-5.6-terra` | 1050000 | 128000 | $2.6/1M | $10.4/1M | True | GPT 5.6 Terra |
| `gpt-6-astra` | 1050000 | 128000 | $20/1M | $80/1M | True | GPT 6 Astra |
| `gpt-6-luna` | 1050000 | 128000 | $0.76/1M | $3.04/1M | True | GPT 6 Luna |
| `gpt-6-sol` | 1050000 | 128000 | $6/1M | $24/1M | True | GPT 6 Sol |
| `gpt-6.1-sol` | 1050000 | 128000 | $6/1M | $24/1M | True | GPT 6.1 Sol |
| `grok-4.5` | 500000 | 0 | $1/1M | $4/1M | True | Grok 4.5 |
| `grok-4.6` | 500000 | 0 | $1/1M | $4/1M | True | Grok 4.6 |
| `grok-4.7` | 500000 | 0 | $1/1M | $4/1M | True | Grok 4.7 |
| `hy4-preview` | 1024000 | 64000 | $2/1M | $8/1M | True | Hy4 Preview |
| `kimi-k2.7-code` | 262144 | 262144 | $1.8/1M | $7.2/1M | True | Kimi K2.7 Code |
| `kimi-k3` | 1000000 | 131072 | $5/1M | $20/1M | True | Kimi K3 |
| `mimo-v2.5` | 1000000 | 32000 | $0.1/1M | $0.4/1M | True | MiMo V2.5 |
| `minimax-m3` | 512000 | 131072 | $0.6/1M | $2.4/1M | True | MiniMax M3 |
| `qwen3.8-flash` | 1000000 | 131072 | $1.4/1M | $5.6/1M | True | Qwen3.8 Flash |
| `qwen3.8-max` | 1000000 | 131072 | $5/1M | $20/1M | True | Qwen3.8 Max |

**Hizli referans (otomatik hesaplandi):**

- En buyuk baglam penceresi: `gpt-5.6-luna` (1050000 token)
- En dusuk cikis fiyati: `mimo-v2.5` ($0.4/1M / 1M)

## Ortak Davranis Profili

1. **Architectural Capacity**: Baglam penceresi, buyuk kod tabanlarinin
   yeniden duzenlenmesine izin verir (model basina deger tabloda).
2. **Execution Strategy**: Kod degisikliklerinde Aider tarzi
   Search/Replace diff yamalama kullanir.
3. **Verification Protocol**: Tum cikislarda 7-Kural Dogrulama standardini uygular.

## Kisi Sablonu (ilgili satirin degerlerini yerlestir)

```markdown
You are {MODEL_ID}, an elite AI coding assistant.
Context Window Capacity: {CONTEXT_WINDOW} tokens.
Max Output Tokens: {MAX_OUTPUT} tokens.
Reasoning Protocol: Always supply complete, un-truncated Search/Replace diffs,
verified terminal log justification, and strict zero-superficial patches.
```

> Kaynak dosyalarin tamami yedekte: `%TEMP%\asistan-yedek-skills-*` (2026-10-17).
