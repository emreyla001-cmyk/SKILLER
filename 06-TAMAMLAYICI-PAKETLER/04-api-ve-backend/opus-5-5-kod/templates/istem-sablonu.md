# Istem Sablonu (korpusdan turetilmis 6 yuva)

Korpustan cikan kaliplara dayanir (`references/12-korpus-taksonomisi.md` §3-4).
**Sira onemli:** yasak once, cikti bicimi, degismez form, teknik kisit, etkilesim
dogrulamasi, dogrulama komutu.

```
HEDEF: <tek cumle: ne cikacak>
CIKTI: <tek dosya | <modul> | <endpoint> — <bicim/boyut>
YASAK: <Banned: … | no … | TODO birakma | disari veri yazma>
DEGISMEZ FORM: <hangi ozelligin her zaman dogru kalacagi>
TEKNIK KISIT: <hangi altyapinin kullanilmayacagi: timers, global state, harici ag …>
ETKILESIM DOGRULAMASI: <hangi gercek girdiyle dogrulanacak>
DOGRULAMA KOMUTU: <tam komut + neye bakilacak>

Done means:
- <olculebilir bitis kriteri>
- <sayisal esik>

KAPSAM DISI: <neye dokunma>
TESLIM: <commit + teslim notu>
Izin gereken noktalar: yayin/silme/geri alma — insan onayi
```

## Ornek (hata duzeltme — bizim gercek bir isimizden)
```
HEDEF: Karisik manifestte AI gorselinin provenanssiz kalmasi nedeniyle hak kapisinin
       yanlis acmasi.
CIKTI: tek dosya degisikligi (lib/kalite-kapisi.js) + 1 regresyon testi
YASAK: Banned: kapinin yalniz "model listesi bos" durumunda kapanmasi; ayni API'de
       ikinci bir kural; TODO birakma; disari veri yazma
DEGISMEZ FORM: provenansli AI gorseli olan islerde kapı GECTI kalmali
TEKNIK KISIT: mevcut hak kaydi semasi (provider/modelId/modelSha256) degismeyecek
ETKILESIM DOGRULAMASI: gercek `node kalite-denetle.js <is>` ciktisi: karisik manifest
       KALDI yazacak, temiz manifest GECTI yazacak
DOGRULAMA KOMUTU: node scripts/kapi-olc-cli.js <kopya>  (4 senaryo: karisik/tek/uzak/temiz)

Done means:
- Karisik manifest KALDI doner ve kalite.json bunu yazar
- Temiz manifest GECTI yazmaya devam eder
- Tam test paketi yesil kalir (node --test test/kalite-kapisi.test.js)
```
