# Sahne Kurgusu — 6 Katmanlı Teknik Mimari

Bu belge, "güzel bir resim olsun" seviyesindeki istemi **yönetmenlik/sanat yönetmenliği** seviyesine
çıkaran katmanlı sahne mimarisini tanımlar. `SKILL.md` §1'deki 8 bloklu istem şablonunun
**derinleştirilmiş halidir**: 8 blok "neyi yazacağını" söyler, bu belge "her bloğun içine hangi
teknik kararların gireceğini" söyler.

**Kaynak:** Gemini sahne kurgusu aktarımı (2026-11-22) + ChatGPT `Gorsel-Yetenegi-Kapsami`
paketi (`02-is-akisi-ve-prompt.md`, `04-kalite-haklar-ve-teslim.md`) + bu depodaki SDXL
ölçümleri. Üçü çeliştiğinde **ölçüm** kazanır (bkz. §9).

---

## 0. Neden tek cümle yetmiyor

Tek cümlelik istem, modelin boşlukları rastgele doldurmasına izin verir. 6 katman, boşlukları
kapatmaz — **boşlukları görünür** yapar: hangi kararı verdiğini bilirsin, hangisini vermediğini de.

| Katman | Karar | İstemde karşılığı (8 blok) |
|---|---|---|
| 1. Çekim ölçeği ve kadraj | İzleyici ne kadar uzakta, hangi göz hizasında | [5 LENS/KADRAJ] |
| 2. Kamera optiği ve hareket | Odak derinliği, lens karakteri, hareket vektörü | [5] + video ise ayrı hareket cümlesi |
| 3. Öznenin fiziksel durumu | Duruş, ağırlık merkezi, jest, ifade, doku | [1 KONU] + [2 EYLEM] |
| 4. Mekân ve derinlik katmanları | Ön/orta/arka plan, mekânın işlevi, fizik | [3 ORTAM] |
| 5. Işık fiziği ve atmosfer | Yön, sertlik, renk sıcaklığı kontrastı, partikül | [4 IŞIK] + [6 PALET] |
| 6. Stil ve süreklilik çapaları | Görsel dil + sahneler arası değişmeyenler | [7 STİL ÇAPASI] + [8 NEGATİF] |

---

## 1. Çekim ölçeği ve kadraj

| Ölçek | Ne gösterir | Ne zaman |
|---|---|---|
| EWS / establishing | Mekânın ölçeği, coğrafya, karakterin çevredeki küçüklüğü | Bölüm açılışı, yalnızlık |
| Wide / full | Bedenin tamamı + çevreyle ilişkisi | Aksiyon, mekân kurma |
| MS / MCU | El hareketi, beden dili, duygu geçişi dengesi | Diyalog, karar anı |
| CU / ECU | Gözdeki yansıma, ter damlası, metaldeki çizik, kumaş lifi | Mikro gerilim, ipucu |

**Açı ve yükseklik:** eye-level (empati) · low angle (baskınlık, tehdit; arka planda gökyüzü/tavan
payı artar) · high angle (savunmasızlık, kuşatılma; zemindeki örüntü görünür) · dutch (gerilim,
dengesizlik, hazırlıksız yakalanma).

Kural: açı **duygu** taşır, süs değildir. Duygu istemiyorsan eye-level'da kal.

## 2. Optik ve hareket

| Lens | Etki | Ne zaman |
|---|---|---|
| 24–35 mm geniş | Mekân derinliği artar, ön-arka mesafe büyür | Mekân anlatmak, baskı/klostrofobi tersi |
| 50–85 mm ve üzeri | Arka plan sıkışır, özne kalabalıktan ayrılır | Portre, izolasyon |
| Sığ alan derinliği (shallow DoF) | Netlik yalnız göz/kritik nesnede; ön-arka yumuşak | Dikkat kilitleme, bokeh |

**Hareket (video) tek fiille yazılmaz.** `başlangıç → eylem → bitiş` yazılır:

