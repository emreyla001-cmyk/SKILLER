#!/usr/bin/env bash
set -euo pipefail
KAYNAK="${1:-$HOME/.agents/skills}"
HEDEF="${2:-../AYRILMIS/SINIF}"
python3 - "$KAYNAK" "$HEDEF" "$(dirname "$0")/index.json" <<'PY'
import json, os, shutil, sys
kaynak, hedef, idx = sys.argv[1], sys.argv[2], sys.argv[3]
rows = json.load(open(idx, encoding="utf-8"))
ok = skip = 0
for r in rows:
    src = os.path.join(kaynak, r["n"])
    if not os.path.isdir(src):
        skip += 1; continue
    dst = os.path.join(hedef, r["n"])
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copytree(src, dst, dirs_exist_ok=True)
    ok += 1
print(f"Kopyalanan: {ok} · Atlanan: {skip} (kaynak silinmedi)")
PY
