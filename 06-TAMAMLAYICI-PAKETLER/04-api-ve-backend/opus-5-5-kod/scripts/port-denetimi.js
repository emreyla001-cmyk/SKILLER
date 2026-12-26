// Port/aktarim dogrulamasi: iki agaci TAM olarak karsilastirir (git deltasi degil).
// node port-denetimi.js <gercekRepo> <adayKopya> [--sert]
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const A = process.argv[2], B = process.argv[3];
const SERT = process.argv.includes("--sert");
const ATLA = new Set(["node_modules", ".git", "uretim", ".venv", "dist", "coverage", "outputs", ".opencode"]);

function tara(kok) {
  const m = new Map();
  (function w(d, rel) {
    let l; try { l = fs.readdirSync(d, { withFileTypes: true }); } catch (e) { return; }
    for (const e of l) {
      if (ATLA.has(e.name)) continue;
      const p = path.join(d, e.name), r = rel ? rel + "/" + e.name : e.name;
      let st; try { st = fs.statSync(p); } catch (e2) { continue; }
      if (st.isDirectory()) { w(p, r); continue; }
      let h = "HATA", boyut = st.size;
      try { h = crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex"); } catch (e3) { }
      m.set(r, { h, boyut });
    }
  })(kok, "");
  return m;
}
const a = tara(A), b = tara(B);
const ayni = [], farkli = [], sadeceA = [], sadeceB = [];
for (const [r, v] of a) {
  const w = b.get(r);
  if (!w) sadeceA.push(r);
  else if (w.h !== v.h) farkli.push(r + " (" + v.boyut + " vs " + w.boyut + " B)");
  else ayni.push(r);
}
for (const r of b.keys()) if (!a.has(r)) sadeceB.push(r);
const yuzde = (x, n) => n ? Math.round(x / n * 100) : 0;
console.log("=== PORT DOGRULAMASI (tam agac) ===");
console.log("gercek: " + a.size + " dosya | aday: " + b.size + " dosya");
console.log("birebir ayni : " + ayni.length + " (%" + yuzde(ayni.length, a.size) + " of gercek)");
console.log("FARKLI        : " + farkli.length);
for (const x of farkli.slice(0, 25)) console.log("   ~ " + x);
if (farkli.length > 25) console.log("   … +" + (farkli.length - 25));
console.log("gercekte var, adayda YOK : " + sadeceA.length);
for (const x of sadeceA.slice(0, 25)) console.log("   ! " + x);
if (sadeceA.length > 25) console.log("   … +" + (sadeceA.length - 25));
console.log("adayda var, gercekte YOK : " + sadeceB.length);
for (const x of sadeceB.slice(0, 25)) console.log("   + " + x);
if (sadeceB.length > 25) console.log("   … +" + (sadeceB.length - 25));
const sorun = farkli.length + sadeceA.length;
console.log("--- sonuc: " + (sorun ? sorun + " fark/eksik" : "GERCEK DEPO = ADAY (birebir)") + " ---");
if (SERT && sorun) process.exit(1);
