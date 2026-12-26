#!/usr/bin/env python3
"""Mevcut bir Excel (.xlsx) dosyasını JSON'daki işlemlerle düzenler.

Kullanım:  python excel_duzenle.py islemler.json cikti.xlsx
Kurulum:   pip install openpyxl

Orijinal dosya değişmez, sonuç yeni dosyaya yazılır.
JSON içinde "kaynak" alanı düzenlenecek .xlsx dosyasını gösterir.

Uyarı: openpyxl, kaynak dosyadaki mevcut grafik/resim gibi nesneleri korumayabilir.
Formüller ve hücre biçimleri korunur.
"""
import json
import sys

from openpyxl import load_workbook
from openpyxl.chart import BarChart, LineChart, PieChart, Reference
from openpyxl.styles import Font, PatternFill

GRAFIK_TURLERI = {"cubuk": BarChart, "cizgi": LineChart, "pasta": PieChart}


def sayfa_al(wb, islem):
    ad = islem.get("sayfa")
    if ad is None:
        return wb.active
    if ad not in wb.sheetnames:
        raise ValueError(f"Sayfa bulunamadı: {ad!r}. Mevcut sayfalar: {wb.sheetnames}")
    return wb[ad]


def bicimlendir(ws, islem):
    for satir in ws[islem["aralik"]]:
        for hucre in (satir if isinstance(satir, tuple) else (satir,)):
            if "kalin" in islem:
                hucre.font = Font(bold=islem["kalin"], color=islem.get("renk") or hucre.font.color)
            elif "renk" in islem:
                hucre.font = Font(bold=hucre.font.bold, color=islem["renk"])
            if "dolgu" in islem:
                hucre.fill = PatternFill("solid", fgColor=islem["dolgu"])
            if "sayi_bicimi" in islem:
                hucre.number_format = islem["sayi_bicimi"]


def grafik_ekle(ws, islem):
    tur = islem.get("tur", "cubuk")
    if tur not in GRAFIK_TURLERI:
        raise ValueError(f"Grafik türü cubuk, cizgi veya pasta olmalı, verilen: {tur!r}")
    grafik = GRAFIK_TURLERI[tur]()
    if islem.get("baslik"):
        grafik.title = islem["baslik"]
    veri = Reference(ws, range_string=f"'{ws.title}'!{islem['veri_araligi']}")
    etiket = Reference(ws, range_string=f"'{ws.title}'!{islem['etiket_araligi']}")
    grafik.add_data(veri, titles_from_data=True)  # veri aralığının ilk hücresi seri adı
    grafik.set_categories(etiket)
    ws.add_chart(grafik, islem.get("konum", "H2"))


def temizle(ws, islem):
    rapor = []
    if islem.get("bosluklari_kirp"):
        n = 0
        for satir in ws.iter_rows():
            for hucre in satir:
                if isinstance(hucre.value, str) and not hucre.value.startswith("="):
                    temiz = " ".join(hucre.value.split())
                    if temiz != hucre.value:
                        hucre.value = temiz
                        n += 1
        rapor.append(f"{n} hücrede fazla boşluk temizlendi")
    if islem.get("tekrarlari_sil"):
        gorulen, silinecek = set(), []
        for no in range(2, ws.max_row + 1):  # 1. satır başlık sayılır
            deger = tuple(h.value for h in ws[no])
            if all(v is None for v in deger):
                continue
            (silinecek.append(no) if deger in gorulen else gorulen.add(deger))
        for no in reversed(silinecek):
            ws.delete_rows(no)
        rapor.append(f"{len(silinecek)} tekrarlı satır silindi")
    if islem.get("bos_satirlari_sil"):
        silinecek = [no for no in range(ws.max_row, 0, -1)
                     if all(h.value is None for h in ws[no])]
        for no in silinecek:
            ws.delete_rows(no)
        rapor.append(f"{len(silinecek)} boş satır silindi")
    print("temizle:", "; ".join(rapor) or "yapılacak bir şey seçilmedi")


def islem_uygula(wb, islem):
    ad = islem["islem"]
    ws = sayfa_al(wb, islem)
    if ad == "hucre_yaz":
        ws[islem["hucre"]] = islem["deger"]
    elif ad == "satir_ekle":
        ws.append(islem["degerler"])
    elif ad == "bicimlendir":
        bicimlendir(ws, islem)
    elif ad == "grafik_ekle":
        grafik_ekle(ws, islem)
    elif ad == "temizle":
        temizle(ws, islem)
        return
    else:
        raise ValueError(f"Bilinmeyen işlem: {ad!r}")
    print(f"{ad}: tamam")


def main():
    if len(sys.argv) != 3:
        sys.exit("Kullanım: python excel_duzenle.py islemler.json cikti.xlsx")
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)
    if "kaynak" not in spec:
        sys.exit("JSON içinde 'kaynak' (düzenlenecek .xlsx) alanı olmalı.")
    wb = load_workbook(spec["kaynak"])
    for sira, islem in enumerate(spec.get("islemler", []), start=1):
        try:
            islem_uygula(wb, islem)
        except KeyError as e:
            sys.exit(f"{sira}. işlemde eksik alan: {e}")
        except ValueError as e:
            sys.exit(f"{sira}. işlem: {e}")
    wb.save(sys.argv[2])
    print("Kaydedildi:", sys.argv[2])


if __name__ == "__main__":
    main()
