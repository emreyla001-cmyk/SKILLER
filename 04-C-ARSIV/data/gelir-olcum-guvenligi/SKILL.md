---
name: gelir-olcum-guvenligi
description: Bu dosya, Antigravity global kurallarını ve 7 Zorunlu Doğrulama/Raporlama Standardını tanımlar. ---
---

# 04. EMPIRICAL VERIFICATION & SAFETY GUARDRAILS SKILL

## OVERVIEW

Bu dosya, Antigravity global kurallarını ve 7 Zorunlu Doğrulama/Raporlama Standardını tanımlar.

---

## MANDATORY 7 VERIFICATION & REPORTING RULES

1. **Raw Terminal Proof**: Never claim fixed/completed without running live commands and capturing actual terminal console logs on real data fixtures.
2. **Compulsory 5 API Tests**: Test 401 (no auth), 403 (wrong role), boundary values (0, negative, NaN, types, preventing `Number() || fallback` bugs), concurrent race condition idempotency, and cross-user data access.
3. **Prepared vs Applied**: Explicitly distinguish static SQL/configs from active production migrations.
4. **Automation Proof**: Display pipeline files and clarify branch protection blocking behavior.
5. **STRICT ABSOLUTE WORD FILTER & SCOPE MANDATE**: 
   - NEVER use forbidden absolute words or conversational hyperbole (e.g. "kusursuz", "mükemmel", "kurşun geçirmez", "%100 güvenli", "tamamen çözüldü", "hiçbir açık yok", "taş gibi", "sıfır hata").
   - ALWAYS state explicit tested scope vs untested scope ("Currently tested: [X, Y, Z]. Untested scope: [...]").
6. **Rollback & Safety**: Always specify rollback commit hash/plan and database recovery strategies.
7. **Regression Guard**: Add fixed vulnerabilities permanently to automated test suites (`business_logic_audit.py` / empirical test script).
