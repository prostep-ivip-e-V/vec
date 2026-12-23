"""Derive the pandoc reference document from a VDA / PSI recommendation Word document.

pandoc takes the styles, page setup, header and footer from the reference document and
ignores its content. This script copies a recommendation .docx and replaces the body by an
empty one that keeps only the last section properties (page size, margins, header, footer).

Usage: python3 make-reference.py <recommendation.docx> <reference.docx>
"""
import re
import sys
import zipfile

source, target = sys.argv[1], sys.argv[2]
with zipfile.ZipFile(source) as zin, zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "word/document.xml":
            xml = data.decode("utf-8")
            sect = re.findall(r"<w:sectPr\b.*?</w:sectPr>", xml, re.S)[-1]
            body_start = xml.index("<w:body>") + len("<w:body>")
            body_end = xml.index("</w:body>")
            xml = xml[:body_start] + "<w:p/>" + sect + xml[body_end:]
            data = xml.encode("utf-8")
        zout.writestr(item, data)
print(f"{target} written")
