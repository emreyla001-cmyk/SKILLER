---
name: javascript-kurallari
description: JavaScript, Node.js ve Playwright kuralları — DOM güvenli erişim, async/await, ölçüm güvenilirliği, lazy-load, uyumluluk, konsol hatası yorumlama. JS/Playwright kodu yazarken, tarayıcı ölçümü alırken veya tarayıcı hatası çözülürken oku.
---

JavaScript Kuralları

Bilgi düzeyim yüksek (~86), uygulama düzeyim iyi (~78). Bu alanda en iyi sonuçlarımı
kök neden analizinde aldım (ör. `window.innerWidth` ve `clientWidth` farkı).
Zayıf noktam: Playwright'ta `evaluate().catch()` sessiz varsayılan döndürmesini
baştan bilmemek (3 sahte alarm). Bu dosya o dersleri ve temel kalıpları toplar.

Önce `genel-kodlama.md` ve `hata-ayiklama.md` kurallarını uygula.

---

## 1. Temel kurallar

- `var` kullanma. Değişmeyene `const`, değişene `let`.
- Karşılaştırmada `===` / `!==`. `==` kullanma.
- Boş kontrolü: `if (dizi.length === 0)`, `if (deger == null)` (null ve undefined birlikte)
  ya da `deger ?? varsayilan`. `||` ile varsayılan verirken `0`, `""`, `false` değerlerinin
  geçerli olabileceğini unutma (`??` bunları korur).
- Dizi/nesne erişiminde opsiyonel zincir: `kullanici?.adres?.sehir`.
- `parseInt(x, 10)` ya da `Number(x)`; sonucun `NaN` olup olmadığını `Number.isNaN` ile kontrol et.
- Tanımlayıcılar ASCII ve `camelCase` (`sonuc`, `kalip`). Türkçe karakterli değişken adı yazma.
- Dizi metotları: `map`, `filter`, `find`, `some`, `every`, `reduce`. `find` bulamazsa
  `undefined` döner, kullanmadan önce kontrol et.
- Diziyi yerinde değiştiren metotlara dikkat (`sort`, `reverse`, `splice`). Orijinali
  korumak istiyorsan önce kopyala: `[...dizi].sort(...)`.

```javascript
// YANLIŞ: 0 geçerli bir değerken varsayılana düşer
const adet = girdi.adet || 10;

// DOĞRU
const adet = girdi.adet ?? 10;
```

## 2. Asenkron kod

- `async` fonksiyonda `await` unutma; unutulursa Promise nesnesi dönersin, değer değil.
- `try/catch` ile hata yakala, yakalamıyorsan nedenini yaz.
- `forEach` içinde `await` çalışmaz (beklemez). `for...of` ya da `Promise.all(dizi.map(...))`.
- `fetch` ağ hatası dışında hata fırlatmaz. HTTP 404/500 için `res.ok` kontrol et:

```javascript
const res = await fetch(url);
if (!res.ok) throw new Error(`HTTP ${res.status}: ${url}`);
const veri = await res.json();
```

