# 09 — Kaynaklar (guvenilirlik katmanlariyla)

**Katman 1 — Uretici birincil (Anthropic):** pazarlama iddiasi olabilir ama olcum
metodolojisi verilir. `anthropic.com/claude-opus-5-5` (22.09.2026) · Claude Opus 5.5
System Card (PDF) · `platform.claude.com/docs/en/models/opus-5-5/overview` (fiyat, ctx,
effort, breaking changes).
**Katman 2 — Bagimsiz olcum:** `huggingface.co/datasets/gamlin/deepseek-v41-flash-h200-vs-opus-benchmarks`
(aynı harness, gerçek loglar, 27.09.2026) · Vals AI eşleştirilmiş benchmark tabloları ·
`deepseek-ai/DeepSeek-V4.1-Flash` model kartı (kendi benchmarkları, `reasoning_effort` 1-100).
**Katman 3 — Topluluk / yaratici (artefakt kaynagi):**
- `github.com/riba2534/claude-opus-5-5-demo` — 3 oyun, Opus 5.5 çıktısı, **README'de modelin kendi çalışma yöntemi** (araştırma/soak/sub-agent incelemesi/NaN yeniden üretimi/dagitim)
- `github.com/miaai-lab/Claude-Opus-5.5-100-HTML-Files` — 100 tek dosya HTML
- `github.com/yihui-dev/awesome-opus5-5-videos` — 704 istem + prompt korpusu istatistiği
- `github.com/magiccreator-ai/awesome-claude-opus-5-5-demos` — 24 vaka (atıf ve uyarılarla)
- `claude.rich/demos` — 4 tam istem + süre/tur ölçümü
- `skilloop.dev/showcase` — 241 vaka dizini · `ohmyopus.com` — 207 vaka
- `note.com/tank_ai/n/n62e7b5951049` — 6 proje/5 gün, "kuralları skill'e sabitleme" notu
**Katman 4 — Tartisma/iddia (kalite ölçümü YOK):** X `EngMoElgaraihy` 19.10.2026 → kaynak
video "DeepSeek V4.1 Flash v2 Matches Opus 5.5 for 90% LESS?" (World of AI, 17.10.2026).

## Yeniden dogrulama nasil yapilir
| Kaynak | Dogrulama komutu |
|---|---|
| REA kaniti | `scripts/rea-calistir.ps1 <yol>` → `scripts/rea-ozet.js <kanit.json>` |
| Yapisal parmak izi | `scripts/parmak-izi.js <yol>` |
| Calisma agaci karsilastirmasi | `scripts/birlestirme-kontrol.js <gercekRepo> <adayKopya>` |
| Model erisilebilirligi | `curl -s -H "Authorization: Bearer $KEY" http://localhost:20128/v1/models` + 8 tokenlik istek |
| Hugging Face upstream hash | `https://huggingface.co/api/models/<repo>/tree/<rev>` → `lfs.oid` |
| Opus 5.5 fiyat/ctx | `platform.claude.com/docs/en/models/opus-5-5/overview` |

## Bilinen bosluklar (acikca)
- Opus 5.5'in **ic mekanizmasi** (RL, egitim verisi, mimari) kamuya acik **degil** →
  buradaki her kural gozlenen cikti davranisindan turetildi.
- Tweet'in **kalite** iddiasi **olculmedi** (kod/diff/test/rubric yok, N=1).
- Istem korpusu: **%100 dosya taramasi** (704/704, 15 regex deseni) ama
  **%0 birebir semantik okuma** ve **`data/videos.json` (703 kayit) %0 kapsam**;
  desen seti **hipotez-onculu** (korpus okunmadan secildi) → **onay yanliligi riski**
  acik. Tam taksonomi + kategori/etiket dagilimi **yapilmadi**.
- 100-HTML korpusu REA ile analiz edilmedi (kendi metrigiyle olculdu).
- Opus 5.5 bu makinede **cagrilamiyor** → becerinin etkisi modelde degil kuralda;
  kanit **A/B olcumuyla** alinmali.
