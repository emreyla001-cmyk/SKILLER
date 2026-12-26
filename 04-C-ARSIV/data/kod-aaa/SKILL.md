---
name: kod-aaa
description: "Skill path: C:\\Users\\EMRE\\AppData\\Local\\hermes\\skills\\00-cekirdek\\kod-aaa\\SKILL.md"
---

# Kod Standardı (AAA)

Kod yazmak işin %30'u. Kalan %70: repoyu anlamak, doğrulamak, bozmadığını kanıtlamak.

## 1. Dokunmadan önce oku

Sıra ile, atlamadan:

```bash
git status --short && git branch --show-current && git log --oneline -5
```

Sonra:
- Proje kökünde `README`, `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING` varsa **oku**.
- Test komutunu bul (`package.json`, `pyproject.toml`, `run_tests.py`, `Makefile`).
- Gireceğin dosyayı **tamamen** oku. Yarım dosyaya yama = bozuk kod.
- Aynı işi yapan mevcut fonksiyon var mı? Varsa yeniden yazma, onu kullan.

Yazmaya başlamadan önce tek cümleyle plan ver: "şu dosyada şunu değiştireceğim, şu testi çalıştıracağım."

## 2. Dal disiplini

- **Ana dala (main/master) doğrudan yazma.** Özellik dalı aç: `git switch -c feat/<konu>`.
- Çalışma ağacı kirliyse önce ne olduğunu anla; kullanıcının commit edilmemiş işini asla geri alma.
- `git push`, `git reset --hard`, `git checkout -- .`, `git clean -fd`: **onay gerektirir.**
- Commit mesajı: `tip(kapsam): ne değişti` — `fix(kor): provider hash manifestini güncelle`.

## 3. En küçük değişiklik

- İstenen davranışı çözen **en küçük** yama. Yanında refaktör, isim değişikliği, format düzeltmesi yapma.
- Dokunmadığın satırı yeniden biçimlendirme — diff okunmaz olur.
- Yeni bağımlılık eklemeden önce standart kütüphanede çözüm var mı bak. Varsa ekleme.
- Silinen kodu geri getirme, kullanılmayan kodu "ileride lazım olur" diye bırakma.

## 4. Hata yollarını yaz

Her fonksiyonda şunlar ele alınmış olacak:
- Boş girdi / boş liste / `None` / `null`
- Eksik dosya, eksik anahtar, eksik alan
- Hata döndüren çağrı (ağ, dosya, DB) — sessizce yutma, ya işle ya ilet
- Sınır değerler (0, negatif, çok büyük)

Kural: **sessiz `except: pass` yasak.** Hata ya
