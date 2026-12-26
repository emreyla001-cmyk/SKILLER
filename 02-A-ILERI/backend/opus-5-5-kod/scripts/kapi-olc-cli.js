// B1'i ikinci, bagimsiz yoldan dogrular: kutuphane API'si degil, GERCEK CLI komutu.
// node kapi-olc-cli.js <kopyaKok>
const fs = require("fs");
const path = require("path");
const { spawnSync } = require("child_process");

const KOK = process.argv[2];
const TMP = path.join("C:\\Users\\EMRE\\AppData\\Local\\Temp\\opencode\\inceleme", "kap-cli-" + Date.now());
fs.mkdirSync(TMP, { recursive: true });
const BOS_ENV = path.join(TMP, "_bos.env");
fs.writeFileSync(BOS_ENV, "");
const AYAR = path.join(TMP, "_ayar-yok.json");

const SHA = "a".repeat(64);
const PROV = { provider: "ComfyUI", modelId: "sd_xl_turbo_1.0_fp16.safetensors", weightSha256: SHA,
  verification: "local_hash_matches_recorded_upstream", upstreamMatch: true };

function isKur(is, gorseller) {
  const d = path.join(TMP, is);
  for (const alt of ["Videos", "Visuals", "Voice"]) fs.mkdirSync(path.join(d, alt), { recursive: true });
  fs.writeFileSync(path.join(d, "konu.json"), JSON.stringify({ surum: 1, kanal: "@t", format: "short", dil: "en", kisiselKatki: "own take" }));
  fs.writeFileSync(path.join(d, "render-sonuc.json"), JSON.stringify({ surum: 1, is, video: "Videos/" + is + ".mp4", sureSn: 72.4, altyaziSatir: 2, anlatimBaslangicSn: 1.1, anlatimBitisSn: 69.4 }));
  fs.writeFileSync(path.join(d, "Videos", is + ".mp4"), Buffer.alloc(16));
  fs.writeFileSync(path.join(d, "Voice", "kelimeler.json"), JSON.stringify({ surum: 1, dil: "en", ses: "test", motor: "test" }));
  fs.writeFileSync(path.join(d, "ticari-haklar.json"), JSON.stringify({ reviewedBy: "t", reviewedAt: "2026-10-19", assets: [
    { category: "narration", engine: "test", asset: "test-asset", license: "xxx", commercialUse: true, reference: "self-attested:original", evidence: "x".repeat(40) },
    { category: "visual-model", asset: "test-asset", provider: "ComfyUI", modelId: "sd_xl_turbo_1.0_fp16.safetensors", modelSha256: SHA, license: "xxx", commercialUse: true, reference: "https://example.invalid/l", evidence: "x".repeat(40) },
  ] }));
  fs.writeFileSync(path.join(d, "altyazi.srt"), "1\n00:00:01,147 --> 00:00:03,016\nYou are not lazy.\n\n2\n00:00:03,016 --> 00:00:04,231\nProcrastination is not\n");
  fs.writeFileSync(path.join(d, "yayin.json"), JSON.stringify({ surum: 1, is, uyum: { beyanHatirlatma: "sentetik" } }));
  fs.writeFileSync(path.join(d, "YAYIN-PAKETI.md"), "- sentetik icerik kutusunu isaretle\n");
  fs.writeFileSync(path.join(d, "Visuals", "manifest.json"), JSON.stringify({ surum: 1, sahneler: [{ no: 1, gorseller }] }));
}

function cliCalistir(is) {
  const r = spawnSync(process.execPath, ["kalite-denetle.js", is], {
    cwd: KOK, encoding: "utf8",
    env: Object.assign({}, process.env, { OTOMASYON_URETIM: TMP, OTOMASYON_ENV_DOSYASI: BOS_ENV, OTOMASYON_AYAR_DOSYASI: AYAR })
  });
  const kalite = path.join(TMP, is, "kalite.json");
  let haklar = "kalite.json YOK", durum = "?";
  if (fs.existsSync(kalite)) {
    const j = JSON.parse(fs.readFileSync(kalite, "utf8"));
    durum = j.durum;
    const h = (j.kontroller || []).find(k => k.kod === "haklar");
    haklar = h ? h.durum : "haklar kapisi yok";
  }
  const satir = String(r.stdout || "").split("\n").find(l => /Ticari varlık hakları/.test(l)) || "(ciktida satır yok)";
  console.log(is + "  | cikis_kodu=" + r.status + " | kalite.json=" + durum + " | haklar=" + haklar);
  console.log("    CLI: " + satir.trim().slice(0, 200));
}

const ai = p => Object.assign({ dosya: "001-uretilen/01.png", kaynak: "uretim", lisansKodu: "ai" }, p ? { modelProvenance: p } : {});
isKur("A-karisik", [ai(PROV), ai(null)]);
isKur("B-tek-kanitsiz", [ai(null)]);
isKur("C-uzak-kimliksiz", [{ dosya: "001-uretilen/01.png", kaynak: "uretim", lisansKodu: "ai", modelProvenance: { provider: "Pollinations", modelId: null, weightSha256: null, verification: "provider_model_not_reported" } }]);
isKur("D-temiz", [ai(PROV)]);
for (const is of ["A-karisik", "B-tek-kanitsiz", "C-uzak-kimliksiz", "D-temiz"]) cliCalistir(is);
fs.rmSync(TMP, { recursive: true, force: true });
console.log("gecici klasor temizlendi");
