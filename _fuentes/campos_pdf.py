"""Agrega campos rellenables al PDF generado por build.js.
Uso: python3 _fuentes/campos_pdf.py mi-negocio-en-una-pagina
Lee _fuentes/.build/<slug>/base.pdf + campos.json y escribe materiales/<slug>/<slug>.pdf
"""
import json
import sys
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, BooleanObject, DictionaryObject, FloatObject,
                           NameObject, NumberObject, TextStringObject)

slug = sys.argv[1] if len(sys.argv) > 1 else "mi-negocio-en-una-pagina"
root = Path(__file__).resolve().parent
tmp = root / ".build" / slug
out = root.parent / "materiales" / slug / f"{slug}.pdf"

data = json.loads((tmp / "campos.json").read_text())
writer = PdfWriter(clone_from=PdfReader(tmp / "base.pdf"))

helv = DictionaryObject({
    NameObject("/Type"): NameObject("/Font"),
    NameObject("/Subtype"): NameObject("/Type1"),
    NameObject("/BaseFont"): NameObject("/Helvetica"),
    NameObject("/Encoding"): NameObject("/WinAnsiEncoding"),
})
helv_ref = writer._add_object(helv)

fields = ArrayObject()
page_annots = {}

for f in data["fields"]:
    page = writer.pages[f.get("page", data.get("page", 1))]
    page_h = float(page.mediabox.height)
    annots = page_annots.setdefault(id(page), (page, page.get("/Annots").get_object() if page.get("/Annots") is not None else ArrayObject()))[1]
    multi = f["multi"]
    # en campos de una línea, el área útil queda justo sobre la línea
    x1, y_top, w, h = f["x"], f["y"], f["w"], f["h"]
    if not multi:
        y_top, h = y_top + h - 15, 15
    rect = [x1, page_h - (y_top + h), x1 + w, page_h - y_top]
    size = 9 if multi else 9.5
    field = DictionaryObject({
        NameObject("/Type"): NameObject("/Annot"),
        NameObject("/Subtype"): NameObject("/Widget"),
        NameObject("/FT"): NameObject("/Tx"),
        NameObject("/T"): TextStringObject(f["name"]),
        NameObject("/Rect"): ArrayObject([FloatObject(round(v, 2)) for v in rect]),
        NameObject("/F"): NumberObject(4),
        NameObject("/Ff"): NumberObject(4096 if multi else 0),
        NameObject("/DA"): TextStringObject(f"/Helv {size} Tf 0.388 0 1 rg"),
        NameObject("/MK"): DictionaryObject(),
        NameObject("/P"): page.indirect_reference,
    })
    ref = writer._add_object(field)
    annots.append(ref)
    fields.append(ref)

for page, annots in page_annots.values():
    page[NameObject("/Annots")] = annots
writer._root_object[NameObject("/AcroForm")] = DictionaryObject({
    NameObject("/Fields"): fields,
    NameObject("/NeedAppearances"): BooleanObject(True),
    NameObject("/DA"): TextStringObject("/Helv 9 Tf 0.388 0 1 rg"),
    NameObject("/DR"): DictionaryObject({NameObject("/Font"): DictionaryObject({NameObject("/Helv"): helv_ref})}),
})
import re
titulo = re.search(r"<title>(.*?)</title>", (root / slug / "plantilla.html").read_text()).group(1)
writer.add_metadata({"/Title": titulo, "/Author": "Alexandra Fernández · alexitta marketing"})
with open(out, "wb") as fh:
    writer.write(fh)
print("ok", out, len(fields), "campos")
