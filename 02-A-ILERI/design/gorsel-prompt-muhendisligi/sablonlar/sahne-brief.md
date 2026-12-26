# Sahne Brief — doldurulabilir şablon

Kullanım: her satır bir karardır. Boş bırakılan satır = modelin rastgele dolduracağı alan.
Tek kare için 8 blok yeter; seri/video için §7 çapa bloğu zorunlu.

```text
[KULLANIM]     kapak | web hero | ürün | eğitim | sahne karesi | ...
[ÇAPA]         (seri ise) değişmeyen tanım: yaş, saç, yüz, kıyafet kesimi/rengi, mekân mimarisi,
               palet + ışık cümlesi — birebir tekrar edilir

1 KONU         tek özne; ağırlık merkezi, omuz yönü, el, bakış, yüz kası, doku
2 EYLEM        tam olarak ne yapıyor; çevreyle teması (sıçrama, nem, gölge)
3 ORTAM        yer · zaman · hava · zemin malzemesi · sıcaklık/yükseklik
               ön plan: … | orta plan: … | arka plan: …
4 IŞIK         yön · sertlik (hard/soft) · kaynak · sıcak-soğuk kontrast (K) · rim var mı
               partikül: sis | toz | duman | sprey | buhar | yok
5 LENS/KADRAJ  ölçek (EWS/wide/MS/MCU/CU) · açı (eye/low/high/dutch) · lens (mm) · DoF
               video ise hareket: başlangıç → tetik → bitiş
6 PALET/DOKU   renk sıcaklığı · malzeme mikro detayı · gren/tane
7 STİL ÇAPASI  kesin tür (cinematic photo | illustration | ...) · süreklilik notu
8 NEGATİF     metin/yazı · filigran · fazla parmak · plastik cilt · ... 

KORUNACAKLAR   (düzenleme ise) değişmemesi gerekenler
KAÇINILACAKLAR istenmeyen nesne/doku/efekt
```

Teslim kaydı (üretim varsa):

```text
dosya:        final.png (ölçülen: WxH, format, alfa var/yok)
yol:          <tam yol>
yöntem:       yerel-model | cli-api | deterministic-edit
model/ağırlık: ad + SHA-256 (yerel) | sağlayıcı + şart URL'si + tarih (API)
istem:        <birebir>
negatif:      <birebir>
seed:         <varsa> | sağlanmadı
varyantlar:   n üretildi, seçim nedeni
kontrol:      kadraj · kırpma · yazı · alfa · doku (gözle + ölçümle)
```
