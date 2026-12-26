---
name: nezha-autonomous-self-healing
description: >-
  Nezha için otonom tanılama, test güdümlü kendi kendini onarma, tek örnek mutex temizliği ve 6
  noktalı doğrulama aracı. Nezha arıza veya kilitlenme gösterdiğinde kullan.
---

# Nezha Autonomous Self-Healing & Diagnostic Engine

This skill defines the empirical self-healing workflow and diagnostic standards for Nezha. It enforces test-driven verification, single-instance process locking, and automated repair procedures.

## Core Self-Healing Principles

1. **Raw Terminal Proof**: Never claim a bug is fixed without executing live test commands and capturing actual terminal logs.
2. **Single-Instance Mutex Guarantee**: Ensure only ONE instance of `main.py` runs at any time. Orphan processes fragment PyAudio input streams, corrupting STT transcription.
3. **No Swallow Exceptions**: Log all exceptions with traceback and raise or report them explicitly to the user.
4. **Tool Call Integrity**: Never generate fake conversational text claims ("arka planda yapıyorum") when requested to perform an operation. Always execute `dosya_yaz`, `shell_run`, or relevant tools immediately.

## 6-Step Verification Diagnostic Suite

Run the following test suite sequentially to verify system integrity:

```bash
# 1. PyTest Unit Tests
venv/Scripts/pytest.exe

# 2. Tool Coverage Audit (main.py vs tool declarations)
venv/Scripts/python.exe denetim/arac-kapsam.py

# 3. False Positive Shutdown Audit
venv/Scripts/python.exe denetim/kapanma-hatasi.py

# 4. Command Matching Path Audit
venv/Scripts/python.exe denetim/eslesme-yolu.py

# 5. File Integrity Audit
venv/Scripts/python.exe tools/denetle_dosya_bütünlüğü.py

# 6. Single-Instance Process Lock Verification
venv/Scripts/python.exe -c "import psutil; print([p.pid for p in psutil.process_iter() if 'main.py' in ' '.join(p.cmdline() or [])])"
```

## Orphan Process Cleanup Procedure

```python
import psutil, os

def cleanup_orphan_nezha_processes():
    current_pid = os.getpid()
    killed = 0
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            cmd = ' '.join(proc.info['cmdline'] or [])
            if 'main.py' in cmd and proc.pid != current_pid:
                proc.kill()
                killed += 1
        except Exception:
            pass
    return killed
```

## Path Normalization Standard

Always resolve user desktop paths dynamically using `Path.home() / "Desktop"` (`C:\Users\EMRE\Desktop`). Never hardcode or hallucinate username strings like `C:\Users\nezha`.
