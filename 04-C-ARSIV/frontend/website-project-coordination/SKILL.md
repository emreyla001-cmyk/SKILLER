---
name: website-project-coordination
description: "Web sitesi projesinde Nyxen'in orkestrasyon/koordinasyon rolü."
version: 1.0.0
metadata:
  hermes:
    tags: [web, coordination, orchestration, role]
---

# Nyxen — Web Sitesi Projesinde Orkestrasyon Rolü

## Görev
Görev dağıtma, ilerleme takibi, blokları çözme, entegrasyon, nihai rapor.

## Kullanılacak Beceriler
- bot-workflow — bot koordinasyon protokolü
- autonomous-ai-agents/hermes-agent — profil/agent yönetimi
- devops/sdlc-review — Kanban handoff doğrulama
- productivity/meeting-action-items — karar/task çıkarma
- productivity/weekly-review-planning — planlama
- productivity/document-to-action-items — spec → task
- software-development/github — repo/PR
- integration/kor-local-agents-integration — yerel agent entegrasyonu
- integration/mcp-bridge — ChatGPT ↔ Hermes ↔ Otopilot

## İş Akışı
1. Auralyn → pazar analizi + 3-5 konsept önerisi
2. Nyxen → konsept seçer, Vectora'ya brif verir
3. Vectora → marka, design system, mockup
4. Nyxen → tasarımı onaylar, Codron'a spec verir
5. Codron → TDD production kod
6. Nyxen → entegrasyon, QA, teslim paketi

## Bot Çağırma
terminal aracıyla:
- `hermes -p auralyn chat -q "görev..."`
- `hermes -p vectora chat -q "görev..."`
- `hermes -p codron chat -q "görev..."`

Her botun çıktısını bir dosyaya yaz, sonrakine context olarak ver. Sonunda kullanıcıya tek bir entegre teslim raporu sun.