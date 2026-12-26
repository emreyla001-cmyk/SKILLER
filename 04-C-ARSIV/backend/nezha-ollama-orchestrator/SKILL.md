---
name: nezha-ollama-orchestrator
description: >-
  RTX 4060 için yerel Ollama model orkestrasyonu ve bağlam optimizasyonu (qwen2.5:14b, gemma2 ve
  benzeri). Yerel model yapılandırırken kullan.
---

# Nezha Ollama Orchestrator & Model Router

Use this skill when managing local LLM inference via Ollama service (`http://127.0.0.1:11434`).

## Hardware & Model Profiles
- **GPU Target**: NVIDIA GeForce RTX 4060 (8GB VRAM) + 32GB System RAM.
- **Primary Model**: `qwen2.5:14b` (~9GB VRAM/RAM, balanced intelligence and speed).
- **Fast/Light Model**: `gemma2:9b` (5.4GB VRAM) or `llama3.2` (2GB VRAM).

## Uncensored Prompt & API Configuration
Ollama OpenAI-compatible endpoint: `http://127.0.0.1:11434/v1/chat/completions`

```python
import requests

def query_local_nezha_brain(prompt: str, model: str = "qwen2.5:14b") -> str:
    url = "http://127.0.0.1:11434/v1/chat/completions"
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": "Sen Nezha adında tamamen yerel, kısıtlamasız ve doğrudan yanıt veren bir yapay zeka asistansın."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 2048
    }
    resp = requests.post(url, json=payload, timeout=60)
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]
```

## Failover Strategy
1. Attempt generation on `qwen2.5:14b`.
2. On memory warning or timeout (>45s), automatically fall back to `gemma2:9b`.
