#!/usr/bin/env python3
"""PDF'in her sayfasına çapraz, yarı saydam yazı filigranı ekler.

Kullanım:  python pdf_filigran.py girdi.pdf cikti.pdf "TASLAK"
Kurulum:   pip install pypdf reportlab
Türkçe karakter için sistemde Arial veya DejaVu Sans fontu aranır.
"""
import io
import os
import sys

from pypdf import PdfReader, PdfWriter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

FONT_ADAYLARI = [
    "C:/Windows/Fonts/arial.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/dejavu/DejaVuSans.ttf",
    "/Library/Fonts/Arial.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
]


def font_kaydet():
    for yol in FONT_ADAYLARI:
        if os.path.exists(yol):
            pdfmetrics.registerFont(TTFont("Ana", yol))
            return
    sys.exit("Türkçe karakter destekleyen font bulunamadı (Arial veya DejaVu Sans kurulu olmalı).")


def filigran_sayfasi(genislik, yukseklik, yazi):
    tampon = io.BytesIO()
    c = canvas.Canvas(tampon, pagesize=(genislik, yukseklik))
    c.setFont("Ana", min(genislik, yukseklik) / 6)
    c.setFillColorRGB(0.5, 0.5, 0.5)
    c.setFillAlpha(0.25)
    c.translate(genislik / 2, yukseklik / 2)
    c.rotate(45)
    c.drawCentredString(0, 0, yazi)
    c.save()
    tampon.seek(0)
    return PdfReader(tampon).pages[0]


def main():
    if len(sys.argv) != 4:
        sys.exit('Kullanım: python pdf_filigran.py girdi.pdf cikti.pdf "TASLAK"')
    font_kaydet()
    okuyucu = PdfReader(sys.argv[1])
    yazici = PdfWriter()
    for sayfa in okuyucu.pages:
        g, y = float(sayfa.mediabox.width), float(sayfa.mediabox.height)
        sayfa.merge_page(filigran_sayfasi(g, y, sys.argv[3]))
        yazici.add_page(sayfa)
    with open(sys.argv[2], "wb") as f:
        yazici.write(f)
    print(f"Filigran eklendi ({len(okuyucu.pages)} sayfa) -> {sys.argv[2]}")


if __name__ == "__main__":
    main()
