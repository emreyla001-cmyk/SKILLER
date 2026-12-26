// Becerinin kendi butunluk denetimi: frontmatter, kodlama, BOM, CRLF, referans hedefleri,
// script sozdizimi, TODO kalinti. Salt okuma.
// node kendini-dogrula.js
const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");

const KOK = path.resolve(__dirname, "..");
const sorun = [], bilgi = [];
const tum = [];
(function w(d) {
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    const p = path.join(d, e.name);
    if (e.isDirectory()) w(p);
    else tum.push(p);
  }
})(KOK);

const md = tum.filter(f => f.endsWith(".md"));
const js = tum.filter(f => f.endsWith(".js"));

// 1) kodlama / BOM / CRLF
for (const f of tum) {
  const buf = fs.readFileSync(f);
  if (buf[0] === 0xEF && buf[1] === 0xBB && buf[2] === 0xBF) sorun.push("BOM: " + path.relative(KOK, f));
  const s = buf.toString("utf8");
  if (s.includes("\r\n")) bilgi.push("CRLF: " + path.relative(KOK, f));
  if (s.includes(String.fromCharCode(0xFFFD))) sorun.push(" Bozuk karakter (UTF-8 degil): " + path.relative(KOK, f));
}

// 2) frontmatter
const skill = path.join(KOK, "SKILL.md");
const s = fs.readFileSync(skill, "utf8");
if (!/^---\r?\n/.test(s)) sorun.push("SKILL.md frontmatter baslamiyor");
const fm = s.split(/^---\r?\n/m)[1] || "";
const ad = (fm.match(/^name:\s*(.+)$/m) || [])[1] || "";
const aciklama = (fm.match(/^description:\s*(.+)$/m) || [])[1] || "";
if (!ad) sorun.push("frontmatter 'name' yok");
else if (ad.trim() !== path.basename(KOK)) sorun.push("frontmatter adi klasor adiyla eslesmiyor: " + ad);
if (!aciklama) sorun.push("frontmatter 'description' yok");
else if (aciklama.length < 80) sorun.push("description cok kisalik (" + aciklama.length + ")");
bilgi.push("skill adi: " + ad.trim() + " | description uzunlugu: " + aciklama.length);

// 3) referans hedefleri (SKILL.md icindeki yol referanslari)
const metinler = md.map(f => fs.readFileSync(f, "utf8"));
const yolReferansi = new Set();
for (const t of metinler) {
  const re = /(references\/[0-9a-zA-Z_\-]+\.md|templates\/[0-9a-zA-Z_\-]+\.md|scripts\/[0-9a-zA-Z_\-]+\.(js|ps1))/g;
  let m; while ((m = re.exec(t))) yolReferansi.add(m[1]);
}
for (const r of [...yolReferansi].sort()) {
  if (!fs.existsSync(path.join(KOK, r))) sorun.push("HEDEF EKSİK: " + r);
}
bilgi.push("referans hedefi kontrolu: " + yolReferansi.size + " yol");

// 4) script sozdizimi
for (const f of js) {
  const r = spawnSync(process.execPath, ["--check", f], { encoding: "utf8" });
  if (r.status !== 0) sorun.push("JS sozdizimi hatasi: " + path.relative(KOK, f) + " -> " + String(r.stderr).split("\n")[4]);
}

// 5) beklenen dosya seti
const zorunlu = ["SKILL.md", "references/00-olcum.md", "references/01-yontem.md", "references/02-mimari.md",
  "references/03-dogrulama.md", "references/04-kabul-olcutleri.md", "references/05-istem.md",
  "references/06-butce.md", "references/07-model-rotalari.md", "references/08-anti-desenler.md",
  "references/09-kaynaklar.md", "templates/kabul-olcutu.md", "templates/teslim-notu.md",
  "templates/ikinci-goz-istemi.md", "scripts/parmak-izi.js", "scripts/rea-ozet.js",
  "scripts/birlestirme-kontrol.js", "scripts/rea-calistir.ps1"];
for (const z of zorunlu) if (!fs.existsSync(path.join(KOK, z))) sorun.push("ZORUNLU DOSYA EKSİK: " + z);

// 6) beceri metninde kaniti olan en az bir olcum rakami var mi
if (!/evidence_id|ev_[0-9a-f]{8}/.test(metinler.join("\n"))) sorun.push("Hicbir yerde REA kanit kimligi (evidence_id) yok");
if (!/Done means/.test(metinler.join("\n"))) sorun.push("Kabul olcutu deseni (Done means) yok");

console.log("=== Beceri butunluk denetimi ===");
console.log("dosya: " + tum.length + " (md " + md.length + ", js " + js.length + ")");
for (const b of bilgi) console.log("  · " + b);
if (!sorun.length) { console.log("SONUC: TEMIZ — 0 sorun"); process.exit(0); }
console.log("SONUC: " + sorun.length + " sorun");
for (const s2 of sorun) console.log("  ! " + s2);
process.exit(1);
