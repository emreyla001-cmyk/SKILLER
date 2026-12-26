#!/usr/bin/env python3
"""JSON tanımından Word (.docx) dosyası üretir.

Kullanım:  python word_olustur.py girdi.json cikti.docx
Kurulum:   pip install python-docx
"""
import json
import sys

from docx import Document


def blok_ekle(doc, blok):
    tur = blok.get("tur")
    if tur == "baslik":
        doc.add_heading(blok["metin"], level=blok.get("seviye", 1))
    elif tur == "paragraf":
        doc.add_paragraph(blok["metin"])
    elif tur == "liste":
        stil = "List Number" if blok.get("numarali") else "List Bullet"
        for oge in blok["ogeler"]:
            doc.add_paragraph(str(oge), style=stil)
    elif tur == "tablo":
        basliklar = blok["basliklar"]
        tablo = doc.add_table(rows=1, cols=len(basliklar))
        tablo.style = "Table Grid"
        for i, b in enumerate(basliklar):
            hucre = tablo.rows[0].cells[i]
            hucre.text = ""
            hucre.paragraphs[0].add_run(str(b)).bold = True
        for satir in blok["satirlar"]:
            hucreler = tablo.add_row().cells
            for i, deger in enumerate(satir):
                hucreler[i].text = str(deger)
    elif tur == "sayfa_sonu":
        doc.add_page_break()
    else:
        raise ValueError(f"Bilinmeyen 'tur' değeri: {tur!r}")


def main():
    if len(sys.argv) != 3:
        sys.exit("Kullanım: python word_olustur.py girdi.json cikti.docx")
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)

    doc = Document()
    if spec.get("baslik"):
        doc.add_heading(spec["baslik"], level=0)
    for sira, blok in enumerate(spec.get("bolumler", []), start=1):
        try:
            blok_ekle(doc, blok)
        except KeyError as e:
            sys.exit(f"{sira}. blokta eksik alan: {e}")
        except ValueError as e:
            sys.exit(f"{sira}. blok: {e}")
    doc.save(sys.argv[2])
    print("Kaydedildi:", sys.argv[2])


if __name__ == "__main__":
    main()
