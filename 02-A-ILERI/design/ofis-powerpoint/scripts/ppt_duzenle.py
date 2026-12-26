#!/usr/bin/env python3
"""Mevcut bir PowerPoint (.pptx) dosyasını JSON'daki işlemlerle düzenler.

Kullanım:  python ppt_duzenle.py islemler.json cikti.pptx
Kurulum:   pip install python-pptx

Orijinal dosya değişmez, sonuç yeni dosyaya yazılır.
JSON içinde "kaynak" alanı düzenlenecek .pptx dosyasını gösterir.
Hazır bir tasarım (.pptx) kaynak olarak verilirse yeni slaytlar onun
yerleşimleriyle eklenir; yani tasarım şablon gibi kullanılabilir.
Slayt numaraları 1'den başlar.
"""
import json
import sys

from pptx import Presentation
from pptx.util import Cm


def yerlesim_sec(prs):
    """Başlık + içerik yerleşimini ada göre, bulunamazsa sırayla dener."""
    for yerlesim in prs.slide_layouts:
        ad = yerlesim.name.lower()
        if "title and content" in ad or "başlık ve içerik" in ad:
            return yerlesim
    return prs.slide_layouts[1] if len(prs.slide_layouts) > 1 else prs.slide_layouts[0]


def slayt_al(prs, no):
    if not 1 <= no <= len(prs.slides):
        raise ValueError(f"Slayt {no} yok. Sunumda {len(prs.slides)} slayt var.")
    return prs.slides[no - 1]


def slayt_tasi(prs, eski_no, yeni_no):
    liste = prs.slides._sldIdLst
    ogeler = list(liste)
    if not (1 <= eski_no <= len(ogeler) and 1 <= yeni_no <= len(ogeler)):
        raise ValueError(f"Slayt numaraları 1 ile {len(ogeler)} arasında olmalı.")
    el = ogeler[eski_no - 1]
    liste.remove(el)
    liste.insert(yeni_no - 1, el)


def slayt_sil(prs, no):
    slayt_al(prs, no)  # numarayı doğrula
    liste = prs.slides._sldIdLst
    el = list(liste)[no - 1]
    prs.part.drop_rel(el.rId)
    liste.remove(el)


def metin_cercevelerini_gez(slayt):
    for sekil in slayt.shapes:
        if sekil.has_text_frame:
            yield sekil.text_frame
        if getattr(sekil, "has_table", False) and sekil.has_table:
            for satir in sekil.table.rows:
                for hucre in satir.cells:
                    yield hucre.text_frame


def metin_degistir(prs, bul, yeni):
    sayac = 0
    for slayt in prs.slides:
        for cerceve in metin_cercevelerini_gez(slayt):
            for p in cerceve.paragraphs:
                toplam = p.text.count(bul)
                if toplam == 0 or not p.runs:
                    continue
                # Değişiklikten ÖNCE say: aranan metnin kaçı tek bir run'ın içinde?
                run_icinde = sum(run.text.count(bul) for run in p.runs)
                if toplam == run_icinde:
                    for run in p.runs:
                        run.text = run.text.replace(bul, yeni)
                else:  # run'lara bölünmüşse tek run'a indir (karışık biçim kaybolur)
                    p.runs[0].text = p.text.replace(bul, yeni)
                    for run in p.runs[1:]:
                        run.text = ""
                sayac += toplam
    return sayac


def slayt_ekle(prs, islem):
    slayt = prs.slides.add_slide(yerlesim_sec(prs))
    if slayt.shapes.title is not None:
        slayt.shapes.title.text = islem["baslik"]
    govde = next((ph for ph in slayt.placeholders if ph.placeholder_format.idx == 1), None)
    if govde is not None:
        maddeler = islem.get("maddeler") or [islem.get("metin", "")]
        govde.text_frame.text = str(maddeler[0])
        for madde in maddeler[1:]:
            govde.text_frame.add_paragraph().text = str(madde)
    if islem.get("notlar"):
        slayt.notes_slide.notes_text_frame.text = islem["notlar"]
    if "konum" in islem:
        slayt_tasi(prs, len(prs.slides), int(islem["konum"]))


def islem_uygula(prs, islem):
    ad = islem["islem"]
    if ad == "metin_degistir":
        print(f"metin_degistir: {metin_degistir(prs, islem['bul'], islem['yeni'])} değişiklik")
    elif ad == "slayt_ekle":
        slayt_ekle(prs, islem)
        print("slayt_ekle: tamam")
    elif ad == "slayt_sil":
        slayt_sil(prs, int(islem["no"]))
        print("slayt_sil: tamam")
    elif ad == "slayt_tasi":
        slayt_tasi(prs, int(islem["no"]), int(islem["hedef"]))
        print("slayt_tasi: tamam")
    elif ad == "gorsel_ekle":
        slayt = slayt_al(prs, int(islem["slayt"]))
        slayt.shapes.add_picture(islem["dosya"], Cm(islem.get("sol_cm", 2)),
                                 Cm(islem.get("ust_cm", 5)), width=Cm(islem.get("genislik_cm", 8)))
        print("gorsel_ekle: tamam")
    elif ad == "not_yaz":
        slayt = slayt_al(prs, int(islem["slayt"]))
        slayt.notes_slide.notes_text_frame.text = islem["metin"]
        print("not_yaz: tamam")
    else:
        raise ValueError(f"Bilinmeyen işlem: {ad!r}")


def main():
    if len(sys.argv) != 3:
        sys.exit("Kullanım: python ppt_duzenle.py islemler.json cikti.pptx")
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)
    if "kaynak" not in spec:
        sys.exit("JSON içinde 'kaynak' (düzenlenecek .pptx) alanı olmalı.")
    prs = Presentation(spec["kaynak"])
    for sira, islem in enumerate(spec.get("islemler", []), start=1):
        try:
            islem_uygula(prs, islem)
        except KeyError as e:
            sys.exit(f"{sira}. işlemde eksik alan: {e}")
        except ValueError as e:
            sys.exit(f"{sira}. işlem: {e}")
    prs.save(sys.argv[2])
    print("Kaydedildi:", sys.argv[2])


if __name__ == "__main__":
    main()
