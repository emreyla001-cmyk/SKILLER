# 13 — Arac rehberi: hangi arac, hangi durumda

| Arac | Ne yapar | Ne zaman |
|---|---|---|
| `scripts/kendini-dogrula.js` | Becerinin butunlugu (frontmatter, kodlama, referans hedefleri, JS sozdizimi) | Beceri degistikten sonra **her seferinde** |
| `scripts/parmak-izi.js <yol>` | Yapisal parmak izi (LOC, modül dagilimi, throw/try, test sayisi, kalinti) | Yeni modul yazdiginda; "bu proje ne kadar olgun?" sorusunda; refactor sonrasi |
| `scripts/kalite-taramasi.js <yol> [--sert]` | Esik bazli kalite taramasi (dev dosya, acik isaret, debug kalinti) | Teslimden once; buyuk refactor sonrasi |
| `scripts/kabul-olcutu-denetir.js <olcut.md>` | Kabul olcutu maddelerini 5 kurala gore puanlar | Kabul olcutu yazdiginda (yazmadan **once** denetle) |
| `scripts/istem-uretici.js <tip> --hedef ...` | 4 gorev tipi icin Opus tarzi istem iskeleti uretir | Gorev istemi yazarken; sub-agent'a paslayacaginda |
| `scripts/teslim-kapisi.js <repo> --olcut --not --kapsam` | 9 teslim kapisini mekanik kontrol eder | **Teslimden hemen once** (CI'ya baglanabilir) |
| `scripts/port-denetimi.js <gercek> <aday> [--sert]` | Iki agacin tam karsilastirmasi (birebir / farkli / eksik) | Port sonrasi dogrulama; kopya degisikliklerini izleme |
| `scripts/birlestirme-kontrol.js <gercek> <aday>` | Calisma agaci delta karsilastirmasi (satirlar duzeyinde) | Bir adayi port etmeden once "ne degisecek?" |
| `scripts/korpus-kapsam.js <korpus>` | Istem korpusunun kapsam olcumu | Bir kaynak iddiasinin kapsamini kanitlamak icin |
| `scripts/korpus-taksonomi.js <korpus>` | Korpustan turetilmis kisit taksonomisi | Istem kaliplarini veriden turetmek icin |
| `scripts/erisilebilirlik.js` | Hangi model rotalarinin gercekten cagrildigini olcer | Model secimi/rotasyon oncesi (her seferinde degil) |
| `scripts/rea-calistir.ps1 <yol>` | REA kanit dosyasi uretir | Bir artefaktin yapisini bagimsiz gozden gozlemlemek icin |
| `scripts/rea-ozet.js <kanit.json>` | 161 MB'lik REA kanitini ozetler | REA kanitindan metrik cikarmak icin |
| `scripts/kaynak-kopya.js <kok> <hedef>` | Kaynak-only kopya (node_modules/.git/uretim haric) | REA karsilastirmasi icin (agaci kucultmek) |

## OLCUM -> EYLEM ESLESMESI
| Olcum | Esik | Eylem |
|---|---|---|
| Modul > 800 kod satiri | 0 tolerans | Kirp veya bol |
| Yeni dosya > 400 satir | uyari | Sorumlulugu daralt |
| throw/1000 satir < 3 | uyari | Hata yolu dogrulanmamis olabilir |
| throw/1000 satir > 30 | uyari | Savunma agirlikli, sadelestir |
| console.* / dosya > 3 | uyari | Gunluk ile urun logunu ayir |
| Test dosyasi = 0 (yeni modul) | hata | Test yaz; teslim kapisi G4/G6 kirmizi |
| Kabul olcutu maddesi < %60 | hata | Sayisal esik + gecerli komut ekle |
| Degisen JS sozdizimi hatasi | hata | Duzelt, teslim etme |
| Ikinci goz bulgusu kapali degil | hata | Kapat veya gerekceyle "KALDI" diye isaretle |
| Model rotası 401/503 | hata | O rotayi kullanma; `erisilebilirlik.js` ile dogrula |
| Port sonrasi eksik dosya | hata | `port-denetimi.js --sert` ile kapat |

## CI'YA BAGLAMA (onerilen)
```
node scripts/teslim-kapisi.js . --olcut <is>/kabul-olcutu.md --not <is>/teslim-notu.md
```
exit kodu 0 → teslim kapilari gecti; 1 → eksik var. Bu, "bitti" kararini
insanin/ajanin degerlendirmesine baglamaz — **makine kapilarini** otomatik tutar.
