// Kaynak-only kopya: node_modules/.git/uretim haric (REA karşılaştırması için).
const fs = require("fs");
const path = require("path");
const ATLA = new Set(["node_modules", ".git", "uretim", ".venv"]);
const kok = process.argv[2], hedef = process.argv[3];
fs.mkdirSync(hedef, { recursive: true });
let n = 0;
(function w(d, rel) {
  let l;
  try { l = fs.readdirSync(d, { withFileTypes: true }); } catch (e) { return; }
  for (const e of l) {
    if (ATLA.has(e.name)) continue;
    const p = path.join(d, e.name), r = rel ? rel + "/" + e.name : e.name;
    let st;
    try { st = fs.statSync(p); } catch (e2) { continue; }
    if (st.isDirectory()) { w(p, r); continue; }
    fs.mkdirSync(path.dirname(path.join(hedef, r)), { recursive: true });
    fs.copyFileSync(p, path.join(hedef, r));
    n++;
  }
})(kok, "");
console.log("kopyalandi=" + n + " -> " + hedef);
