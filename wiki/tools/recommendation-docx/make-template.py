"""Derive the Word template of the recommendation from a VDA / PSI recommendation document.

The template keeps the front part of the document unchanged: title page (logos, layout),
Disclaimer, Copyright, Contents, List of figures and the section that defines page header
and footer. The chapters after this section are removed and replaced by a marker, at which
assemble.py inserts the generated chapters.

Changes to the front part:
- the paragraphs "Version …" and "Status: …" of the title page and the edition / date in
  the page footers become placeholders ({{version}}, {{status}}, {{date}}),
- the cached entries of the Contents and List of figures fields are removed (Word updates
  the fields when the document is opened, see w:updateFields),
- the styles pandoc uses (e.g. "Compact" for list items) are added, based on the VDA styles;
  pandoc refers to them, but does not define them if the template lacks them.

Usage: python3 make-template.py <recommendation.docx> <template.docx>
"""
import re
import sys
import zipfile

BODY_MARKER = "{{BODY}}"
source, target = sys.argv[1], sys.argv[2]


def text_of(xml):
    return "".join(re.findall(r"<w:t(?:\s[^>]*)?>([^<]*)</w:t>", xml))


def first_rpr(paragraph):
    m = re.search(r"<w:r(?:\s[^>]*)?>\s*(<w:rPr>.*?</w:rPr>)", paragraph, re.S)
    return m.group(1) if m else ""


def with_text(paragraph, text):
    """The paragraph with its properties and a single run with the given text."""
    start = re.match(r"<w:p(?:\s[^>]*)?>", paragraph).group(0)
    ppr = re.search(r"<w:pPr>.*?</w:pPr>", paragraph, re.S)
    run = f'<w:r>{first_rpr(paragraph)}<w:t xml:space="preserve">{text}</w:t></w:r>'
    return start + (ppr.group(0) if ppr else "") + run + "</w:p>"


def paragraphs(body):
    """Top-level blocks of the body: (xml, is_paragraph)."""
    blocks, pos = [], 0
    for m in re.finditer(r"<w:p\b(?:[^>]*/>|.*?</w:p>)|<w:tbl\b.*?</w:tbl>|<w:sdt\b.*?</w:sdt>", body, re.S):
        blocks.append(m.group(0))
    return blocks


def reset_field(blocks, instr_start):
    """Replace a complex field (spanning paragraphs) by the field with a placeholder result."""
    for i, block in enumerate(blocks):
        m = re.search(r'<w:instrText[^>]*>\s*(' + instr_start + r'[^<]*)</w:instrText>', block)
        if not m or 'w:fldCharType="begin"' not in block:
            continue
        instr = m.group(1)
        depth, end = 0, None
        for j in range(i, len(blocks)):
            for kind in re.findall(r'w:fldCharType="(begin|end)"', blocks[j]):
                depth += 1 if kind == "begin" else -1
                if depth == 0:
                    end = j
                    break
            if end is not None:
                break
        start = re.match(r"<w:p(?:\s[^>]*)?>", blocks[i]).group(0)
        ppr = re.search(r"<w:pPr>.*?</w:pPr>", blocks[i], re.S)
        field = (start + (ppr.group(0) if ppr else "")
                 + '<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
                 + f'<w:r><w:instrText xml:space="preserve">{instr}</w:instrText></w:r>'
                 + '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
                 + '<w:r><w:t>Update this field (F9).</w:t></w:r>'
                 + '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>')
        blocks[i:end + 1] = [field]
        return instr
    return None


with zipfile.ZipFile(source) as zin:
    parts = {i.filename: zin.read(i.filename) for i in zin.infolist()}
    infos = {i.filename: i for i in zin.infolist()}

# --- document: keep the front part (first section) ------------------------------------
doc = parts["word/document.xml"].decode("utf-8")
body_start = doc.index("<w:body>") + len("<w:body>")
final_sect = re.findall(r"<w:sectPr\b.*?</w:sectPr>", doc, re.S)[-1]
blocks = paragraphs(doc[body_start:doc.index(final_sect)])

front_end = next(i for i, b in enumerate(blocks) if "<w:sectPr" in b)   # end of section 1
blocks = blocks[:front_end + 1]

for i, block in enumerate(blocks):
    text = text_of(block)
    if text.startswith("Version "):
        blocks[i] = with_text(block, "Version {{version}}")
    elif text.startswith("Status: "):
        blocks[i] = with_text(block, "Status: {{status}}")

