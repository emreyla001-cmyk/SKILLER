// Korpustan TURETILMIS istem taksonomisi (onceden secilmis desen seti DEGIL).
// Girdi: yihui-dev/awesome-opus5-5-videos (703 kayit videos.json + 704 .md)
// Cikti: markdown (kategori/etiket/uzunluk dagilimi + kisit cumlesi taksonomisi).
const fs = require("fs");
const path = require("path");
const KOK = process.argv[2];

// 1) yapilandirilmis veri
const vj = path.join(KOK, "data", "videos.json");
let kayitlar = [];
if (fs.existsSync(vj)) {
  const j = JSON.parse(fs.readFileSync(vj, "utf8"));
  kayitlar = Array.isArray(j) ? j : (j.videos || j.items || Object.values(j).find(Array.isArray) || []);
}
const al = k => kayitlar.map(r => r[k]).filter(Boolean);

// 2) md dosyalarindaki istem bloklari
const md = [];
(function w(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    if (e.name === ".git" || e.name === "data") continue;
    const p = path.join(d, e.name);
    if (e.isDirectory()) w(p);
    else if (/\.md$/i.test(e.name)) md.push(fs.readFileSync(p, "utf8"));
  }
})(KOK);

const yuzde = (a, b) => b ? Math.round(a / b * 100) : 0;
const siral = (m, n = 10) => Object.entries(m).sort((a, b) => b[1] - a[1]).slice(0, n);

console.log("## Kaynak");
console.log("- `data/videos.json` kayit: **" + kayitlar.length + "**");
console.log("- `.md` dosya (istem blogu iceren): **" + md.length + "**");
console.log("");

console.log("## Kategori dagilimi (videos.json)");
const kat = {};
for (const c of al("category")) kat[c] = (kat[c] || 0) + 1;
for (const [k, v] of siral(kat, 12)) console.log("| " + k + " | " + v + " | %" + yuzde(v, kayitlar.length) + " |");
console.log("");

console.log("## tech_tags (ilk 15)");
const et = {};
for (const t of al("tech_tags")) for (const x of (Array.isArray(t) ? t : String(t).split(/[,;]/))) {
  const s = String(x).trim().toLowerCase(); if (s) et[s] = (et[s] || 0) + 1;
}
for (const [k, v] of siral(et, 15)) console.log("| " + k + " | " + v + " |");
console.log("");

console.log("## Yazar (ilk 10)");
const yaz = {};
for (const a of al("author")) yaz[a] = (yaz[a] || 0) + 1;
for (const [k, v] of siral(yaz, 10)) console.log("| " + k + " | " + v + " |");
console.log("");

console.log("## prompt / prompt_partial / has_remake");
console.log("| prompt alani dolu | " + al("prompt").length + " | %" + yuzde(al("prompt").length, kayitlar.length) + " |");
console.log("| prompt_partial dolu | " + al("prompt_partial").length + " |");
const hr = al("has_remake").length;
console.log("| has_remake true | " + al("has_remake").filter(Boolean).length + " | kayitli: " + hr + " |");
console.log("");

// 3) istem metinlerinden kisit cumlesi taksonomisi (veriden turetildi)
const tumMetin = [];
for (const r of kayitlar) if (r.prompt) tumMetin.push(String(r.prompt));
for (const m of md) tumMetin.push(m);
const N = tumMetin.length;
const gruplar = [
  ["YASAK (negatif)", /\b(no|not|without|avoid|never|don't|dont|zero|without any)\b/i],
  ["ZORUNLU (must/should/ensure)", /\b(must|should|shall|need to|needs to|make sure|ensure|require[sd]?)\b/i],
  ["DOGRULAMA (works/opens/runs)", /\b(works?|opens?|runs?|plays?|loads?|displays?|responds?)\b/i],
  ["PERFORMANS", /\b(fps|smooth|fast|realtime|real-time|performance|frame rate|60fps)\b/i],
  ["CIHAZ/UYUMLULUK", /\b(mobile|phone|touch|tablet|responsive|desktop|laptop|keyboard|gamepad)\b/i],
  ["GORSEL", /\b(visual|shader|raymarch|lighting|shadow|texture|sprite|pixel|gradient|color)\b/i],
  ["SES", /\b(audio|sound|music|sfx|synth|voice)\b/i],
  ["TEK DOSYA/BAGIMSIZLIK", /\b(single (self-contained )?file|one file|no (external )?(libraries|assets|fonts|dependencies)|inline)\b/i],
  ["KONSOL/HATA", /\b(console|error|exception|crash|warning|freez)\w*/i],
  ["SEED/BELIRLENIMLILIK", /\b(seed|deterministic|reproduc)\w*/i],
  ["TEST/DOGRULAMA ARACI", /\b(test|assert|perft|self-test|regression|verify)\w*/i],
  ["YAYIN/DAGITIM", /\b(upload|deploy|cdn|hosting|publish|share the link)\w*/i],
  ["RESIM/ARAYUZ", /\b(screenshot|image|icon|logo|font)\w*/i],
  ["ETKILESIM", /\b(click|drag|tap|swipe|hover|scroll|keyboard control)\w*/i]
];
console.log("## KORPUSTAN TURETILMIS KISIT TAKSONOMISI (N=" + N + " istem metni)");
console.log("| Aile | Istem sayisi | % |");
console.log("|---|---|---|");
const sonuc = [];
for (const [ad, re] of gruplar) {
  const c = tumMetin.filter(t => re.test(t)).length;
  sonuc.push([ad, c]);
  console.log("| " + ad + " | " + c + " | %" + yuzde(c, N) + " |");
}
console.log("");

// 4) cok gecen tam cumleler (istek dili)
const cumle = new Map();
for (const t of tumMetin) {
  for (let s of String(t).split(/(?<=[.!?\n])\s+/)) {
    s = s.replace(/\s+/g, " ").trim();
    if (s.length < 25 || s.length > 160) continue;
    const k = s.toLowerCase().replace(/[0-9]+/g, "#");
    if (!cumle.has(k)) cumle.set(k, { n: 0, o: s });
    cumle.get(k).n++;
  }
}
console.log("## En sik tekrarlanan cumle kaliplari (normalize, 25-160 krk)");
for (const [k, v] of [...cumle.entries()].sort((a, b) => b[1].n - a[1].n).slice(0, 18))
  console.log("| " + v.n + " | " + v.o.replace(/\|/g, "/").slice(0, 150) + " |");
console.log("");

// 5) uzunluk dagilimi
const lens = tumMetin.map(t => t.length).sort((a, b) => a - b);
console.log("## Istem uzunlugu (karakter)");
console.log("| N=" + lens.length + " | medyan " + lens[Math.floor(lens.length / 2)] + " | p90 " + lens[Math.floor(lens.length * 0.9)] + " | p99 " + lens[Math.floor(lens.length * 0.99)] + " | max " + lens[lens.length - 1] + " |");