> "Kamera sabit başlar; karakter feneri kaldırınca yavaşça sağa kayar (slow pan right) ve
> koridorun sonundaki kapıda durur."

Bu üç parçalı yazım, modelin hareketi tahmin etmesini engeller: nerede başladığı, neyin
tetiklediği ve nerede bittiği ayrı ayrı bilinir.

## 3. Öznenin fiziksel durumu

Özne tarifi **anatomik ve fiziksel** olur: ağırlık merkezi hangi bacakta, omuz hangi yöne dönük,
eller ne yapıyor, bakış nereye kilitli, yüz ifadesi hangi kastta. "Yorgun ve tetikte" gibi iki
sıfat, "göz kapakları düşük, çene hafif öne, sağ el kabzada, ağırlık arka ayakta" cümlesinden
daha zayıftır — ikincisi çizilebilir.

**Çelişki uyarısı:** yüz ifadesi istiyorsan yüzü kapatan öğe (kapüşon, maske, kask) ile birlikte
"eyelids low, chin forward" yazmak çelişkidir; model kapüşonu seçer, ifade kaybolur. Ya kapüşon
"hood down / face visible" diye açılır ya da ifade yerine silüet/servi duruşu tarif edilir.

## 4. Mekân, mimari ve derinlik

Mekân dekor değil, **fiziksel koşul** taşır: zemin malzemesi (ıslak arnavut kaldırımı = yansıma),
hava (sis, toz, buhar), sıcaklık (soğukta nefes buharı), yükseklik (merdiven, tavan).

Üç katman kuralı — kare düz duvar değil, tiyatro sahnesidir:

| Katman | İçerik | İşlev |
|---|---|---|
| Ön plan | Bulanık dal, korkuluk, mum, kapı çerçevesi | Çerçeveleme, derinlik hissi |
| Orta plan | Ana özne ve aksiyon | Odak |
| Arka plan | Yapı, ufuk, uzak ışık noktaları | Bağlam, ölçek |

**Yönlendirme çizgileri:** yol, ray, sütun, ışık hüzmesi, karakterin bakış doğrultusu — hepsi
dikkati odak noktasına taşır. **Negatif alan** bilinçli bırakılır (nefes payı, yalnızlık, metin
alanı; bkz. `SKILL.md` §3 dikey güvenlik).

## 5. Işık fiziği ve atmosfer

| Kavram | Üretim etkisi |
|---|---|
| Hard light (küçük/uzak kaynak) | Keskin gölge sınırı, yüksek kontrast, dramatik |
| Soft light (geniş/difüze: bulut, tül, sis) | Yumuşak geçiş, dengeli doku |
| Rim / backlight | Saç-omuz-silüet kenarında ince parlaklık; özneyi arka plandan ayırır |
| Warm vs cool kontrast | Sıcak kaynak (meşale/lamba/gün batımı, ~2000–3500 K) ↔ soğuk ortam/gölge (gece mavisi, yağmur, 6500 K+) |

Tek renk tonuna hapsolmak görüntüyü düzleştirir; kontrast derinlik verir. **Volumetric** etki
(god rays, görünür hüzme) ancak havada partikül varsa oluşur: sis, toz, duman, yağmur spreyi, buhar.

## 6. Doku, malzeme, fiziksel gerçeklik

Yapay görünen görüntünün en yaygın sebebi yüzeylerin plastik/pürüzsüz olması:

- **Mikro detay:** mermerde kılcal damar, yıpranmış deride kırışıklık/çatlak, ıslak taşta artan
  speküler yansıma, paslı metalde oksit ve kir birikimi.
- **Kumaş fiziği:** ketenin kırışıklığı, yünün kalınlığı, ıslak kumaşın koyulaşıp vücuda yapışması,
  rüzgârda kıvrım yönü.
- **Çevresel etkileşim:** ayak altında ezilen çamur/kar/yaprak; omuzda ve saçta biriken nem;
  saç ve giysi ucunun **aynı yöne** savrulması (rüzgâr tutarlılığı).

## 7. Süreklilik: çapa bloğu (anchor block)

