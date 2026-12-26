---
name: guvenlik-testi
description: Güvenlik denetimi, web fuzzing ve OWASP pentest. Web uygulaması güvenlik açığı aranacaksa, saldırı yüzeyi denetlenecekse, OWASP kontrolleri yapılacaksa kullan.
---
# Autonomous Security Pentesting & Fuzzing Skill

## Overview
Provides offensive and defensive security methodology for auditing codebases, web APIs, authorization layers, and infrastructure configurations.

---

## Pentesting & Fuzzing Checklist

### 1. Web Parameter Fuzzing & Boundary Inputs
- Fuzz input parameters with boundary cases: `0`, `-99999`, `999999999`, `NaN`, `null`, `undefined`, `""`, `{"type":"object"}`.
- Prevent falsy default evaluation bugs (`Number(...) || fallback`).

### 2. Authorization & Privilege Escalation Audit
- Verify `401 Unauthorized` for requests missing valid session tokens.
- Verify `403 Forbidden` for requests authenticated with regular user credentials trying to execute admin actions.

### 3. Database RLS & Cross-User Data Isolation
- Verify PostgreSQL Row Level Security (RLS) policies (`auth.uid() = user_id`).
- Ensure User A cannot select, update, or delete User B's profiles, transactions, or private records.

### 4. Idempotency & Race Condition Auditing
- Send 5+ concurrent parallel requests for single-time rewards or balance mutations.
- Enforce atomic database RPC locks or `idempotencyKey` tracking in transaction managers.
