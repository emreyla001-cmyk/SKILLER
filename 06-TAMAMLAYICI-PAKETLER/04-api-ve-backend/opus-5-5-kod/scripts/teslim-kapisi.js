// Teslim kapisi: doktrinin "teslimden once" maddelerini mekanik olarak denetler.
// node teslim-kapisi.js <repoKok> [--olcut <kabul-olcutu.md>] [--not <teslim-notu.md>] [--kapsam <yol>]
const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");
const KOK = process.argv[2];
const arg = (a, v) => { const i = process.argv.indexOf(a); return i > 0 ? process.argv[i + 1] : null; };
const OLCUT = arg("--olcut"), NOT = arg("--not");
const ATLA = new Set(["node_modules", ".git", "uretim", ".venv", "dist", "coverage"]);

const kapilar = [];
const ekle = (ad, gecti, kanit) => kapilar.push({ ad, gecti, kanit });

// G1 degisen dosyalar sozdizimi
const degisen = new Set();
try {
  const g = spawnSync("git", ["-C", KOK, "diff", "--name-only", "HEAD"], { encoding: "utf8" });
  for (const l of String(g.stdout || "").split("\n")) if (l.trim()) degisen.add(l.trim());
  const u = spawnSync("git", ["-C", KOK, "ls-files", "--others", "--exclude-standard"], { encoding: "utf8" });
  for (const l of String(u.stdout || "").split("\n")) if (l.trim()) degisen.add(l.trim());
} catch (e) { }
let jsHata = 0, jsKontrol = 0;
for (const rel of degisen) {
  if (!/\.(js|mjs|cjs)$/i.test(rel)) continue;
  const p = path.join(KOK, rel);
  if (!fs.existsSync(p)) continue;
  jsKontrol++;
  const r = spawnSync(process.execPath, ["--check", p], { encoding: "utf8" });
  if (r.status !== 0) { jsHata++; ekle("G1 sozdizimi: " + rel, false, "node --check basarisiz"); }
}
ekle("G1 degisen JS sozdizimi", jsHata === 0, jsKontrol + " dosya kontrol, " + jsHata + " hata");

// G2 buyuk dosya / TODO
let buyuk = [], todo = 0;
(function w(d, rel) {
  let l; try { l = fs.readdirSync(d, { withFileTypes: true }); } catch (e) { return; }
  for (const e of l) {
    if (ATLA.has(e.name)) continue;
    const p = path.join(d, e.name), r = rel ? rel + "/" + e.name : e.name;
    let st; try { st = fs.statSync(p); } catch (e2) { continue; }
    if (st.isDirectory()) { w(p, r); continue; }
    if (!/\.(js|mjs|cjs|ts)$/i.test(e.name)) continue;
    const s = fs.readFileSync(p, "utf8");
    const kod = s.split("\n").filter(x => { const t = x.trim(); return t && !t.startsWith("//") && !t.startsWith("*") && !t.startsWith("/*"); }).length;
    if (kod > 800) buyuk.push(r + " (" + kod + ")");
    todo += (s.match(/\b(TODO|FIXME|XXX|HACK)\b/g) || []).length;
  }
})(KOK, "");
ekle("G2 buyuk dosya (<=800 satır)", buyuk.length === 0, buyuk.length ? buyuk.slice(0, 3).join(", ") : "yok");
ekle("G3 acik isaret (TODO/FIXME)", todo === 0, todo + " adet");

// G4 kabul olcutu
if (OLCUT && fs.existsSync(OLCUT)) {
  const r = spawnSync(process.execPath, [path.join(__dirname, "kabul-olcutu-denetir.js"), OLCUT], { encoding: "utf8" });
  ekle("G4 kabul olcutu yeterli", r.status === 0, String(r.stdout || "").split("\n").pop());
} else ekle("G4 kabul olcutu", false, "verilmedi (--olcut <dosya>)");

// G5 teslim notu: "Yapilmadi" bolumu
if (NOT && fs.existsSync(NOT)) {
  const s = fs.readFileSync(NOT, "utf8");
  const varMi = /yap[iı]lmad[iı]|test edilmedi|olc[üu]lmedi/i.test(s);
  const olcumVar = /ölçtüm|olctum|olcum/i.test(s);
  ekle("G5 teslim notu (olcum + yapilmayanlar)", varMi && olcumVar, "olcum:" + (olcumVar ? "var" : "yok") + ", yapilmayanlar:" + (varMi ? "var" : "yok"));
} else ekle("G5 teslim notu", false, "verilmedi (--not <dosya>)");

// G6 test kaniti
const kanit = [];
(function w(d) {
  let l; try { l = fs.readdirSync(d, { withFileTypes: true }); } catch (e) { return; }
  for (const e of l) {
    if (ATLA.has(e.name)) continue;
    const p = path.join(d, e.name);
    if (e.isDirectory()) w(p);
    else if (/^(kalite\.json|test-.*\.log|.*test.*\.txt|.*olcum.*\.json)$/i.test(e.name)) kanit.push(path.relative(KOK, p));
  }
})(KOK);
ekle("G6 olcum kaniti dosyasi", kanit.length > 0, kanit.length ? kanit.slice(0, 3).join(", ") : "bulunamadi (kalite.json / test logu)");

// G7 geri alinabilirlik (git)
const g = spawnSync("git", ["-C", KOK, "status", "--porcelain"], { encoding: "utf8" });
const kirli = String(g.stdout || "").split("\n").filter(l => l.trim()).length;
const g2 = spawnSync("git", ["-C", KOK, "log", "-1", "--oneline"], { encoding: "utf8" });
ekle("G7 geri alinabilirlik: commit var", String(g2.stdout || "").trim().length > 0, String(g2.stdout || "").trim() || "commit yok");
ekle("G8 calisma agaci temiz mi", kirli === 0, kirli + " degismis/izlenmeyen dosya (temiz degilse once commit)");

// G9 kapsam disi bildirimi
const kapsam = arg("--kapsam");
if (kapsam && fs.existsSync(kapsam)) {
  const s = fs.readFileSync(kapsam, "utf8");
  ekle("G9 kapsam disi acikca yazilmis", /kapsam d[iı][sş][iı]/i.test(s), "kapsam disi bolumu " + (/kapsam d[iı][sş][iı]/i.test(s) ? "var" : "yok"));
} else ekle("G9 kapsam disi", false, "verilmedi (--kapsam <dosya>)");

console.log("=== TESLIM KAPISI: " + KOK + " ===");
let hata = 0;
for (const k of kapilar) { if (!k.gecti) hata++; console.log((k.gecti ? "  ✔ " : "  ✘ ") + k.ad + "  — " + k.kanit); }
console.log("--- sonuc: " + (kapilar.length - hata) + "/" + kapilar.length + " kapı geçti, " + hata + " eksik ---");
if (hata) process.exit(1);
