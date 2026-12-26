// Dogru birlestirme olcumu: gercek deponun CALISMA AGACI vs kopya (HEAD degil!).
// Once bayt-bayt ayni mi diye bakilir; ayniysa risk yoktur. Farkliysa satir bazinda
// gercekte olup kopyada olmayan / kopyada eklenen satirlar sayilir (yorum ayrimi tahmini).
// node birlestirme-kontrol2.js <gercekRepo> <kopya>
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const { spawnSync } = require("child_process");

const REPO = process.argv[2];
const KOPYA = process.argv[3];
const yorumMu = s => { const t = s.trim(); return t.startsWith("//") || t.startsWith("*") || t.startsWith("#") || t.startsWith("/*") || t.startsWith("<!--") || t === ""; };
const hash = p => { try { return crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex"); } catch (e) { return "YOK"; } };

const durum = spawnSync("git", ["-C", REPO, "status", "--porcelain"], { encoding: "utf8", maxBuffer: 64 * 1024 * 1024 });
const izlenen = [], izlenmeyen = [];
for (const s of (durum.stdout || "").split("\n")) {
  if (!s.trim()) continue;
  const kod = s.slice(0, 2), yol = s.slice(3).trim().replace(/^"|"$/g, "");
  if (kod === "??") izlenmeyen.push(yol); else izlenen.push(yol);
}

const satirlar = [];
let ayni = 0, farkli = 0, eksikDosya = 0, kayipSatir = 0, kayipKod = 0, ekSatir = 0, ekKod = 0;

for (const rel of izlenen) {
  const gercekYol = path.join(REPO, rel), kopyaYol = path.join(KOPYA, rel);
  if (!fs.existsSync(kopyaYol)) { eksikDosya++; satirlar.push("KOPYADA YOK: " + rel); continue; }
  if (hash(gercekYol) === hash(kopyaYol)) { ayni++; continue; }
  farkli++;
  const g = fs.readFileSync(gercekYol, "utf8").split("\n").map(s => s.trim());
  const k = fs.readFileSync(kopyaYol, "utf8").split("\n").map(s => s.trim());
  const kSet = new Set(k);
  const eksik = [...new Set(g)].filter(s => s && !kSet.has(s));
  const gSet = new Set(g);
  const ek = [...new Set(k)].filter(s => s && !gSet.has(s));
  const eksikKodSayi = eksik.filter(s => !yorumMu(s)).length;
  const ekKodSayi = ek.filter(s => !yorumMu(s)).length;
  kayipSatir += eksik.length; kayipKod += eksikKodSayi; ekSatir += ek.length; ekKod += ekKodSayi;
  satirlar.push("FARKLI " + rel + " -> gercekte olup kopyada YOK: " + eksik.length + " satir (kod: " + eksikKodSayi + ")" +
    (eksikKodSayi ? " :: " + eksik.filter(s => !yorumMu(s)).slice(0, 3).map(s => s.slice(0, 90)).join(" ||| ") : ""));
}

for (const rel of izlenmeyen) {
  const g = path.join(REPO, rel), k = path.join(KOPYA, rel);
  if (!fs.existsSync(g)) continue;                       // dizin girdisi
  if (!fs.existsSync(k)) { satirlar.push("KOPYADA YOK (izlenmeyen): " + rel); continue; }
  if (fs.statSync(g).isDirectory()) {
    let alt = 0, ayniAlt = 0;
    for (const f of fs.readdirSync(g, { withFileTypes: true })) {
      if (!f.isFile()) continue;
      const gp = path.join(g, f.name), kp = path.join(k, f.name);
      if (!fs.existsSync(kp)) { alt++; continue; }
      if (hash(gp) === hash(kp)) ayniAlt++; else alt++;
    }
    satirlar.push("IZLENMEYEN DIZIN " + rel + " -> dosya: ayni " + ayniAlt + ", farkli/yok " + alt);
    continue;
  }
  if (hash(g) === hash(k)) { ayni++; continue; }
  satirlar.push("IZLENMEYEN FARKLI: " + rel);
}

console.log("izlenen degisen: " + izlenen.length + " | izlenmeyen girdi: " + izlenmeyen.length);
console.log("birebir ayni: " + ayni + " | farkli: " + farkli + " | kopyada olmayan: " + eksikDosya);
console.log("GERCEKTE VAR, KOPYADA YOK: toplam " + kayipSatir + " satir (kodonu: " + kayipKod + ")");
console.log("KOPYADA EKLENEN: toplam " + ekSatir + " satir (kodonu: " + ekKod + ")");
console.log("--- dosya bazli ---");
for (const s of satirlar) console.log("  " + s);
