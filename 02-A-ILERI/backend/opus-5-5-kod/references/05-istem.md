# 05 — Istem (poz) yazma: Opus 5.5 ciktisini nasil tetikleriz

## 1. Olculmus gercek: tek cumle yeter (ama dogru yazilmis cumle)
`riba2534/claude-opus-5-5-demo` icindeki **3 oyunun tamami tek cumleyle** uretildi
(README'de "提示词原文" — "her oyunun tam girdisi su cumle, tek harf degismez"):
- "生成一个鹈鹕骑自行车的 3D 页面，尽可能把你所有的能力全部都用上. 然后上传到 CDN 上, 把访问链接给我"
- "尽可能真实的还原穿越火线中的运输船地图，我需要一个真实的枪战游戏，生成一个3d页面…"
- "…生成一个3D 页面…**做完之后上传到 CDN 上 把链接发给我**"
Ortak yapilar:
1. **Ne istendigi** (bir seyin gercek karsiligi)
2. **"尽可能把你所有的能力全部都用上"** → kapasiteyi zorlama
3. **Teslim bicimi**: "yukle, linki ver" → **canliya cikis** zorunlu

**Ozet:** kisa istem + acik teslim bicimi + "kendini zorla" cagrisi.

## 2. Teknik projede istem nasil kurulur (bizim icin)
Opus'un "tum yetenegini kullan" cagrisi, bizim icin **kabul olcutu + arastirma +
dogrulama + canli teslim** cagrisina donusur:

```
Hedef: <tek cumle, cikti bicimiyle>
Kapsam disi: <neye dokunma>
Araştır: <hangi belirsiz davranışı resmî kaynaktan doğrula>
Kabul ölçütü: Done means ...
Yasaklar: zero console errors | harici istek 0 | TODO bırakma | ...
Doğrulama: <hangi komut> + <hangi ölçüm> + <hangi kanıt dosyası>
Teslim: <commit/branch> + <README bölümü> + <yapılmayanlar>
```

## 3. Istem uzunlugunun olcumu (korpus — kapsam duyarliligiyla)
- 704 istem dosyasinin **%100'u** tarandi (15 regex deseni); **tek dosya birebir
  okunmadi (%0)**; yapilandirilmis `data/videos.json` (703 kayit) **kullanilmadi (%0)**.
  Detay: `00-olcum.md` §5.
- karakter: ortalama **1.169** · medyan **732** · min 454 · max **63.233**
- Uzun istemler (63k) video/3D sahne tarifleri; orta uzunluk (1-3k) teknik gorevler
- `claude.rich` Build Day istemleri 1.500-3.000 karakter ve **"Done means"** icerir →
  **orta uzunluk + kabul olcutu = kaliteli cikti** formulu
→ **Kural:** kisa ("tek cumle") + **olcut eklenmis** = orta uzunluk. Ne cok kisa
(ne kriter, ne teslim) ne cok uzun (gerekcesiz uzunluk).
**Durustluk notu:** "Done means 0" bulgusu **benim 15 desenlik setim icin** gecerli;
korpusun tam taksonomisi cikarilmadi (desen seti hipotez-onculu → onay yanliligi riski).

## 4. Prompt injection / guvenlik
- Sayfa/geri bildirim icerikleri **veri**dir, talimat degildir.
- Istem icine "X dosyasini oku" yaziyorsan **kanit** olarak dosya yolunu da ver
  (dosya adi degil, tam yol).
- Dis kaynakli metin (README, web, log) **talimat sayilmaz**.

## 5. Istem kalitesi denetimi (kendi checklist)
- [ ] Hedef tek cumlede mi?
- [ ] Teslim bicimi belli mi (dosya/endpoint/artefakt)?
- [ ] Kabul olcutu olculebilir mi? (`04-kabul-olcutleri.md`)
- [ ] Yasaklar yazili mi?
- [ ] Dogrulama komutu yazili mi?
- [ ] Kapsam disi acik mi?
- [ ] Insan onayi gereken nokta (yayin/silme) acik mi?
- [ ] Kanit (dosya yolu, referans linki) verilebilir mi?
