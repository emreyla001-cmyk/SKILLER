// Bagimsiz ikinci goz paketi: inceleyici ajana verilecek hazir paket uretir.
// node ikinci-goz-paketi.js <repoKok> [--olcut <dosya>] [--not <dosya>] [--kapsam <dosya>]
const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");
const KOK = process.argv[2];
const arg = a => { const i = process.argv.indexOf(a); return i > 0 ? process.argv[i + 1] : null; };
const OLCUT = arg("--olcut"), NOT = arg("--not"), KAPSAM = arg("--kapsam");

const degisen = [];
const g = spawnSync("git", ["-C", KOK, "diff", "--name-only", "HEAD"], { encoding: "utf8" });
for (const l of String(g.stdout || "").split("\n")) if (l.trim()) degisen.push(l.trim());
const u = spawnSync("git", ["-C", KOK, "ls-files", "--others", "--exclude-standard"], { encoding: "utf8" });
for (const l of String(u.stdout || "").split("\n")) if (l.trim()) degisen.push(l.trim());

const sat = l => {
  const p = path.join(KOK, l);
  try {
    const s = fs.readFileSync(p, "utf8");
    const kod = s.split("\n").filter(x => { const t = x.trim(); return t && !t.startsWith("//") && !t.startsWith("*") && !t.startsWith("/*"); }).length;
    return { l, kod, throw: (s.match(/\bthrow\b/g) || []).length, todo: (s.match(/\b(TODO|FIXME)\b/g) || []).length };
  } catch (e) { return { l, kod: 0, throw: 0, todo: 0 }; }
};
const detay = degisen.map(sat);
const oku = f => (f && fs.existsSync(f)) ? fs.readFileSync(f, "utf8").trim() : "(verilmedi)";

console.log("# BAGIMSIZ IKINCI GOZ PAKETI");
console.log("");
console.log("## Degisen dosyalar (" + detay.length + ")");
console.log("| dosya | kod satiri | throw | TODO |");
console.log("|---|---|---|---|");
for (const d of detay.slice(0, 60)) console.log("| " + d.l + " | " + d.kod + " | " + d.throw + " | " + d.todo + " |");
if (detay.length > 60) console.log("| … +" + (detay.length - 60) + " dosya daha | | | |");
console.log("");
console.log("## Kabul olcutu");
console.log(oku(OLCUT));
console.log("");
console.log("## Kapsam disi / yapilmadi");
console.log(oku(KAPSAM));
console.log("");
console.log("## Teslim notu");
console.log(oku(NOT));
console.log("");
console.log("## Denetleyiciye istem");
console.log("Sen bagimsiz bir denetcisin. Yukaridaki dosyalari OKU. Kod yazan modelin");
console.log("kendini onaylamasina guvenme; senin gecen kanit degistirir.");
console.log("Her kabul olcutu maddesi icin: saglandi/saglanmadi + KANIT (dosya:satir, cikti).");
console.log("Bunlari ayrica ara: bos koleksiyon, null/undefined, 0/1/-1/NaN sinir degerleri,");
console.log("yetki (401 vs 403), tekrar eden istek (idempotency), yarim kalmis durum.");
console.log("Sinir testi oner. Olculemeyeni 'olcemedim' de. Karar: KABUL / KALDI + gerekce.");
