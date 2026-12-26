// REA kanit dosyasini toplulastirir (graf/modul/rol dagilimi, entrypoint, kisitlar).
const fs = require("fs");
const dosya = process.argv[2];
const ham = fs.readFileSync(dosya, "utf8");
const j = JSON.parse(ham);
const nr = j.normalized_result || {};
console.log("evidence_id: " + j.evidence_id);
console.log("konu sha256: " + ((j.subject && j.subject.digest && j.subject.digest.sha256) || "?"));
console.log("sağlayıcı: " + ((j.provider && j.provider.name) || "?") + " v" + ((j.provider && j.provider.version) || "?"));
console.log("normalized_result anahtarları: " + Object.keys(nr).join(", "));
const g = nr.graph || {};
const nodes = g.nodes || [];
console.log("graf şeması: " + g.schema + " | düğüm: " + nodes.length + " | kenar: " + (g.edges ? g.edges.length : "?"));
const kind = {}, rol = {};
const moduller = [];
for (const n of nodes) {
  kind[n.kind] = (kind[n.kind] || 0) + 1;
  const obs = (n.observations || [])[0];
  const p = (obs && obs.properties) || {};
  rol[p.semantic_role || n.kind] = (rol[p.semantic_role || n.kind] || 0) + 1;
  if (p.path) moduller.push({ path: p.path, fmt: p.module_format, imp: p.import_relationships, exp: p.export_relationships, names: (p.export_names || []).slice(0, 6) });
}
console.log("--- düğüm türleri ---");
for (const k of Object.keys(kind).sort((a, b) => kind[b] - kind[a])) console.log("   " + k.padEnd(34) + kind[k]);
console.log("--- semantic_role ---");
for (const k of Object.keys(rol).sort((a, b) => rol[b] - rol[a]).slice(0, 14)) console.log("   " + String(k).padEnd(34) + rol[k]);
console.log("--- modül sayısı: " + moduller.length + " ---");
const fmtSay = {};
for (const m of moduller) fmtSay[m.fmt || "?"] = (fmtSay[m.fmt || "?"] || 0) + 1;
console.log("   modül formatı: " + JSON.stringify(fmtSay));
const anahtar = moduller.filter(m => /main|index|entry/i.test(m.path));
console.log("--- giriş adayı modüller ---");
for (const m of anahtar.slice(0, 8)) console.log("   " + m.path + " [" + (m.fmt || "?") + "] import=" + m.imp + " export=" + m.exp + " " + (m.names || []).join(","));
const sinir = (nr.limitations || j.limitations || []).slice(0, 6);
console.log("--- kanıt kısıtları (ilk 6) ---");
for (const s of sinir) console.log("   - " + String(s).slice(0, 170));
const sg = nr.semantic_graph || nr.semanticGraph;
if (sg) {
  console.log("--- semantik graf: " + sg.schema + " | düğüm " + (sg.nodes || []).length + " | kenar " + (sg.edges || []).length + " ---");
  const sk = {};
  for (const n of (sg.nodes || [])) sk[n.kind] = (sk[n.kind] || 0) + 1;
  for (const k of Object.keys(sk).sort((a, b) => sk[b] - sk[a]).slice(0, 12)) console.log("   " + String(k).padEnd(30) + sk[k]);
}
