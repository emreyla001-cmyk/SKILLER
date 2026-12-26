// Model erisilebilirlik probu: hangi rotalar gercekten cagrilabilir?
// node erisilebilirlik.js [omnirouteBase]
const fs = require("fs");
const BASE = (process.argv[2] || "http://localhost:20128/v1").replace(/\/$/, "");
const ANAHTAR_YOL = "C:\\Users\\EMRE\\.config\\opencode\\omniroute.key";
let anahtar = "";
try { anahtar = fs.readFileSync(ANAHTAR_YOL, "utf8").trim(); } catch (e) { }
const DENE = [
  "antigravity/claude-opus-4-6-thinking",
  "antigravity/claude-sonnet-4-6",
  "cxa/gpt-6-luna",
  "openrouter/openai/gpt-6-luna",
  "openrouter/minimax/minimax-m3.1-flash:free"
];
(async () => {
  console.log("=== MODEL ERISILEBILIRLIK (" + BASE + ") ===");
  if (!anahtar) { console.log("anahtar dosyasi yok/okunamadi: " + ANAHTAR_YOL); }
  try {
    const r = await fetch(BASE + "/models", { headers: { Authorization: "Bearer " + anahtar } });
    const j = await r.json();
    const ids = (j.data || []).map(x => String(x.id));
    console.log("liste: HTTP " + r.status + " | model sayisi " + ids.length);
    const rotalar = [...new Set(ids.map(i => i.split("/").slice(0, 2).join("/")))];
    console.log("rota sayisi: " + rotalar.length + " (ilk 12: " + rotalar.slice(0, 12).join(", ") + ")");
  } catch (e) { console.log("liste HATASI: " + (e && e.message)); }
  console.log("--- canli 8-token denemeleri ---");
  for (const m of DENE) {
    const t0 = Date.now();
    try {
      const r = await fetch(BASE + "/chat/completions", {
        method: "POST",
        headers: { "Content-Type": "application/json", Authorization: "Bearer " + anahtar },
        body: JSON.stringify({ model: m, messages: [{ role: "user", content: "Tek kelime: HAZIR" }], max_tokens: 8 })
      });
      const txt = await r.text();
      let o = "HTTP " + r.status + " " + Math.round(Date.now() - t0) + "ms";
      try { const jj = JSON.parse(txt); o += jj.choices ? "  icerik=" + String(jj.choices[0].message.content).slice(0, 40) : "  " + JSON.stringify(jj.error || jj).slice(0, 120); } catch (e) { o += " " + txt.slice(0, 100); }
      console.log((r.status === 200 ? "  ✔ " : "  ✘ ") + m + " -> " + o);
    } catch (e) { console.log("  ✘ " + m + " -> ISTEK HATASI: " + (e && e.message)); }
  }
})();