- `.catch(() => varsayilan)` ile hatayı gizleme. Varsayılan değer gerçek sonuç gibi
  görünür (Playwright'ta 3 sahte alarmın nedeni). Hata olursa `null` ya da açık bir
  "ölçülemedi" durumu döndür.

## 3. Tarayıcı ve DOM

- Sayfanın kullanılabilir genişliği için `document.documentElement.clientWidth`.
  `window.innerWidth` zoom ve kaydırma çubuğunda yanıltır.
  (`innerWidth` / `clientWidth` / `visualViewport` farkı: innerWidth zoom'lu görünümü
  verir, clientWidth düzen genişliğini verir, visualViewport pinch-zoom durumunu verir.)
- Bir öğenin boyutunu değiştirip aynı boyuta göre ölçüm yapma. Geri besleme döngüsü
  oluşur: öğe genişler, görünüm uzaklaşır, `innerWidth` büyür, öğe yine genişler
  (BDSNAmbientCanvas.js hatasının kökü).
- Elemanı seçtikten sonra `null` kontrolü yap: `const el = document.querySelector(...)`.
  Bulunamazsa `el.classList` hata verir.
- `innerHTML` ile kullanıcı verisini sayfaya basma (XSS). `textContent` kullan.
- Olay dinleyicisini kaldırman gerekiyorsa `removeEventListener` için aynı fonksiyon
  referansını sakla. `{ once: true }` ya da `AbortController` pratik.
- Sık tetiklenen olaylarda (`scroll`, `resize`, `mousemove`) gecikme (debounce) ya da
  `requestAnimationFrame` kullan.
- Canvas: yeniden boyutlandırmada `devicePixelRatio` hesabını unutma ve her karede
  bir önceki çizimi temizle.
- `localStorage` yalnızca string saklar. Nesne için `JSON.stringify` / `JSON.parse`,
  ayrıştırmayı `try/catch` içine al.

## 4. Node.js

- Dosya okurken kodlamayı yaz: `fs.readFileSync(yol, "utf8")`.
- BOM'lu JSON'da `JSON.parse` hata verir. Önce `metin.replace(/^\uFEFF/, "")`.
- Yolları `path.join` / `path.resolve` ile kur. `__dirname` (CommonJS) ya da
  `import.meta.url` (ESM) kullan; çalışma dizinine güvenme.
- CommonJS (`require`) ile ESM (`import`) karıştırma. Projenin hangisini kullandığını
  `package.json` içindeki `"type"` alanından ve mevcut dosyalardan öğren.
- Gizli bilgi koda gömülmez; `process.env`.
- `package.json` içinde sürüm değiştirmeden önce mevcut sürümü ve kilit dosyasını (lock) oku.

## 5. Playwright / tarayıcı otomasyonu

- `evaluate()` içindeki hata sessizce yutulmasın:

```javascript
// YANLIŞ: hata olursa 0 döner, gerçek ölçüm gibi raporlanır
const yukseklik = await sayfa.evaluate(() => document.body.scrollHeight).catch(() => 0);

// DOĞRU: başarısızlık ayırt edilebilir
let yukseklik = null;
try {
  yukseklik = await sayfa.evaluate(() => document.body.scrollHeight);
} catch (hata) {
  console.error("ÖLÇÜM BAŞARISIZ:", hata.message);
}
if (yukseklik === null) { /* alarm üretme; "ölçülemedi" diye raporla */ }
```

- Her alarmı raporlamadan önce ölçümün gerçekten başarılı olduğunu kontrol et.
- Sabit `waitForTimeout` yerine koşula bağlı bekle (`waitForSelector`, `waitForLoadState`).
- Lazy-load içeriği ölçmeden önce sayfayı aşağı kaydırarak tetikle.
- Mobil denetimde görünüm boyutunu (`viewport`) açıkça ayarla ve ölçümde sabit tut.
- Ölçüm betiği kalıcı bir araçsa (site-audit, mobil-denetim gibi) her çalıştırmanın
  çıktısına tarih ve test edilen sayfa listesini yaz.

## 6. Yaygın tuzaklar

| Tuzak | Çözüm |
|---|---|
| `this` kaybolması (callback'te) | Ok fonksiyonu (`=>`) ya da `.bind` |
| `for (var i...)` ile kapanış (closure) | `let` kullan |
| `typeof null === "object"` | `deger === null` ayrıca kontrol et |
| `[10, 9, 1].sort()` metin sırası verir | `.sort((a, b) => a - b)` |
| `0.1 + 0.2 !== 0.3` | Para/oran için tam sayıya çevir ya da `toFixed` ile yuvarla |
| Tarih aylar 0'dan başlar (`getMonth()`) | Ay + 1 ve saat dilimini açıkça düşün |
| Nesne karşılaştırması (`{} === {}`) | Alanları tek tek karşılaştır ya da kimlik (id) kullan |

## 7. Bitirmeden önce

- [ ] Kodu çalıştırmadan önce okudum.
- [ ] `const`/`let`, `===` kullandım; `var` yok.
- [ ] `await` unutulmadı; `fetch` sonrası `res.ok` kontrol edildi.
- [ ] DOM seçicileri `null` dönebilir diye kontrol edildi.
- [ ] `.catch()` sahte varsayılan döndürmüyor.
- [ ] Genişlik için `clientWidth` kullanıldı, ölçüm kendini etkilemiyor.
- [ ] Tarayıcıda (ya da Node'da) gerçekten çalıştırıp çıktıyı inceledim.
