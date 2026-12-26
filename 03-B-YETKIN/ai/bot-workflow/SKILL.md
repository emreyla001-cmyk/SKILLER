---
name: bot-workflow
description: "AI bot rolleri (Auralyn, Codron, Vectora, Nyxen) ile coklu ajan is akisini kurma, gorev dagitma, koordine etme ve raporlama becerisi."
version: 1.0.0
author: Emre
license: MIT
tags: [bots, coordination]
related_skills: [hermes-agent, delegate_task]
metadata:
  hermes:
    tags: [bots, coordination, multi-agent]
    related_skills: [hermes-agent, delegate_task]
---

## When to Use
Botları özel rolleriyle birbirlerine iş vermek, koordine etmek ve raporlamak için.

# 🤖 Bot İş Akışı Sistemi

## 🎯 Roller
- **Auralyn**: Veri Analisti - Türkçe format (1.234,56)
- **Codron**: Kod Yazarı - Docstring zorunluluğu
- **Vectora**: Tasarımcı - 4 duyusal prensip
- **Nyxen**: Koordinatör - Görev dağıtımı, rapor toplama

## 🏗️ Kurulum ve Beceri Dağıtımı

### 1. Profil iskeleti
Profil açmak yetmez: yeni profil sadece `SOUL.md` içerir. Profil dizini `~/.hermes/profiles/<Ad>/`, ana beceri kökü ise ayrı bir yerde (`~/.hermes/skills/` veya `%LOCALAPPDATA%\hermes\skills\`) durur — önce `ls` ile ikisini de doğrula, yolu tahmin etme.
```bash
mkdir -p ~/.hermes/profiles/{Auralyn,Codron,Vectora,Nyxen}/skills
```

### 2. Beceri kopyalama (kategori bazlı)
Profil becerileri kendi `skills/` dizininden yüklenir; ana kökteki kategori klasörlerini olduğu gibi kopyala — tek tek SKILL.md kopyalamak `references/`, `scripts/`, `templates/` dosyalarını kaybettirir.
```bash
cp -r "$SKILL_ROOT/creative" ~/.hermes/profiles/Vectora/skills/
```

### 3. Role göre dağıtım
Aynı kategori setini her bota verme; rolün kullanacağı kategorileri ver:
- **Auralyn** (veri/araştırma): research, software-development, productivity, integration, autonomous-ai-agents, turkish-number-format, web
- **Codron** (kod): software-development, devops, autonomous-ai-agents, creative, integration, web
- **Vectora** (tasarım): creative, web, productivity, software-development, turkish-number-format
- **Nyxen** (koordinasyon): bot-workflow + tüm kategoriler (orkestrasyon için geniş görüş gerekir)

### 4. Proje rolünü yaz
Her bota proje özelinde "hangi beceriyi ne zaman kullanır" notunu yaz — ama yeri önemli: ya `SOUL.md` içine (her turda yüklenir) ya da `<beceri-adi>/SKILL.md` olarak düzgün bir beceri dizini. `skills/` köküne bırakılan gevşek `.md` dosyası beceri olarak keşfedilmez.

## 🔗 İşbirliği
Nyxen dağıtır → Botlar yapar → Nyxen toplar

## ⚙️ Kalıtsal Kurallar
- Türkçe Format: 1.234,56
- Docstring: Her fonksiyon
- 4 Duygusal: Renk/Tipografi/Uzay/Tekrar
- Etiket: [Bot:Ad]

## ⚠️ Pitfalls
- Botun bir beceriye sahip olduğunu söylemeden önce profilinin `skills/` dizinini `ls` ile doğrula — kopyalanmamış kategori, bot için yoktur.
- Kategori kopyalarken `DESCRIPTION.md` de gelir; sorun değil, silmeye uğraşma.
- Botları çalıştırmadan önce beceri kökünü ve profil kökünü ayrı ayrı doğrula: bu makinede profil kökü ile beceri kökü farklı üst dizinlerde olabiliyor.