Tek kare kolaydır; ustalık ikinci, üçüncü, onuncu karede aynı dünyayı bozmamaktır.

**Çapa bloğu** = her istemde birebir tekrarlanan çekirdek: yaş aralığı, saç kesimi/rengi, belirgin
yüz özellikleri, kıyafetin kesimi ve rengi, mekânın ana mimarisi, palet ve ışık cümlesi.

**Sadece değişeni güncelle:** yeni sahnede kamera açısı, pozisyon/ifade ve eylem değişir; çapalar
aynı kalır. Referans görseller varsa rolleri etiketlenir (`düzenleme hedefi` / `stil referansı`) —
`SKILL.md` §5.

> Ölçülen sınır: yerel SDXL'de çapa bloğu kimlik tutarlılığını **artırır, garanti etmez**.
> Her kare karşılaştırılır; garanti iddiası yazılmaz (`SKILL.md` §6).

## 8. Uygulamalı örnek

Ham fikir: *"Gece yağmur altında yürüyen gizemli bir savaşçı."*

```
[1 KONU]     Yıpranmış koyu yün pelerinli savaşçı; omuzlarında ıslak metal zırh plakaları;
             göz kapakları düşük, çene hafif öne, sağ el kılıç kabzasında
[2 EYLEM]    Islak sokakta yürüyor; adımları su birikintisinde sıçrama yapıyor
[3 ORTAM]    Dar arnavut kaldırımı sokak; ön planda ıslak taş yansıması, arkada taş kemerler,
             uzakta silik figürler; hafif sis, yağmur
[4 IŞIK]     Üst-yan soğuk gece mavisi ortam (6500 K+); ara sokakta sıcak turuncu duvar feneri
             (2000–3500 K) zırh kenarında rim; havada yağmur damlaları ve sis
[5 LENS]     Medium tracking shot, göz hizası, 50 mm, sığ alan derinliği; arkadaki fenerler
             yumuşak bokeh
[6 PALET]    Soğuk gölge / sıcak vurgu kontrastı, doğal gren, abartısız renk geçişi
[7 STİL]     Gerçekçi sinematik film estetiği
[8 NEGATİF]  metin, filigran, fazla parmak, plastik cilt, aşırı doygun renk
```

Süreklilik: pelerin, zırh ve yüz hatları sonraki sahnelerde **aynı çapa cümlesiyle** korunur.

## 9. Yerel araç gerçeği (ölçülmüş)

| Konu | Durum |
|---|---|
| Yerleşik `image_gen` aracı | **Bu ortamda yok** — varmış gibi davranılmaz |
| Yerel üretim | `AI\sdcpp\gorsel-uret.ps1` (SDXL, 1024², 28–30 adım, ölçüldü) |
| Deterministik işleme | ImageMagick 7.1.2-30 (renk/alfa/boyut); üretken model değildir |
| Lens/diyafram kontrolü | SDXL'de **parametre değil**, istem dili; "50 mm" etkiyi yönlendirir, ölçmez |
| Kapalı/negatif istem | SDXL isteminde desteklenir (ayrı negatif alan) |

Sonuç: bu belgedeki kamera/optik terimleri **istem dili** olarak kullanılır; gerçek lens
parametresi gibi sunulmaz. Üretim sonrası ölçüm (boyut, alfa, hash) araçla yapılır.

## 9b. İstem içi çelişki taraması (üretimden ÖNCE)

Kadraj, gövde görünürlüğü, bakış yönü ve ışık yönü **tek sahipli** olur. Ölçülmüş iki çelişki:

| Çelişki | Neden olur | Düzeltme |
|---|---|---|
| `extreme close-up` + `tam kare gövde` | "tam kare" hem sensör hem "gövdenin tamamı" demek | `full-frame SENSOR` yaz; gövde istenmiyorsa negatife `full body, whole body visible` ekle |
| `tek göz izleyiciye kilitli` + `başı kameraya dönük` | İkisi aynı anda olmaz; model ikisini de verir | **Üç çeyrek açı** + "uzak göz kısmen örtülü, yakın göz net" |

