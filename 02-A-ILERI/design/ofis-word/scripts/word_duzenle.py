#!/usr/bin/env python3
"""Mevcut bir Word (.docx) dosyasını JSON'daki işlemlerle düzenler.

Kullanım:  python word_duzenle.py islemler.json cikti.docx
Kurulum:   pip install python-docx   (yorum desteği için sürüm 1.2 veya üstü)

Orijinal dosya değişmez, sonuç yeni dosyaya yazılır.
JSON içinde "kaynak" alanı düzenlenecek .docx dosyasını gösterir.
Bir .docx'i şablon olarak da kullanabilirsin: kaynak olarak ver, yeni içerik ekle.
"""
import copy
import datetime
import json
import sys

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm


def tum_paragraflar(doc):
    """Gövdedeki ve tablo hücrelerindeki tüm paragrafları verir."""
    for p in doc.paragraphs:
        yield p
    for tablo in doc.tables:
        for satir in tablo.rows:
            for hucre in satir.cells:
                for p in hucre.paragraphs:
                    yield p


def bul_degistir(doc, bul, yeni):
    sayac = 0
    for p in tum_paragraflar(doc):
        toplam = p.text.count(bul)
        if toplam == 0 or not p.runs:
            continue
        # Değişiklikten ÖNCE say: aranan metnin kaçı tek bir run'ın içinde?
        run_icinde = sum(run.text.count(bul) for run in p.runs)
        if toplam == run_icinde:
            # Hepsi run içinde: biçim bozulmadan değiştir
            for run in p.runs:
                run.text = run.text.replace(bul, yeni)
        else:
            # Metin run'lara bölünmüş: paragrafı tek run'a indir (karışık biçim kaybolur)
            tam = p.text.replace(bul, yeni)
            p.runs[0].text = tam
            for run in p.runs[1:]:
                run.text = ""
        sayac += toplam
    return sayac


def izlenen_degisiklik(doc, bul, yeni, yazar):
    """Değişikliği 'izleyen değişiklik' olarak yazar (silinen + eklenen).
    Sadece metnin tek bir run içinde olduğu durumları işler."""
    zaman = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    sayac, kimlik = 0, 9000
    for p in tum_paragraflar(doc):
        for run in list(p.runs):
            metin = run.text
            if bul not in metin:
                continue
            onceki, sonraki = metin.split(bul, 1)
            r = run._r
            rpr = r.find(qn("w:rPr"))

            def yeni_run(icerik, silinen=False):
                el = OxmlElement("w:r")
                if rpr is not None:
                    el.append(copy.deepcopy(rpr))
                t = OxmlElement("w:delText" if silinen else "w:t")
                t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                t.text = icerik
                el.append(t)
                return el

            def sarmala(etiket, ic):
                nonlocal kimlik
                kimlik += 1
                el = OxmlElement(etiket)
                el.set(qn("w:id"), str(kimlik))
                el.set(qn("w:author"), yazar)
                el.set(qn("w:date"), zaman)
                el.append(ic)
                return el

            parcalar = []
            if onceki:
                parcalar.append(yeni_run(onceki))
            parcalar.append(sarmala("w:del", yeni_run(bul, silinen=True)))
            if yeni:
                parcalar.append(sarmala("w:ins", yeni_run(yeni)))
            if sonraki:
                parcalar.append(yeni_run(sonraki))
            for el in parcalar:
                r.addprevious(el)
            r.getparent().remove(r)
            sayac += 1
            break  # bu paragraf için bir değişiklik yeter, run listesi değişti
    return sayac


def paragraf_ekle(doc, metin, sonra=None, stil=None):
    yeni = doc.add_paragraph(metin, style=stil)  # önce sona eklenir
    if sonra:
        for p in doc.paragraphs:
            if sonra in p.text and p._p is not yeni._p:
                p._p.addnext(yeni._p)  # hedef paragrafın hemen arkasına taşı
                return True
        print(f"Uyarı: '{sonra}' içeren paragraf bulunamadı, metin sona eklendi.")
    return True


def yorum_ekle(doc, metin_icinde, yorum, yazar):
    for p in doc.paragraphs:
        for run in p.runs:
            if metin_icinde in run.text:
                doc.add_comment(runs=run, text=yorum, author=yazar, initials=yazar[:2].upper())
                return True
    return False


def islem_uygula(doc, islem):
    ad = islem["islem"]
    if ad == "bul_degistir":
        if islem.get("izle"):
            n = izlenen_degisiklik(doc, islem["bul"], islem["yeni"], islem.get("yazar", "Claude"))
            print(f"bul_degistir (izlenen): {n} değişiklik")
        else:
            n = bul_degistir(doc, islem["bul"], islem["yeni"])
            print(f"bul_degistir: {n} değişiklik")
    elif ad == "paragraf_ekle":
        paragraf_ekle(doc, islem["metin"], islem.get("sonra"), islem.get("stil"))
        print("paragraf_ekle: tamam")
    elif ad == "gorsel_ekle":
        doc.add_picture(islem["dosya"], width=Cm(islem.get("genislik_cm", 10)))
        print("gorsel_ekle: tamam")
    elif ad == "yorum_ekle":
        if yorum_ekle(doc, islem["metin_icinde"], islem["yorum"], islem.get("yazar", "Claude")):
            print("yorum_ekle: tamam")
        else:
            print(f"Uyarı: '{islem['metin_icinde']}' bulunamadı, yorum eklenmedi.")
    else:
        raise ValueError(f"Bilinmeyen işlem: {ad!r}")


def main():
    if len(sys.argv) != 3:
        sys.exit("Kullanım: python word_duzenle.py islemler.json cikti.docx")
    with open(sys.argv[1], encoding="utf-8") as f:
        spec = json.load(f)
    if "kaynak" not in spec:
        sys.exit("JSON içinde 'kaynak' (düzenlenecek .docx) alanı olmalı.")
    doc = Document(spec["kaynak"])
    for sira, islem in enumerate(spec.get("islemler", []), start=1):
        try:
            islem_uygula(doc, islem)
        except KeyError as e:
            sys.exit(f"{sira}. işlemde eksik alan: {e}")
        except ValueError as e:
            sys.exit(f"{sira}. işlem: {e}")
    doc.save(sys.argv[2])
    print("Kaydedildi:", sys.argv[2])


if __name__ == "__main__":
    main()
