#!/usr/bin/env python3
"""JSON tanımından Excel (.xlsx) dosyası üretir.

Kullanım:  python excel_olustur.py girdi.json cikti.xlsx
Kurulum:   pip install openpyxl

Metin '=' ile başlıyorsa Excel formülü olarak yazılır (örn. "=SUM(B2:B10)").
"""
import json
import sys

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


def sayfa_yaz(ws, sayfa):
    basliklar = sayfa.get("basliklar", [])
    satirlar = sayfa.get("satirlar", [])

    if basliklar:
        ws.append(basliklar)
        for hucre in ws[1]:
            hucre.font = Font(bold=True, color="FFFFFF")
            hucre.fill = PatternFill("solid", fgColor="305496")
            hucre.alignment = Alignment(horizontal="center")
        ws.freeze_panes = "A2"

    for satir in satirlar:
        ws.append(satir)

    # Sütun genişliği: en uzun düz metne göre (formüller hesaba katılmaz)
    sutun_sayisi = max([len(basliklar)] + [len(s) for s in satirlar] + [0])
    for i in range(1, sutun_sayisi + 1):
        en_uzun = 8
        for hucre in ws[get_column_letter(i)]:
            deger = hucre.value
            if deger is None:
                continue
            metin = str(deger)
            if metin.startswith("="):
                continue
            en_uzun = max(en_uzun, len(metin))
        ws.column_dimensions[get_column_letter(i)].width = min(en_uzun + 2, 50)


def main():
    if len(sys.argv) != 3:
        sys.exit("Kullanım: python excel_olustur.py girdi.json cikti.xlsx")
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)

    sayfalar = spec.get("sayfalar")
    if not sayfalar:
        sys.exit("JSON içinde en az bir 'sayfalar' girdisi olmalı.")

    wb = Workbook()
    wb.remove(wb.active)
    for sira, sayfa in enumerate(sayfalar, start=1):
        ad = str(sayfa.get("ad", f"Sayfa{sira}"))[:31]  # Excel sınırı: 31 karakter
        sayfa_yaz(wb.create_sheet(ad), sayfa)
    wb.save(sys.argv[2])
    print("Kaydedildi:", sys.argv[2])
    print("Not: Formül sonuçları dosya Excel'de açılınca hesaplanır.")


if __name__ == "__main__":
    main()
