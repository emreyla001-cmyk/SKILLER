// Istem korpusunun GERCEK kapsam olcumu: dosya turleri, tarama derinligi,
// prompt blogu tespiti, tekrar (dedupe), desen yogunlugu, atlanan dosyalar.
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const KOK = process.argv[2];

const tum = [];
(function w(d, rel) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    if (e.name === ".git") continue;
    const p = path.join(d, e.name), r = rel ? rel + "/" + e.name : e.name;
    if (e.isDirectory()) w(p, r);
    else tum.push({ rel: r, yol: p, uzunluk: fs.statSync(p).size });
  }
})(KOK);

const turler = {};
for (const f of tum) { const e = path.extname(f.rel).toLowerCase() || "(yok)"; turler[e] = (turler[e] || 0) + 1; }
console.log("=== 1. DOSYA TURLERI (toplam " + tum.length + ") ===");
for (const k of Object.keys(turler).sort((a, b) => turler[b] - turler[a])) console.log("   " + k.padEnd(12) + turler[k]);

const metinli = tum.filter(f => /\.(md|txt)$/i.test(f.rel));
const atlanan = tum.filter(f => !/\.(md|txt)$/i.test(f.rel));
console.log("=== 2. TARAMANIN KAPSAMI ===");
console.log("   .md/.txt taranan: " + metinli.length + " (%" + Math.round(metinli.length / tum.length * 100) + ")");
console.log("   diger turler ATLANAN: " + atlanan.length + " (%" + Math.round(atlanan.length / tum.length * 100) + ")");
for (const f of atlanan.slice(0, 12)) console.log("      - " + f.rel + " (" + f.uzunluk + " B)");
if (atlanan.length > 12) console.log("      … +" + (atlanan.length - 12) + " dosya daha");

// 3) prompt blogu tespiti + desen yogunlugu
const desenler = [
  ["kabul-olcutu", /done means|done when|it is done when|working means/gi],
  ["tek-dosya", /single (self-contained )?(html )?file|one file/gi],
  ["harici-yok", /no external (libraries|assets|fonts|requests)|no libraries|without any (libraries|assets)/gi],
  ["konsol-hatasi", /zero console errors|no console errors|without console errors/gi],
  ["fps", /\b60 ?fps\b/gi],
  ["dokunmatik", /\btouch\b|\bmobile\b|\bphone\b/gi],
  ["calistirilabilir", /playable|runs? in the browser|works? offline/gi],
  ["no-emoji", /no emoji/gi],
  ["no-gradient", /no (purple )?gradients/gi],
  ["no-glass", /no glass panels/gi],
  ["gorsel-dogrulama", /zero errors and warnings|inspect the (output|frames)|verif/gi],
  ["kendi-hatasini-bul", /catch(es)? its own bug|self-?test|perft|regression test/gi],
  ["seed", /\bseed\b/gi],
  ["build", /build script|package\.json|npm run/gi],
  ["dogrulama-sarti", /\b(must|require[sd]?|ensure|verify|make sure)\b/gi]
];
let promptBloklu = 0, toplamEslesme = 0, dosyaBasiEslesme = [], tekrar = new Map();
const desenSay = {};
for (const d of desenler) desenSay[d[0]] = 0;
for (const f of metinli) {
  const s = fs.readFileSync(f.yol, "utf8");
  if (/^#{1,3}\s*(prompt|the prompt|orijinal|original)/im.test(s) || /^\*\*(prompt)\*\*/im.test(s)) promptBloklu++;
  let n = 0;
  for (const [ad, re] of desenler) { const c = (s.match(re) || []).length; n += c; if (c > 0) desenSay[ad]++; }
  toplamEslesme += n; dosyaBasiEslesme.push(n);
  const h = crypto.createHash("sha1").update(s.replace(/\s+/g, " ").trim()).digest("hex");
  tekrar.set(h, (tekrar.get(h) || 0) + 1);
}
const benzersiz = tekrar.size;
const tekrareden = [...tekrar.values()].filter(v => v > 1).length;
console.log("=== 3. TARAMA DERINLIGI (" + metinli.length + " dosya uzerinde) ===");
console.log("   desen turu: " + desenler.length + " | toplam eslesme: " + toplamEslesme +
  " | dosya basi ort: " + (toplamEslesme / metinli.length).toFixed(2));
console.log("   deseni >=1 kez gecen dosya (her desen icin):");
for (const d of desenler) {
  const c = desenSay[d[0]];
  console.log("      " + d[0].padEnd(22) + String(c).padStart(4) + " dosya  %" + String(Math.round(c / metinli.length * 100)).padStart(3));
}
console.log("   benzersiz icerik (normalize sha1): " + benzersiz + " | tekrar eden: " + tekrareden + " kopya");
console.log("   '## Prompt' basligi/blockquote tasiyan dosya: " + promptBloklu + " (%" + Math.round(promptBloklu / metinli.length * 100) + ")");

// 4) data/videos.json (atlanan yapilandirilmis veri)
const vj = path.join(KOK, "data", "videos.json");
if (fs.existsSync(vj)) {
  try {
    const j = JSON.parse(fs.readFileSync(vj, "utf8"));
    const dizi = Array.isArray(j) ? j : (j.videos || j.items || Object.values(j).find(Array.isArray) || []);
    console.log("=== 4. data/videos.json (ATLANAN yapilandirilmis veri) ===");
    console.log("   kayit sayisi: " + (dizi.length || "?"));
    if (dizi.length && typeof dizi[0] === "object") console.log("   alanlar: " + Object.keys(dizi[0]).join(", "));
  } catch (e) { console.log("   videos.json cozumulemedi"); }
} else console.log("=== 4. data/videos.json bulunamadi ===");
