---
name: css-kurallari
description: CSS yazma ve düzenleme kuralları — özgüllük sırası ve kapsam. Yeni bir CSS kuralı eklerken veya mevcut bir stili değiştirirken, "bu kural neden uygulanmıyor" derse, stil beklenmedik davranıyorsa veya header/nav/buton hizası bozuksa kullan. Next.js, React, mevzuat ya da herhangi bir web projesinde stil düzenlemeden önce oku.
---

# CSS Kuralları — Sıra ve Kapsam

**EMRE kuralı (4 Ekim 2026):**
> *"Yeni kuralı hedef tanımın altına yaz, düzenlemeden önce hedef
> seçicinin nerede tanımlandığını bul. 3 kez tekrarlanan hata tam olarak bu."*

---

## Kural 1 — Özgüllük: aynı derecede, **sonraki kural kazanır**

```css
.site-header .wrap { max-width: 1140px; }   /* 1. bulundu */
/* ... 300 satır CSS ... */
.site-header .wrap { max-width: 1460px; }   /* 2. bulundu — BU kazanır */
```

Aynı seçici + aynı özgüllük → **dosyada daha sonra yazan kural eskisini ezer.**

**Çözüm (4 Ekim'de uygulandı):** İçeriği gizlemek yerine kök nedeni düzelt —
yani o `max-width: 1140px`'yi değiştir.

```
✘ .header { display: none }        ← içeriği gizliyorsun, yapı bozuk kalır
✔ .wrap { max-width: 1460px }       ← kök neden
```

## Kural 2 — Düzenlemeden önce **hedefi bul**

Değiştireceğin özelliği **hangi seçici tanımlıyor?** Bulmadan yazma.

| Adım | Komut |
|---|---|
| 1 | `grep -n "max-width" globals.css` |
| 2 | Hangi **blokta** olduğunu oku (hangi kapsayıcı içinde) |
| 3 | Daha sonra tanımlanan aynı seçici var mı? |
| 4 | Varsa **sonrakini** düzelt |

**Aynı özellik 5 ayrı yerde tanımlı olabilir.** Hangisinin kazandığını
tahmin etme — `getComputedStyle` ile ölç.

## Kural 3 — Üç katmanlı sıra

```css
1. reset / normalize
2. bileşen temel stilleri
3. tema & koşul stilleri      ← yeni kural BURAYA, en alta
```

Yeni kural yazarken dosyanın **sonuna** ekle — bu konum kazansın.

---

## Ölçmeden "düzelttim" deme

| | |
|---|---|
| CSS değişikliği | Sonra **tarayıcıda ölç**: `getComputedStyle(el).maxWidth` |
| Taşma | `documentElement.scrollWidth` vs `innerWidth` |
| Çakışma | `getBoundingClientRect()` karşılaştır |

**Ölçüm tuzağı:** kaydırılabilir kap (`overflow: auto/scroll/hidden`) içindeki
öğeler "taşıyor" sayılmaz. Bu tuzak 3 kez yanlış yönlendirdi.

---

## Bugün ölçülen gerçek

`turkish-tier-list-TAM` · `app/globals.css`

| | |
|---|---|
| Belirti | 1920–1280px arası 6/8 sayfada buton çakışıyor |
| **Kök neden** | `.site-header .wrap { max-width: 1140px }` |
| Çözüm | `1460px` |
| Sonuç | 8/8 temiz · taşma 0 · kırpma 0 (1440px ekran görüntüsüyle doğrulandı) |

**Kök nedeni bulmak 3 saat sürdü. Sıra kuralını bilmemek 3 kez aynı hatayı
tekrar ettiriyordu.**

---

## Kural 4 — `@media` en sonda, yeni breakpoint ekleme

Mobil/tablet düzeni eklerken mevcut `@media` bloklarının **sonuna** ekle.
Farklı bir breakpoint açarsan aynı seçici iki yerde tanımlanır → hangisi
kazandığını bulmak zorlaşır.

## Kural 5 — Önce ölç, sonra düzelt

```
1. Hangi viewport'ta bozuk?   → 1440 / 1280 / 768 / 390 ayrı ayrı ölç
2. Hangi öğe taşıyor/çakışıyor? → getBoundingClientRect
3. Hangi kural kazanıyor?      → getComputedStyle
4. KÖK NEDENİ düzelt
5. AYNI ekranlarda tekrar ölç
```

**Ölçmeden düzeltme yapma — 4 Ekim'de 3 kez sahte alarm ürettim.**

---

## 4. Kutu modeli ve düzen

- Genel sıfırlama:

```css
*, *::before, *::after { box-sizing: border-box; }
```

- Tek boyutlu hizalama (satır ya da sütun): **Flexbox**. İki boyutlu ızgara: **Grid**.
- Flex öğesi taşıyorsa `min-width: 0` (flex öğelerinin varsayılan minimum genişliği
  içeriktir). Uzun metin için `overflow-wrap: anywhere`.
- Bir düzende yatay kaydırma çubuğu çıkıyorsa taşan öğeyi bul (geliştirici araçları ya da
  `* { outline: 1px solid red }` ile geçici olarak); `overflow-x: hidden` ile saklama.
- `position: absolute` için en yakın `position` değeri olan ata öğeyi (genelde
  `position: relative`) kontrol et.
- `z-index` yalnızca konumlandırılmış öğelerde ve aynı yığın bağlamında (stacking
  context) çalışır. Büyük sayı (9999) yerine bağlamı düşün.
- Dikey ortalama: `display: grid; place-items: center` ya da flex ile.

## 5. Birimler ve duyarlı tasarım

- Yazı boyutu için `rem`, bileşen içi boşluk için `rem`/`em`, ince çizgi için `px`.
- Akışkan boyut: `clamp(1rem, 2.5vw, 1.5rem)`.
- Mobil öncelikli yaz: temel kural küçük ekran için, `@media (min-width: 768px)` ile
  büyütme.
- Genişlikte `100vw` kaydırma çubuğunu da sayar ve yatay taşma yapabilir; çoğu zaman
  `width: 100%` daha doğru.
- Mobilde `100vh` adres çubuğu yüzünden taşabilir; `100dvh` düşün.
- Kırılma noktalarını cihaza değil içeriğe göre seç (içerik bozulduğu genişlik).
- Görsellerde `max-width: 100%; height: auto;`.

## 6. Organizasyon

- Renk, boşluk, yazı tipi için CSS değişkenleri:

```css
:root {
  --renk-ana: #1a73e8;
  --bosluk: 1rem;
}
.dugme { background: var(--renk-ana); padding: var(--bosluk); }
```

- Sınıf adları anlam taşısın (`.kart-baslik`), görünüş değil (`.mavi-buyuk`).
- Seçici derinliği en fazla 2-3. `#ana .kutu ul li a span` gibi zincirler kırılgandır.
- Aynı özelliği birden çok yerde yazıyorsan tek yere topla.
- Kullanılmayan kuralı silmeden önce tüm sayfalarda ara.

## 7. Animasyon ve etkileşim

- Animasyon için `transform` ve `opacity` kullan (düzeni yeniden hesaplatmaz).
- `prefers-reduced-motion` kullanıcısına saygı:

```css
@media (prefers-reduced-motion: reduce) {
  * { animation: none !important; transition: none !important; }
}
```

- `:focus-visible` stilini silme; odak göstergesi klavye kullanıcısı için gerekli.
- Üzerine gelme (`:hover`) dokunmatik ekranda yoktur; kritik bilgiyi sadece hover'a bağlama.

## 8. Refactor yaparken

- Mantığım doğru olsa da uygulamam titiz değil. Tek seferde büyük yeniden yazım yapma.
- Her adımda: değiştir, ölç, doğrula, sonra devam.
- Değişiklikten önce ve sonra ekran görüntüsü / ölçüm al, karşılaştır.
- Aynı bileşenin tüm sayfalardaki halini kontrol et (bir sayfada düzelen başka sayfada bozulabilir).
- Ölçtüğüm şeyin ölçümü etkilemediğinden emin ol (geri besleme döngüsü; bkz. javascript.md).

## 9. Bitirmeden önce

- [ ] Hedef seçicinin tanımını buldum.
- [ ] Yeni kural, hedef tanımın **altında** (ya da özgüllüğü bilerek farklı).
- [ ] Sorunu kapsayıcıda aradım, yama yapmadım.
- [ ] `!important` ve sihirli sayı eklemedim.
- [ ] Mobil ve masaüstü genişlikte ölçtüm / baktım.
- [ ] Diğer sayfalarda bozulma olmadığını kontrol ettim.
- [ ] Göremediğim bir şey varsa kullanıcıya söyledim.
