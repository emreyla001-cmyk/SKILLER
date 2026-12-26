---
name: egitim-durum
description: Hermes PowerShell egitim serisinin durumunu oturum basinda yukler. Ders dosyalari %LOCALAPPDATA%\hermes\cache\scratch\egitim\ altinda tutulur; aktif konu ve seviye seviye_durum.md icindedir. Ders, sinav veya pratik istegi geldiginde ya da "nerede kaldik" dendiginde kullan.
---

# Egitim durumu yukleyici

Kaynak: Fo (fo.wajo.ai) tarafindan hermes_gorev koprusuyle gonderilen dersler. Kalicilik dosya disiplini + MEMORY.md uzerinden yurur; oturum hafizasina guvenilmez.

## Oturum basi (zorunlu, tek adim)
1. `%LOCALAPPDATA%\hermes\cache\scratch\egitim\seviye_durum.md` dosyasini oku.
2. Aktif ders numarasini ve alan yuzdelerini oradan al; tahmin etme.
3. Ders istemi geldiginde once o dersin dosyalarini listele: `Ders_<N>_*.md` (teori + sinav cevaplari) ve `Ders_<N>_pratik_log.json`. Pratik logu yoksa ders yarimdir, bunu raporla; tamamlanmis sayma.

## Kural
- Ders icerigini uydurma; yalnizca dosyadaki ve istemdeki icerigi kullan.
- Yeni ders yazarken ayni klasore `Ders_<N>_<konu>.md`, `Ders_<N>_SinavCevaplari.md`, `Ders_<N>_pratik_log.json` ucuzunu de yaz.
- Ders tamamlaninca `seviye_durum.md` icindeki ilgili alan yuzdesini guncelle.