---
name: nezha-desktop-automation
description: >-
  Windows PowerShell/CMD süreç yönetimi, ekran görüntüsü alma ve temiz görev yürütme (Nezha).
  Yerel Windows komutlarını otomatikleştirirken kullan.
---

# Nezha Desktop Automation & System Control

Use this skill when performing local desktop automation, Windows PowerShell execution, screenshot capturing, or process tree cleanup.

## Rules & Safety Standards
1. **Orphan Process Prevention**: Always kill child process trees recursively using `psutil.Process(pid).children(recursive=True)` before terminating parent tasks.
2. **UTF-8 Encoding**: Explicitly pass `encoding='utf-8', errors='replace'` to `subprocess.Popen` or `subprocess.run` to prevent Turkish character corruption on Windows (`CP1254` / `CP1252`).
3. **No Hanging Blocking Calls**: Always specify explicit timeouts (`timeout=30`) on subprocess executions.

## Code Example: Clean Process Tree Termination
```python
import psutil

def kill_process_tree(pid: int):
    try:
        parent = psutil.Process(pid)
        children = parent.children(recursive=True)
        for child in children:
            child.kill()
        parent.kill()
    except psutil.NoSuchProcess:
        pass
```
