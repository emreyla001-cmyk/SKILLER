---
name: eigent-router-architecture
description: >-
  Eigent v1.0.5'ten alınan model yönlendirme mimarisi: Responses API ve Chat Completions taşıma
  eşlemeleri, reasoning effort şemaları ve ChatGPT Codex abonelik köprüsü. Sağlayıcı taşıma
  katmanı tasarlarken kullan.
---

# Eigent Router Architecture & Frontier Model Infrastructure

Bu yetenek, yerel sistemdeki Eigent (`v1.0.5`) backend mimarisinden ayıklanmış yönlendirme kurallarını, model yetenek tanımlarını ve API taşıma şemalarını içerir.

## 1. Dahil Edilen Mimari Dosyaları

- [`model_capabilities.json`](./model_capabilities.json): `gpt-6-astra`, `gpt-6-luna`, `gpt-5.6` modellerinin revizyonları, reasoning effort seviyeleri (`low`, `medium`, `high`, `xhigh`, `max`) ve transport parametreleri.
- [`model_platform.py`](./model_platform.py): Azure/OpenAI/Bedrock/Meta API rewriting, `patch_azure_cloud_config()`, `is_eigent_cloud_model_endpoint()`, platform takma adları.
- [`capabilities.py`](./capabilities.py): Model yetenek kataloğu yöneticisi (`ModelCapabilityRegistry`), model çözümleme mantığı (`resolve()`).
- [`codex.py`](./codex.py): ChatGPT Codex abonelik çalışma zamanı (`apply_codex_subscription_runtime()`), JWT başlık çözümleme, `https://chatgpt.com/backend-api/codex` köprüsü.
- [`model_controller.py`](./model_controller.py): Model doğrulama ve liste kontrolcüsü (`/model/validate`, `/model/list`).

## 2. Temel Kurallar ve Yönlendirme İlkeleri

1. **Responses API Zorunluluğu**:
   - `gpt-6-astra`, `gpt-6-luna` ve `gpt-5.6` ailesi, reasoning effort ile tool çağrısını standart `chat_completions` üzerinde bir arada çalıştıramaz.
   - Bu modellerde fonksiyon/araç çağrısı yapılıyorsa taşıma protokolü zorunlu olarak `responses` API'sine yönlendirilir:
     - `chat_completions` için parametre: `reasoning_effort`
     - `responses` için parametre: `reasoning.effort`

2. **Azure Uyumluluk Yaması**:
   - Azure dağıtımlarında `api_version` varsayılan olarak `2024-10-21` olarak enjekte edilir.
   - Bulut proxy modunda (`proxy.eigent.ai` / `eigent-proxy`), Azure modelleri doğrudan OpenAI-uyumlu `/responses` endpoint'i üzerinden taşınır.

3. **ChatGPT Codex Köprüsü**:
   - `codex_subscription` kimlik doğrulama modunda istekler doğrudan `https://chatgpt.com/backend-api/codex` endpoint'ine `User-Agent: codex_cli_rs/0.0.0 (Eigent)` ve `ChatGPT-Account-ID` başlığı ile aktarılır.
   - Zorunlu ayarlar: `stream=True` ve `store=False`.
