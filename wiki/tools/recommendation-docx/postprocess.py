"""Adapt a pandoc .docx to the VDA / PSI recommendation template.

1. Heading numbering: the heading styles of the VDA template are numbered by Word list
   numbering (w:numPr in the style refers to a w:num). pandoc keeps the abstract numbering
   definitions of the reference document, but drops its w:num instances, so the headings
   would lose their numbers. The missing w:num elements are copied from the reference.
2. Table style: pandoc assigns the table style "Table"; the VDA template uses the table
   style given as third argument (default: Tabellenraster, i.e. "Table Grid").

Usage: python3 postprocess.py <document.docx> <reference.docx> [table-style-id]
"""
import re
import shutil
import sys
import tempfile
import zipfile

document, reference = sys.argv[1], sys.argv[2]
table_style = sys.argv[3] if len(sys.argv) > 3 else "Tabellenraster"

ref_numbering = zipfile.ZipFile(reference).read("word/numbering.xml").decode("utf-8")
ref_nums = {m.group(1): m.group(0)
            for m in re.finditer(r'<w:num w:numId="(\d+)"[^>]*>.*?</w:num>', ref_numbering, re.S)}


def fix_numbering(xml):
    present = set(re.findall(r'<w:num w:numId="(\d+)"', xml))
    abstract = set(re.findall(r'<w:abstractNum [^>]*w:abstractNumId="(\d+)"', xml))
    missing = [num for num_id, num in ref_nums.items()
               if num_id not in present
               and re.search(r'<w:abstractNumId w:val="(\d+)"', num).group(1) in abstract]
    # w:num elements follow all w:abstractNum elements.
    pos = xml.find("<w:num ")
    pos = pos if pos >= 0 else xml.index("</w:numbering>")
    print(f"numbering: restored {len(missing)} of {len(ref_nums)} numbering instances")
    return xml[:pos] + "".join(missing) + xml[pos:]


def fix_tables(xml):
    xml, count = re.subn(r'<w:tblStyle w:val="Table"\s*/>', f'<w:tblStyle w:val="{table_style}" />', xml)
    print(f"tables: {count} tables use the style {table_style}")
    return xml


tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".docx").name
with zipfile.ZipFile(document) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "word/numbering.xml":
            data = fix_numbering(data.decode("utf-8")).encode("utf-8")
        elif item.filename == "word/document.xml":
            data = fix_tables(data.decode("utf-8")).encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, document)
