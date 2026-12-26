#!/usr/bin/env python3
"""Taranmış (görsel) PDF'lerden OCR ile metin çıkarır, istenirse aranabilir PDF üretir.

Kullanım:
  python pdf_ocr.py girdi.pdf                       # metni ekrana yazar
  python pdf_ocr.py girdi.pdf --pdf aranabilir.pdf  # ayrıca aranabilir PDF üretir
  python pdf_ocr.py girdi.pdf --dil tur+eng         # dil seçimi (varsayılan: tur+eng)

Kurulum:
  pip install pypdf pillow
  Tesseract OCR programı kurulu olmalı (Windows: UB Mannheim kurulumu, Türkçe dil paketiyle).
Yalnızca sayfası gömülü görsel olan (taranmış) PDF'lerde çalışır.
"""
import os
import shutil
import subprocess
import sys
import tempfile

from pypdf import PdfReader, PdfWriter


def mevcut_diller():
    cikti = subprocess.run(["tesseract", "--list-langs"], capture_output=True, text=True).stdout
    return {s.strip() for s in cikti.splitlines()[1:] if s.strip()}


def dil_dogrula(dil):
    var = mevcut_diller()
    secilen = [d for d in dil.split("+") if d in var]
    eksik = [d for d in dil.split("+") if d not in var]
    if eksik:
        print(f"Uyarı: '{', '.join(eksik)}' dil paketi kurulu değil.", file=sys.stderr)
    if not secilen:
        sys.exit(f"İstenen dil paketi yok. Kurulu diller: {sorted(var)}")
    return "+".join(secilen)


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("--"):
        sys.exit("Kullanım: python pdf_ocr.py girdi.pdf [--pdf cikti.pdf] [--dil tur+eng]")
    girdi, cikti_pdf, dil = args[0], None, "tur+eng"
    if "--pdf" in args:
        cikti_pdf = args[args.index("--pdf") + 1]
    if "--dil" in args:
        dil = args[args.index("--dil") + 1]
    if shutil.which("tesseract") is None:
        sys.exit("Tesseract OCR programı bulunamadı. Önce kur ve PATH'e ekle.")
    dil = dil_dogrula(dil)

    okuyucu = PdfReader(girdi)
    yazici = PdfWriter() if cikti_pdf else None
    with tempfile.TemporaryDirectory() as gecici:
        for no, sayfa in enumerate(okuyucu.pages, start=1):
            gorseller = list(sayfa.images)
            print(f"--- Sayfa {no} ---")
            if not gorseller:
                print("(Bu sayfada gömülü görsel yok, OCR atlandı.)")
                continue
            yol = os.path.join(gecici, f"s{no}{os.path.splitext(gorseller[0].name)[1] or '.png'}")
            with open(yol, "wb") as f:
                f.write(gorseller[0].data)
            metin = subprocess.run(["tesseract", yol, "stdout", "-l", dil],
                                   capture_output=True, text=True).stdout
            print(metin.strip())
            if yazici is not None:
                taban = os.path.join(gecici, f"out{no}")
                subprocess.run(["tesseract", yol, taban, "-l", dil, "pdf"], capture_output=True)
                if os.path.exists(taban + ".pdf"):
                    yazici.add_page(PdfReader(taban + ".pdf").pages[0])
        if yazici is not None and len(yazici.pages):
            with open(cikti_pdf, "wb") as f:
                yazici.write(f)
            print(f"\nAranabilir PDF yazıldı -> {cikti_pdf}")


if __name__ == "__main__":
    main()
