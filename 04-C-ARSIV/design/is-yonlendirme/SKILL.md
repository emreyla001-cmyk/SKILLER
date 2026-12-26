---
name: is-yonlendirme
description: "Gelen isi altyapi haritasindaki dogru araca yonlendirir: oyun, ticaret, sosyal medya, destek, otomasyon, gorsel, video, ses, arastirma, kod. Yeni arac kurmadan once mevcut karsiligini arar."
version: 1.0.0
author: Emre + DeepAI Code
tags: [routing, infrastructure, orchestration]
---

# Is Yonlendirme

Kaynak harita: `C:\Users\EMRE\AI\merkez\docs\altyapi-haritasi.md` (once onu oku).

## Adimlar

1. Isi turune ayir: oyun, ticaret, sosyal, destek, otomasyon, gorsel, video, ses, arastirma, kod, kurulum.
2. Haritadaki satiri bul; o arac **calisiyor mu** diye kontrol et (`servisler.ps1 durum` veya ilgili port).
3. Arac kapaliysa once onu baslat, sonra isi yap. Arac yoksa **yeni arac onermeden once** ayni isi yapan mevcut var mi diye haritaya bak.
4. Is iki araci da gerektiriyorsa zinciri kur (ornek: gorsel uret -> Stirling ile PDF -> ntfy ile bildir).
5. Sonucu ve yeni durumu haritaya isle (eksik/bozuk varsa 'Eksikler' bolumune yaz).

## Sinirlar

- Kisisel e-posta istemeyen planlarda Chatwoot onerilmez; Telegram destek kutusu kullanilir.
- OpenGame oyun sunucusu barindirmaz; cok oyunculu isler icin once relay plani iste.
- Medusa/Postgres ikilisi birlikte calisir; biri kapanirsa ticaret paneli de kapanir.
- Fiyat, teslim, garanti gibi ticari taahhut Emre onaylamadan verilmez.
- Emin olunmayan arac/durumda tahmin etme, kullaniciya sor.

## Hizli komutlar

```
servisler.ps1 durum            # 12 servisin hali
opengame whoami                # oyun hesabi
openoutreach status            # outreach durumu
hermes gateway status          # telegram kanali
```