toc = reset_field(blocks, "TOC \\\\o")
tof = reset_field(blocks, "TOC \\\\h \\\\z \\\\c")
print(f"Contents field: {toc!r}, List of figures field: {tof!r}")

marker = f'<w:p><w:r><w:t>{BODY_MARKER}</w:t></w:r></w:p>'
doc = doc[:body_start] + "".join(blocks) + marker + final_sect + "</w:body></w:document>"
parts["word/document.xml"] = doc.encode("utf-8")

# --- footers: version and date ---------------------------------------------------------
for name in [n for n in parts if re.match(r"word/footer\d+\.xml$", n)]:
    xml = parts[name].decode("utf-8")

    def footer_paragraph(m):
        p = m.group(0)
        text = text_of(p)
        if " / V " not in text:
            return p
        prefix = text[:text.index(" / V ")]
        return with_text(p, f"{prefix} / V {{{{version}}}} / {{{{date}}}}")

    parts[name] = re.sub(r"<w:p\b.*?</w:p>", footer_paragraph, xml, flags=re.S).encode("utf-8")

# --- styles used by pandoc, based on the VDA styles --------------------------------------
PANDOC_STYLES = {
    "Compact": '<w:style w:type="paragraph" w:customStyle="1" w:styleId="Compact"><w:name w:val="Compact"/>'
               '<w:basedOn w:val="VDABlocktext"/><w:qFormat/><w:pPr><w:spacing w:before="0" w:after="60"/></w:pPr></w:style>',
    "FirstParagraph": '<w:style w:type="paragraph" w:customStyle="1" w:styleId="FirstParagraph"><w:name w:val="First Paragraph"/>'
                      '<w:basedOn w:val="VDABlocktext"/><w:next w:val="VDABlocktext"/><w:qFormat/></w:style>',
    "DefinitionTerm": '<w:style w:type="paragraph" w:customStyle="1" w:styleId="DefinitionTerm"><w:name w:val="Definition Term"/>'
                      '<w:basedOn w:val="VDABlocktext"/><w:next w:val="Definition"/><w:pPr><w:keepNext/><w:spacing w:after="0"/></w:pPr>'
                      '<w:rPr><w:b/></w:rPr></w:style>',
    "Definition": '<w:style w:type="paragraph" w:customStyle="1" w:styleId="Definition"><w:name w:val="Definition"/>'
                  '<w:basedOn w:val="VDABlocktext"/><w:pPr><w:ind w:left="567"/></w:pPr></w:style>',
    "ImageCaption": '<w:style w:type="paragraph" w:customStyle="1" w:styleId="ImageCaption"><w:name w:val="Image Caption"/>'
                    '<w:basedOn w:val="Beschriftung"/></w:style>',
    "TableCaption": '<w:style w:type="paragraph" w:customStyle="1" w:styleId="TableCaption"><w:name w:val="Table Caption"/>'
                    '<w:basedOn w:val="Beschriftung"/></w:style>',
    "CaptionedFigure": '<w:style w:type="paragraph" w:customStyle="1" w:styleId="CaptionedFigure"><w:name w:val="Captioned Figure"/>'
                       '<w:basedOn w:val="VDABlocktext"/><w:pPr><w:keepNext/></w:pPr></w:style>',
    "VerbatimChar": '<w:style w:type="character" w:customStyle="1" w:styleId="VerbatimChar"><w:name w:val="Verbatim Char"/>'
                    '<w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:sz w:val="18"/></w:rPr></w:style>',
    "FigureTable": '<w:style w:type="table" w:customStyle="1" w:styleId="FigureTable"><w:name w:val="Figure Table"/>'
                   '<w:basedOn w:val="NormaleTabelle"/></w:style>',
}
styles = parts["word/styles.xml"].decode("utf-8")
present = set(re.findall(r'w:styleId="([^"]+)"', styles))
added = [xml for style_id, xml in PANDOC_STYLES.items() if style_id not in present]
parts["word/styles.xml"] = styles.replace("</w:styles>", "".join(added) + "</w:styles>").encode("utf-8")
print(f"pandoc styles added: {len(added)}")

# --- settings: update fields (Contents, List of figures) when the document is opened ------
settings = parts["word/settings.xml"].decode("utf-8")
if "<w:updateFields" not in settings:
    settings = re.sub(r"(<w:settings\b[^>]*>)", r'\1<w:updateFields w:val="true"/>', settings, count=1)
parts["word/settings.xml"] = settings.encode("utf-8")

with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zout:
    for name, data in parts.items():
        zout.writestr(infos[name], data)
print(f"{target} written")
