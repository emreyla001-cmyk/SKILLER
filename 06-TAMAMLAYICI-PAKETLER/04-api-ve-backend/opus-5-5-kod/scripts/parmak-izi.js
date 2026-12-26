// JS/HTML agacinin yapısal parmak izi: LOC, yorum yogunlugu, hata yonetimi, debug kalinti,
// TODO/FIXME, test varligi, modul boyut dagilimi.
// node parmak-izi-js.js <kok> [etiket]
const fs = require("fs");
const path = require("path");
const kok = process.argv[2];
const etiket = process.argv[3] || kok;

const ATLA = new Set(["node_modules", ".git", "dist", "build", "uretim", ".venv", "coverage"]);
const dosyalar = [];
(function w(d) {
  let l;
  try { l = fs.readdirSync(d, { withFileTypes: true }); } catch (e) { return; }
  for (const e of l) {
    if (ATLA.has(e.name)) continue;
    const p = path.join(d, e.name);
    if (e.isDirectory()) w(p);
    else if (/\.(js|mjs|cjs|ts|jsx|tsx|html|css)$/i.test(e.name)) dosyalar.push(p);
  }
})(kok);

let kod = 0, bos = 0, yorum = 0, throwSay = 0, trySay = 0, catchSay = 0, consoleSay = 0, todoSay = 0, testSay = 0;
const boyutlar = [], enBuyuk = [], testDosya = [];
for (const f of dosyalar) {
  let s;
  try { s = fs.readFileSync(f, "utf8"); } catch (e) { continue; }
  const satirlar = s.split("\n");
  let k = 0, y = 0;
  for (const sat of satirlar) {
    const t = sat.trim();
    if (!t) { bos++; continue; }
    if (t.startsWith("//") || t.startsWith("*") || t.startsWith("/*") || t.startsWith("<!--")) { y++; yorum++; continue; }
    k++; kod++;
  }
  throwSay += (s.match(/\bthrow\b/g) || []).length;
  trySay += (s.match(/\btry\b/g) || []).length;
  catchSay += (s.match(/\bcatch\b/g) || []).length;
  consoleSay += (s.match(/console\.(log|warn|error|debug)\s*\(/g) || []).length;
  todoSay += (s.match(/\b(TODO|FIXME|XXX|HACK)\b/g) || []).length;
  if (/(^|[\\/])(test|tests|__tests__|spec)[\\/]|\.(test|spec)\.[a-z]+$/i.test(f)) { testSay++; testDosya.push(path.relative(kok, f)); }
  boyutlar.push(k);
  enBuyuk.push([k, path.relative(kok, f)]);
}
boyutlar.sort((a, b) => a - b);
enBuyuk.sort((a, b) => b[0] - a[0]);
const med = boyutlar.length ? boyutlar[Math.floor(boyutlar.length / 2)] : 0;
const toplamSat = kod + bos + yorum;

console.log("=== " + etiket + " ===");
console.log("dosya: " + dosyalar.length + " | kod satiri: " + kod + " | bos: " + bos + " | yorum: " + yorum +
  " (" + Math.round(yorum / Math.max(1, toplamSat) * 100) + "% satir)");
console.log("modul satirlari: min " + (boyutlar[0] || 0) + " | medyan " + med + " | max " + (boyutlar[boyutlar.length - 1] || 0) +
  " | >800 satirli modul: " + boyutlar.filter(x => x > 800).length);
console.log("hata yonetimi: throw " + throwSay + " | try " + trySay + " | catch " + catchSay +
  " | throw/1000 kod satiri: " + (kod ? Math.round(throwSay / kod * 1000) : 0));
console.log("debug kalinti: console.* " + consoleSay + " | TODO/FIXME " + todoSay);
console.log("test dosyasi: " + testSay + (testDosya.length ? " (" + testDosya.slice(0, 3).join(", ") + ")" : ""));
console.log("en buyuk 5 modul:");
for (const [k, f] of enBuyuk.slice(0, 5)) console.log("   " + String(k).padStart(6) + "  " + f);
