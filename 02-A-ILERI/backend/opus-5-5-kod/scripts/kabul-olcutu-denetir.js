// Kabul olcutu denetleyici: "Done means" maddelerini 5 kurala gore kontrol eder.
// node kabul-olcutu-denetir.js <kabul-olcutu-dosyasi>
const fs = require("fs");
const madde = [];
const ham = fs.readFileSync(process.argv[2], "utf8").split("\n");
for (const l of ham) {
  const t = l.trim().replace(/^[-*\d.\s]+/, "");
  if (!t) continue;
  if (/^done means\b/i.test(t)) continue;          // baslik madde degildir
  if (/^-/i.test(l.trim()) || /^\d+\./i.test(l.trim())) madde.push(t);
}
const kurallar = [
  ["GOZLEMLENEBILIR", /\\b(opens?|shows?|displays?|returns?|runs?|works?|yapar|gosterir|acilis|doner|calisir|islenir|secilir)\\b/i],
  ["SAYISAL ESIK", /\d/],
  ["HANGI KOMUT/OLCUM", /\b(test|command|run|measure|check|assert|komut|olc|test et|calistir)/i],
  ["YASAK/ISTISNA", /\b(no|not|without|zero|never|avoid|olmaz|olmasin|yapma|yasak|hariç|istisna)/i],
  ["TESLIM/ARTEFAKT", /\b(file|artifact|output|screenshot|commit|dosya|cikti|ekran|rapor|manifest|kalite\\.json)/i]
];
console.log("=== KABUL OLCUTU DENETIMI (" + process.argv[2] + ") ===");
console.log("maddeler: " + madde.length);
if (!madde.length) { console.log("SONUC: madde bulunamadi — 'Done means' veya madde isaretli yazim gerekli"); process.exit(1); }
let toplam = 0, gecen = 0;
for (const m of madde) {
  const k = kurallar.filter(([, re]) => re.test(m)).map(([ad]) => ad);
  const puan = Math.round(k.length / kurallar.length * 100);
  const sert = puan < 60;
  if (sert) toplam++; else gecen++;
  console.log((sert ? "  ! " : "  ✓ ") + "[" + puan + "%] " + m.slice(0, 110) + (k.length ? "  ← " + k.join(", ") : "  ← kural yok"));
}
console.log("--- sonuc: " + gecen + "/" + madde.length + " madde yeterli, " + toplam + " zayif ---");
if (toplam) { console.log("zayif maddeleri sayisal esik + gecerli olcum komutu ile yeniden yaz"); process.exit(1); }
