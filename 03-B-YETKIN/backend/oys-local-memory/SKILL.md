---
name: oys-local-memory
description: Local-first hierarchical persistent agent memory engine for OYS (Otonom Yatirim Sistemi) inspired by Divyanshi Sharma (@Divyyanshishrma). Uses embedded SQLite and FTS5 full-text search to recall audit findings, verification proofs, file transfer manifests, test registry stats, and system invariants across long agent sessions with ~60-80% token savings.
---

# OYS Local Agent Memory Engine

Inspired by modern local-first agent memory architectures (Divyanshi Sharma / SQLite-vec & FTS5), this skill provides an embedded, zero-cloud, persistent memory store for the Otonom Yatırım Sistemi (OYS) project.

---

## Architecture & Storage

- **Database Path:** `C:\Users\EMRE\.gemini\antigravity\scratch\oys_audit_work\oys_memory.db`
- **CLI / Engine Script:** `C:\Users\EMRE\.gemini\antigravity\scratch\oys_audit_work\oys_memory.py`
- **Engine Type:** Python `sqlite3` with native `FTS5` (Full-Text Search) and structured episodic tables.
- **Token Efficiency:** Replaces re-reading 40,000+ token conversation transcripts with ~200 token targeted context lookups.

---

## 4 Memory Tiers

1. **Tier 1 - Invariants & Safety Guardrails:**
   - Active worktree HEAD (`211a83c5...`) and main repo HEAD (`43bcfdec...`).
   - Rollback commit hashes, safety flags (`NO-GO` active, 0 live orders).
2. **Tier 2 - Episodic Findings & Decision Graph:**
   - Detailed root cause, code references, and test verifications for all findings (Bulgu 1-6, Windows T4 `OpenProcess`, `samestat` kilit yarışı).
3. **Tier 3 - File Transfer Manifest & Hash Registry:**
   - 26 candidate files categorized into:
     - `ATLA` (17 identical files, zero copy needed)
     - `KORU / MANUEL BİRLEŞTİR` (3 files: `mutabakat.py`, `canli_dongu.py`, `test_c9_hmm_rejim.py`)
     - `GÜVENLİ AKTARIM ADAYI` (6 safe fix/test files)
     - `KESİN DIŞLAMA` (15 protected files: telemetry `ozys-durum.json`, `DECISIONS.md`, simulation loop, etc.)
4. **Tier 4 - Test Execution Registry:**
   - 20-file regression suite (454 passed, 1 skipped) + real multi-process test (3/3 passed) = 457 passed, 1 skipped, 0 failed.

---

## Quick Agent CLI Commands

Run these via terminal when needing instant context:

```powershell
# 1. Get ultra-compact ~250-token ground truth summary:
python C:\Users\EMRE\.gemini\antigravity\scratch\oys_audit_work\oys_memory.py context

# 2. Fast semantic / keyword lookup across findings, manifests, and invariants:
python C:\Users\EMRE\.gemini\antigravity\scratch\oys_audit_work\oys_memory.py search "WaitForSingleObject"
python C:\Users\EMRE\.gemini\antigravity\scratch\oys_audit_work\oys_memory.py search "sequence_number"
python C:\Users\EMRE\.gemini\antigravity\scratch\oys_audit_work\oys_memory.py search "forming bar"

# 3. View transfer manifest by category:
python C:\Users\EMRE\.gemini\antigravity\scratch\oys_audit_work\oys_memory.py manifest --category "GÜVENLİ AKTARIM ADAYI"
python C:\Users\EMRE\.gemini\antigravity\scratch\oys_audit_work\oys_memory.py manifest --category "KORU / MANUEL BİRLEŞTİR"

# 4. View all audit findings:
python C:\Users\EMRE\.gemini\antigravity\scratch\oys_audit_work\oys_memory.py findings
```
