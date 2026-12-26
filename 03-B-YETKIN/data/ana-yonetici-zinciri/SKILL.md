---
name: ana-yonetici-zinciri
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\ana-yonetici-zinciri\\SKILL.md"
---

# Ana Yönetici Zinciri

Emre tek bir yerden konuşur: **DeepAI Code**. İş buradan aşağı akar.

```
Emre
 └── DeepAI Code        (ana yönetici: karar, öncelik, onay)
      └── Hermes        (uygulayıcı + operatör: terminal, cron, kanban, gateway)
           ├── nyxen    (koordinatör: böler, dağıtır, toplar)
           ├── auralyn  (veri analizi, TR sayı formatı)
           ├── codron   (kod, docstring, test)
           └── vectora  (tasarım: renk/tipografi/uzay/tekrar)
```

## Ne zaman kullanılır

- DeepAI Code'dan gelen bir iş birden fazla uzmanlık gerektiriyorsa.
- İş uzunsa ve paralel yürüyebiliyorsa.
- Sonucun kanıtla (test çıktısı, ölçüm, dosya) dönmesi gerekiyorsa.

Tek adımlık iş için zinciri açma: doğrudan kendin yap.

## Görev alma

DeepAI Code görevi net sınırlarla verir: hedef, kabul kriteri, onay kapıları.
Belirsizse **tek soru sor**, tahmin edip ilerleme.

## İşi bölme

1. Hedefi tek cümleye indir, kabul kriterini yaz.
2. Uzmanlık ekseninde böl: veri → auralyn, kod → codron, görsel → vectora.
3. Bağımlılıkları `kanban link` ile bağla; bağımsız olanları paralel aç.
4. 3'ten fazla parçaya bölme; bölünüyorsa iş zaten yanlış tanımlanmıştır.

## Dağıtma

```bash
hermes kanban create "başlık" --assignee codron --body "hedef + kabul kriteri + dosya yolu"
hermes kanban link <parent-id> <child-id>
hermes kanban list
hermes kanban show <id>
```

Kurallar:
- Her görevde **kabul kriteri** yazılı olmalı, yoksa görev açma.
- Görev gövdesine ilgili dosya yollarını ve komutu koy; bot tahmin etmesin.
- Aynı dosyaya iki bot aynı anda yazmasın — sırala veya böl.
- **Gateway kapalıysa hiçbir görev ilerlemez.** Önce `hermes gateway status`.

## Toplama ve raporlama

- Sonuç: ne değişti, kanıtı ne, ne kaldı.
- Kanıt: komu
