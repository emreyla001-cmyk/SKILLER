// Kalite taramasi: olculmus esiklerle kendi kodunu denetle (sozde temiz kod DEGIL).
// node kalite-taramasi.js <kok> [--sert]
const fs = require("fs");
const path = require("path");
const KOK = process.argv[2];
const SERT = process.argv.includes("--sert");
const ATLA = new Set(["node_modules", ".git", "uretim", ".venv", "dist", "coverage", "outputs"]);

const bulgu = [], sayim = { dosya: 0, kod: 0, throw: 0, console: 0, todo: 0, testDosya: 0, modul: 0 };
const buyukler = [], konsolDosya = [], todoDosya = [], testVeri = [];

(function w(d, rel) {
  let l;
  try { l = fs.readdirSync(d, { withFileTypes: true }); } catch (e) { return; }
  for (const e of l) {
    if (ATLA.has(e.name)) continue;
    const p = path.join(d, e.name), r = rel ? rel + "/" + e.name : e.name;
    let st; try { st = fs.statSync(p); } catch (e2) { continue; }
    if (st.isDirectory()) { w(p, r); continue; }
    if (!/\.(js|mjs|cjs|ts|jsx|tsx)$/i.test(e.name)) continue;
    sayim.dosya++;
    const s = fs.readFileSync(p, "utf8");
    const kod = s.split("\n").filter(l2 => { const t = l2.trim(); return t && !t.startsWith("//") && !t.startsWith("*") && !t.startsWith("/*"); }).length;
    sayim.kod += kod;
    sayim.modul++;
    sayim.throw += (s.match(/\bthrow\b/g) || []).length;
    const cs = (s.match(/console\.(log|warn|error|debug)\s*\(/g) || []).length;
    sayim.console += cs;
    const td = (s.match(/\b(TODO|FIXME|XXX|HACK)\b/g) || []).length;
    sayim.todo += td;
    if (/(^|[\\/])(test|tests|__tests__)[\\/]|\.(test|spec)\.[a-z]+$/i.test(r)) { sayim.testDosya++; testVeri.push(r); }
    if (kod > 800) { buyukler.push([kod, r]); bulgu.push("BUYUK DOSYA: " + r + " (" + kod + " kod satiri, esik 800)"); }
    if (td) { todoDosya.push(r + " (" + td + ")"); bulgu.push("ACIK ISARET: " + r + " (" + td + ")"); }
    if (cs > 5 && !/cli|test|log/i.test(r)) { konsolDosya.push(r + " (" + cs + ")"); bulgu.push("DEBUG KALINTISI: " + r + " (" + cs + " console.*)"); }
  }
})(KOK, "");

buyukler.sort((a, b) => b[0] - a[0]);
console.log("=== KALITE TARAMASI: " + (KOK) + " ===");
console.log("dosya " + sayim.dosya + " | kod satiri " + sayim.kod + " | modül " + sayim.modul +
  " | test dosyasi " + sayim.testDosya);
console.log("throw " + sayim.throw + " (" + (sayim.kod ? Math.round(sayim.throw / sayim.kod * 1000) : 0) + "/1000 satir)" +
  " | console.* " + sayim.console + " | TODO/FIXME " + sayim.todo);
console.log("--- bulgular: " + bulgu.length + " ---");
for (const b of bulgu.slice(0, 40)) console.log("  ! " + b);
if (bulgu.length > 40) console.log("  … +" + (bulgu.length - 40) + " bulgu");
console.log("--- esik kontrolu ---");
const e = [];
if (!sayim.testDosya) e.push("HIC test dosyasi yok");
if (sayim.kod && sayim.throw / sayim.kod * 1000 < 3) e.push("throw yogunlugu dusuk — hata yolu dogrulanmamis olabilir");
if (sayim.kod && sayim.throw / sayim.kod * 1000 > 30) e.push("throw yogunlugu yuksek — savunma katmani agirlikli");
if (sayim.console / Math.max(1, sayim.dosya) > 3) e.push("dosya basina console.* yuksek — gunluk ile urun logu ayrilmali");
console.log(e.length ? e.map(x => "  ! " + x).join("\n") : "  esikler temiz");
if (SERT && bulgu.length) { console.log("--sert: bulgu sayisi " + bulgu.length + " -> BASARISIZ"); process.exit(1); }
