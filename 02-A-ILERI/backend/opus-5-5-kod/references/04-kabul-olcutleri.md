# 04 — Kabul olcutleri katalogu

Kabul olcutu = "bitti" kararinin **olculebilir** hali. Iki kaynakli: Opus 5.5'in public
istemlerindeki desenler (olculdu, `00-olcum.md` §5) ve bizim production kapilarimiz.

## 1. Temel bicim
```
Done means: <gözlemlenebilir davranis>, <olculebilir durum>, <teslim edilebilir artefakt>,
<calistirilabilirlik/uyumluluk>, <temizlik kosulu>.
```
Yasaklar ayrica liste edilir: `no emoji`, `no gradients`, `no glass panels`,
`zero console errors`, `no external libraries/assets`, `single self-contained file`.

**Olcu:** 704 istemlik korpusta "Done means" **0**; "60 fps" %9; "tek dosya" %3; dokunmatik
%5. Yani bu desen **her istemde degil**, belirli is akislarina ozgu. Kullanim yeri:
**teknik/uretim isi** (bizim projemiz). Yaratici video istemlerinde (704 korpus) desen
yok — orada "ne gorunecek" belirleyici.

## 2. Teknik/uretim isi icin katalog
| Kategori | Olcut ornegi | Nasil olceriz |
|---|---|---|
| Dogru davranis | "X girisinde Y ciktisi uretilir" | test/fixture |
| Olcum | "sure < N sn", "dosya < N KB", "hash = ..." | `scripts/parmak-izi.js`, ffprobe, sha256 |
| Hata | "konsol hatasi 0", "istisna 0" | konsol ciktisi + exit kodu |
| Performans | "60 fps", "ilk yanit < 3 sn" | profil/olcum |
| Kaynak | "harici istek 0", "bagimlilik 0" | REA `import`/`endpoint` sayimi, ag izi |
| Uyumluluk | "telefonda da calisir", "dokunmatik" | headless mobil viewport testi |
| Dagitim | "tek komutla uretilir" | build betigi + temiz kurulum denemesi |
| Sinir | "N. adimda da dogru" | modulo/limit testi |
| Bellek | "M saniyede artma yok" | heap/nesne sayisi |

## 3. Bu projeye uyarlama (Otopilot)
```
Done means:
- Hedef: <dosya/endpoint/sahne>
- Olcum: <sure | boyut | hash | test sayisi | ekran goruntusu>
- Kapilar: <kalite-denetle.js -> GECTI | npm test -> tam yesil | denetim-5x -> KABUL>
- Geri alinabilirlik: <git commit/branch>
- Kapsam disi: <bilerek birakilacaklar>
- Yapilmadi: <test edilmeyenler acikca>
```
Zorunlu son iki satir: "Kapsam disi" ve "**Yapilmadi**" — olcmemis seyi yazmiyorsun,
yaziyorsun.

## 4. Yanlis kabul olcutleri (bunlar kabul olcutu DEGILDIR)
| Yanlis | Neden |
|---|---|
| "Calisiyor" | Neyin calistigi belirsiz; komut + cikti gerekir |
| "Kaliteli kod" | Olculebilir degil |
| "Hata yok" | Hangi kosulda, hangi girdiyle? |
| "Performansli" | Esik sayisi yok |
| "Temiz" | Neyi temiz sayiyorsun? |
| "Testler gecti" | Hangi testler, kac test, tam mi? |
| "Kapsam disi birakildi" | Neyi biraktin, neden? |

## 5. Kabul olcutu yazarken yapilacak mini denetim
1. Her madde **tek cümlede gözlemlenebilir** mi? (acik cevap: hayir → yeniden yaz)
2. **Sayi** var mi? (yok → esik ekle)
3. **Hangi komut/olcum** bunu dogrular? (yok → olcum tanimla)
4. Kabul olcutu **calistirilabilir** mi? (yok → otomatiklestirilebilir hale getir)
