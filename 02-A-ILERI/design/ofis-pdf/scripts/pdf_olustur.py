#!/usr/bin/env python3
"""JSON tanımından PDF üretir (ofis-word ile aynı JSON formatı).

Kullanım:  python pdf_olustur.py girdi.json cikti.pdf
Kurulum:   pip install reportlab

Türkçe karakterler için sistemde Arial veya DejaVu Sans fontu aranır.
"""
import json
import os
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

# (normal, kalın) font dosyası çiftleri: Windows, Linux, macOS
FONT_ADAYLARI = [
    ("C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf"),
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    ("/usr/share/fonts/dejavu/DejaVuSans.ttf", "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf"),
    ("/Library/Fonts/Arial.ttf", "/Library/Fonts/Arial Bold.ttf"),
    ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
]


def font_kaydet():
    for normal, kalin in FONT_ADAYLARI:
        if os.path.exists(normal) and os.path.exists(kalin):
            pdfmetrics.registerFont(TTFont("Ana", normal))
            pdfmetrics.registerFont(TTFont("AnaKalin", kalin))
            return
    sys.exit("Türkçe karakter destekleyen font bulunamadı (Arial veya DejaVu Sans kurulu olmalı).")


def ogeleri_olustur(spec):
    metin = ParagraphStyle("metin", fontName="Ana", fontSize=11, leading=15, spaceAfter=6)
    basliklar = {
        0: ParagraphStyle("b0", fontName="AnaKalin", fontSize=20, leading=24, spaceAfter=12),
        1: ParagraphStyle("b1", fontName="AnaKalin", fontSize=15, leading=19, spaceBefore=10, spaceAfter=6),
        2: ParagraphStyle("b2", fontName="AnaKalin", fontSize=12.5, leading=16, spaceBefore=8, spaceAfter=4),
        3: ParagraphStyle("b3", fontName="AnaKalin", fontSize=11.5, leading=15, spaceBefore=6, spaceAfter=3),
    }
    ogeler = []
    if spec.get("baslik"):
        ogeler.append(Paragraph(escape(spec["baslik"]), basliklar[0]))

    for sira, blok in enumerate(spec.get("bolumler", []), start=1):
        tur = blok.get("tur")
        try:
            if tur == "baslik":
                ogeler.append(Paragraph(escape(blok["metin"]), basliklar.get(blok.get("seviye", 1), basliklar[1])))
            elif tur == "paragraf":
                ogeler.append(Paragraph(escape(blok["metin"]), metin))
            elif tur == "liste":
                for i, oge in enumerate(blok["ogeler"], start=1):
                    isaret = f"{i}." if blok.get("numarali") else "•"
                    ogeler.append(Paragraph(f"{isaret} {escape(str(oge))}", metin))
            elif tur == "tablo":
                satirlar = [[str(h) for h in blok["basliklar"]]] + [[str(d) for d in s] for s in blok["satirlar"]]
                t = Table(satirlar, repeatRows=1)
                t.setStyle(TableStyle([
                    ("FONTNAME", (0, 0), (-1, 0), "AnaKalin"),
                    ("FONTNAME", (0, 1), (-1, -1), "Ana"),
                    ("FONTSIZE", (0, 0), (-1, -1), 10),
                    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9E2F3")),
                    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ]))
                ogeler.extend([t, Spacer(1, 8)])
            elif tur == "sayfa_sonu":
                ogeler.append(PageBreak())
            else:
                sys.exit(f"{sira}. blok: bilinmeyen 'tur' değeri: {tur!r}")
        except KeyError as e:
            sys.exit(f"{sira}. blokta eksik alan: {e}")
    return ogeler


def main():
    if len(sys.argv) != 3:
        sys.exit("Kullanım: python pdf_olustur.py girdi.json cikti.pdf")
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)
    font_kaydet()
    doc = SimpleDocTemplate(sys.argv[2], pagesize=A4,
                            leftMargin=2 * cm, rightMargin=2 * cm, topMargin=2 * cm, bottomMargin=2 * cm)
    doc.build(ogeleri_olustur(spec))
    print("Kaydedildi:", sys.argv[2])


if __name__ == "__main__":
    main()