Doğrulama: üretimden önce istemi katman katman oku ve şunu sor — *bu satır, başka bir satırın
söylediğini yalanlıyor mu?* Cevap "evet" ise tohum denemek zaman kaybıdır, önce istem düzeltilir.

## 10. Kontrol listesi (teslim öncesi)

- [ ] Ölçek ve açı, sahnenin duygusunu taşıyor mu (süs değil)?
- [ ] Netlik nerede? (göz/kritik nesne) Ön-arka plan bilinçli mi bulanık?
- [ ] Özne tarifi çizilebilir mi (ağırlık, jest, bakış, kas)?
- [ ] Üç derinlik katmanı var mı; ön plan çerçeveliyor mu?
- [ ] Işık yönü + sertlik + sıcaklık kontrastı yazılı mı?
- [ ] Partikül var mı (hüzme görünsün diye)?
- [ ] Doku/malzeme fiziksel mi (plastik değil)?
- [ ] Çapa bloğu seri boyunca birebir aynı mı?
- [ ] Negatifler yazılı mı; metin görselde mi (olmamalı)?
- [ ] Çıktı gözle ve ölçümle doğrulandı mı (iddia değil)?

## 11. Ölçüm: tek cümle vs 6 katman (2026-11-22)

Aynı tohum, aynı preset, aynı adım — tek değişken istem yapısı:

| Değişken | A: tek cümle | B: 6 katman |
|---|---|---|
| İstem | `mysterious warrior walking in the rain at night` | 3–8 bloklar dolu, negatif listesi var |
| Tohum / adım / boyut | 424242 / 26 / 1024² | 424242 / 26 / 1024² |
| Süre | 39,2 s | 29,1 s |
| Dosya | 2.173.929 B · `8075ade2…` | 2.105.945 B · `348783b8…` |

Ölçülen (ImageMagick 7.1.2-30):

| Metrik | A | B | Fark |
|---|---|---|---|
| Alt şerit çizgi yoğunluğu (ön plan dokusu) | 0,0769 | 0,1251 | **+%62,6** |
| Üst şerit çizgi yoğunluğu | 0,0262 | 0,0296 | +%12,8 |
| Doygunluk (HSL ortalaması) | 0,1749 | 0,2034 | +%16,3 |
| Parlaklık std (global kontrast) | 0,1685 | 0,1590 | −%5,6 |
| R/B oranı (sıcak-soğuk dengesi) | 1,213 | 1,221 | +%0,6 |

Yorum (ölçüm + gözle bakma):

- **Kazandığı yer kadraj ve derinlik:** B'de tam gövde + ıslak taş zemin + taş kemerler + uzakta
  silüet figür var; ön plan dokusu %62,6 daha yoğun. A'da özne kareyi dolduruyor, arka plan bokeh
  lekelerinden ibaret.
- **Global kontrast artmadı** (std biraz düştü): 6 katman kontrastı *yerel* (sıcak fener ↔ soğuk
  gölge) kurar, global ortalamayı yükseltmez. R/B oranı da neredeyse aynı → sıcak-soğuk dengesi
  global istatistikte görünmüyor; iddia edilecekse **yerel** ölçüm gerekir.
- **Anatomi düzelmedi:** A'da kılıç tutuşu ve el belirsiz; B'de de kılıcın gövdeyle birleşimi
  muğlak. İstem mimarisi sahneyi düzenler, el/yüz anatomisini garanti etmez — varyant + seçim
  gerekir (`SKILL.md` §4).
- **İfade kaybı:** B'de kapüşon yüzü kapattı; "göz kapakları düşük, çene öne" talimatı
  görünmedi (çelişki uyarısı, §3).
- n=1, tek tohum: bu bir eğilim ölçümü, ortalama değil.

**Sınır:** Bu tablo "6 katman her zaman daha iyi" demiyor; **kadraj/derinlik/atmosfer**
eksenlerinde ölçülebilir fark veriyor, anatomi ve ifade eksenlerinde vermiyor.
