// Istem uretici: korpustan turetilmis 6 yuva + 4 gorev tipi sablonu.
// node istem-uretici.js <gorevTipi> --hedef "..." --cikti "..." --olcut "..." --yasak "..." --olcum "..." --kapsam-disi "..."
const args = {};
for (let i = 2; i < process.argv.length; i++) {
  const a = process.argv[i];
  if (a.startsWith("--")) { const k = a.slice(2); const v = (process.argv[i + 1] || "").startsWith("--") ? "" : process.argv[++i]; args[k] = v; }
}
const T = process.argv[2];
const SAB = {
  "yeni-modul": {
    giris: "Yeni bir <modul> ekle: <hedef>",
    kural: ["Modul tek sorumluluklu olsun; giris dosyasi is mantigi tasimasin.",
      "Bagimlilik yonu tek yonlu olsun; dongu import olmasin.",
      "Dosya <400 kod satiri olsun."],
    dogrulama: ["Hedef testler + tam test paketi yesil olsun.",
      "Yapisal parmak izi (scripts/parmak-izi.js) yeni modulu gostermeli.",
      "Bagimsiz ikinci goz bulgulari kapali olsun."],
    teslim: "Commit + teslim notu (templates/teslim-notu.md)."
  },
  "refactor": {
    giris: "Mevcut <kapsam> yapisini <hedef> bicimine gore yeniden duzenle",
    kural: ["Hicbir davranis degismesin; degisim yalnizca yapisal olsun.",
      "Public API (disa acik imzalar) degismesin.",
      "Dosya sayisi ve boyutu hedeflenen yone dogru gitsin."],
    dogrulama: ["Once ve sonra ayni test paketi yesil olsun.",
      "Davranis farki olmadigi testlerle kanitlansin.",
      "Etki analizi (change-impact) yapilmis olsun."],
    teslim: "Once/sonra olcumu + commit + teslim notu."
  },
  "hata-duzeltme": {
    giris: "<belirti> hatasini <kok neden> duzelt",
    kural: ["Once hatayi yeniden uret (deterministik ise tercih et).",
      "Yamayla gizleme; kok nedeni duzelt.",
      "Ayni sinif hatayi 2. denemede tekrarlarsan yaklasimi degistir."],
    dogrulama: ["Yeniden uretim kaniti (hata ciktisi) eklensin.",
      "Duzeltme sonrasi hata gitmis ve yan etim dogmamis olsun.",
      "Sinir degeri de test edilsin."],
    teslim: "Kok neden + yeniden uretim kaniti + commit + teslim notu."
  },
  "ozellik": {
    giris: "<hedef> ozelligini ekle: <cikti>",
    kural: ["Ozellik geriye donuk uyumlu olsun; mevcut API bozulmasin.",
      "Yeni dosya ESM olsun (mevcut CommonJS dosyalari haric).",
      "Arayuz metinleri tutarli olsun (bkz. css-kurallari / html-kurallari)."],
    dogrulama: ["Kabul olcutunun her maddesi icin kanit (komut ciktisi).",
      "Tam test paketi yesil olsun.",
      "Ekran goruntusu / cikti ornegi eklensin."],
    teslim: "Kabul olcutu + kanit + commit + teslim notu."
  }
};
const s = SAB[T];
if (!s) { console.error("Bilinmeyen gorev tipi. Secenekler: " + Object.keys(SAB).join(", ")); process.exit(1); }
const y = (a, v) => v ? "\n" + a + ": " + v : "";
const cikti =
  "HEDEF: " + (args.hedef || "<tek cumle, ne cikacak>") +
  y("CIKTI", args.cikti) +
  y("KAPSAM DISI", args["kapsam-disi"]) +
  "\n\nKURALLAR:\n" + s.kural.map((r, i) => "  " + (i + 1) + ". " + r).join("\n") +
  "\n\nDone means:\n" + (args.olcut ? "  - " + args.olcut : "  - <olculebilir bitis kriteri>") +
  "\n" + (args.yasak ? "  Yasaklar: " + args.yasak : "  Yasaklar: zero console errors | TODO birakma | disari veri yazma") +
  "\n\nDOGRULAMA:\n" + s.dogrulama.map(r => "  - " + r).join("\n") +
  (args.olcum ? "\n  - " + args.olcum : "") +
  "\n\nTESLIM: " + s.teslim +
  "\nIzin gereken noktalar: yayin/silme/geri alma — insan onayi." + "\n";
console.log(cikti);
