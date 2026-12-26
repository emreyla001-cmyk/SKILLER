---
name: nezha-system-health-guard
description: >-
  Sistem tanılaması, GPU/VRAM izleme, artık süreç temizliği ve otomatik sağlık doğrulaması
  (Nezha). RTX 4060 durumunu veya genel sistem sağlığını kontrol ederken kullan.
---

# Nezha System Health Guard & Diagnostics

Use this skill when monitoring system resources, checking GPU VRAM/RAM allocation, inspecting background services (Ollama port 11434, WebView2 UI port 7799), or performing clean process sweeps.

## Core Workflows

### 1. Resource & Service Check
Inspect local system metrics (NVIDIA RTX 4060 8GB VRAM + 32GB RAM + Ryzen 7 5700X):
```powershell
# Check VRAM & GPU status
nvidia-smi --query-gpu=memory.used,memory.free,temperature.gpu --format=csv

# Check active ports
Get-NetTCPConnection -LocalPort 11434,7799 -ErrorAction SilentlyContinue | Select-Object LocalPort, State, OwningProcess
```

### 2. Orphan Process Sweeper
Identify and terminate lingering background instances without leaving orphan processes:
```python
import psutil

def sweep_nezha_processes():
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            cmd = ' '.join(proc.info['cmdline'] or [])
            if 'main.py' in cmd or 'ui_html.py' in cmd:
                print(f"Terminating stray Nezha process PID: {proc.info['pid']}")
                proc.kill()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
```

### 3. Verification & Regression Shield
Run Nezha's 5X verification suite (`kontrol.py`) using the virtual environment interpreter:
```powershell
& "C:\Users\EMRE\Desktop\Projelerim\Nezha Projesi - 3\NEZHA\mcp-code-runner\venv\Scripts\python.exe" C:\Users\EMRE\Desktop\Projelerim\Nezha Projesi - 3\NEZHA\kontrol.py
```
