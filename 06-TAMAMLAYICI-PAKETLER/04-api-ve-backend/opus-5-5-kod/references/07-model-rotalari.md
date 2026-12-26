# 07 — Model rotalari (olculmus erisilebilirlik + is bolumu)

## 1. Bu makinede olculmus durum (19.10.2026)
OmniRoute `http://localhost:20128/v1` · `/v1/models` → **1.589 model** listeleniyor;
**calisan** rotalar:

| Model | Rota | HTTP | Not |
|---|---|---|---|
| `antigravity/claude-opus-4-6-thinking` | antigravity | **200** (3,1 sn) | calisan **tek frontier** rota |
| `antigravity/claude-sonnet-4-6` | antigravity | 200 | hizli/ucuz |
| `antigravity/gemini-3.1-flash-lite` | antigravity | 200 | en ucuz |
| `cxa/gpt-6-luna` | cxa (Codex app-server) | **503** | "Codex app-server transport is not configured (missing url or token)" |
| `openrouter/openai/gpt-6-luna` | openrouter | **401** | "User not found" |
| `openrouter/minimax/minimax-m3.1-flash:free` | openrouter | **401** | "All 1 connection(s) authentication expired" |
| `opencode/deepseek-v4.1-flash-free` | opencode | — | ucretsiz, erisilebilir |
| `opencode/minimax-m3.1-flash-free` | opencode | — | ucretsiz, erisilebilir |
| `google/gemini-4-argon` · `gemini-3.8-flash` | google | — | erisilebilir |

**Acilis cözumleri:** (1) OpenRouter baglantisini yenile → 1.589 modelin openrouter kismi
acılır (Luna dahil). (2) `cxa/*` icin Codex app-server'da url/token tanimla.

## 2. Faz bazli rotalama (olcum + deneyim)
| Faz | Model | Gerekce |
|---|---|---|
| Kapsam/plan/mimari | frontier (Opus 4.6 Thinking; varsa Opus 5.5) | uzun baglam + mimari cesaret |
| Kod yazimi | frontier | 5.610 birlestirilmis degisikligin kaynagi |
| **Denetim / ikinci goz** | **ucuz model (DeepSeek V4.1 Flash Free / MiniMax M3.1 Flash Free)** | bagimsiz goz ucuz ve hizli; iki ayri denetci ayni hatayi buldu |
| Olcum araclari | yerel (node/python) | model degil, arac |
| Kritik karar (yayin/silme/geri alma) | frontier + **olcum kaniti** | risk geri alinamaz |

## 3. Is bolumu (neden ucuz model denetci olarak daha iyi)
- Ucuz model: **okur, arar, bulur, raporlar** — hatayi **gormesi** icin yeterli.
- Pahalı model: **yazar, duzeltir, mimari kurar** — hatayi **cozmesi** icin gerekli.
- Olculmus kanit: ayni kapı hatasini (karisik manifest) **kopyanin kendi DeepSeek'i** ve
  **MiniMax M3.1 Flash** (baska ajan, baska baglam) **bagimsiz olarak** buldu; frontier
  yazar duzeltti.
- **Kural:** denetimi ucuz modele ver, duzeltmeyi guclu modele ver. Ayni modele ikisini
  birden vermeyip **bagimsiz** goz ac.

## 4. Iki model ayni hatayi bulduysa
Bu, hatanin **gercek** oldugunun gostergesidir (iki bagimsiz goz). Opisite: iki model
bulamadiysa ya da buldugu hata **yanlis pozitifse**, olcum aracini degistir — once
**olcumu** dogrula.

## 5. Model secimi kriteri (ozet)
1. Erisilebilir mi? (ilk filtre — 401/503 varsa secim anlamsiz)
2. Faza uyuyor mu? (yazma/denetim/karar)
3. Maliyet: ayni faz icin en ucuz *yeterli* model
4. Dort ulcun etkisi: **turlar**, **token**, **sure**, **birlestirilen cikti**
5. Dogrulanabilir mi? (kabul olcutu otomatik mi)
