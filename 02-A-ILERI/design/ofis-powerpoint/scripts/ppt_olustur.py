#!/usr/bin/env python3
"""JSON tanımından PowerPoint (.pptx) dosyası üretir.

Kullanım:  python ppt_olustur.py girdi.json cikti.pptx
Kurulum:   pip install python-pptx
"""
import json
import sys

from pptx import Presentation

KAPAK, ICERIK = 0, 1  # python-pptx varsayılan şablonundaki yerleşim numaraları


def slayt_ekle(prs, slayt, sira):
    tur = slayt.get("tur", "icerik")

    if tur == "kapak":
        s = prs.slides.add_slide(prs.slide_layouts[KAPAK])
        s.shapes.title.text = slayt["baslik"]
        if slayt.get("altbaslik"):
            s.placeholders[1].text = slayt["altbaslik"]
    elif tur == "icerik":
        s = prs.slides.add_slide(prs.slide_layouts[ICERIK])
        s.shapes.title.text = slayt["baslik"]
        govde = s.placeholders[1].text_frame
        if "maddeler" in slayt:
            maddeler = slayt["maddeler"]
            govde.text = str(maddeler[0]) if maddeler else ""
            for madde in maddeler[1:]:
                govde.add_paragraph().text = str(madde)
        else:
            govde.text = slayt.get("metin", "")
    else:
        raise ValueError(f"Bilinmeyen 'tur' değeri: {tur!r}")

    if slayt.get("notlar"):
        s.notes_slide.notes_text_frame.text = slayt["notlar"]


def main():
    if len(sys.argv) != 3:
        sys.exit("Kullanım: python ppt_olustur.py girdi.json cikti.pptx")
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)

    slaytlar = spec.get("slaytlar")
    if not slaytlar:
        sys.exit("JSON içinde en az bir 'slaytlar' girdisi olmalı.")

    prs = Presentation()
    for sira, slayt in enumerate(slaytlar, start=1):
        try:
            slayt_ekle(prs, slayt, sira)
        except KeyError as e:
            sys.exit(f"{sira}. slaytta eksik alan: {e}")
        except ValueError as e:
            sys.exit(f"{sira}. slayt: {e}")
        if len(slayt.get("maddeler", [])) > 7:
            print(f"Uyarı: {sira}. slaytta 7'den fazla madde var, taşabilir.")
    prs.save(sys.argv[2])
    print("Kaydedildi:", sys.argv[2])


if __name__ == "__main__":
    main()
