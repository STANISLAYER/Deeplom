"""
Remove АННОТАЦИЯ, ADNOTARE, ANNOTATION, СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ
from the auto-TOC by stripping their Heading 1 style.
Replace with direct formatting (centered, bold, 14pt TNR) to keep heading look.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = "diploma_thesis.docx"
TARGETS = {"АННОТАЦИЯ", "ADNOTARE", "ANNOTATION", "СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ"}

doc = Document(SRC)
normal_style = doc.styles["Normal"]

modified = []
for i, p in enumerate(doc.paragraphs):
    text = p.text.strip()
    if text in TARGETS and p.style.name == "Heading 1":
        # Switch style
        p.style = normal_style

        # Clean any inherited outlineLvl from direct pPr (just in case)
        pPr = p._element.find(qn("w:pPr"))
        if pPr is not None:
            for tag in ("w:outlineLvl",):
                el = pPr.find(qn(tag))
                if el is not None:
                    pPr.remove(el)

        # Apply direct formatting
        p.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        pf = p.paragraph_format
        pf.first_line_indent = Cm(0)
        pf.space_before = Pt(0)
        pf.space_after = Pt(12)
        pf.keep_with_next = True
        pf.page_break_before = True

        # Rebuild run with bold 14pt TNR
        for r in list(p.runs):
            r.text = ""
        if p.runs:
            r = p.runs[0]
            r.text = text
        else:
            r = p.add_run(text)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(14)
        # eastAsia font hint for cyrillic
        rPr = r._element.get_or_add_rPr()
        rFonts = rPr.find(qn("w:rFonts"))
        if rFonts is None:
            rFonts = OxmlElement("w:rFonts")
            rPr.insert(0, rFonts)
        rFonts.set(qn("w:ascii"), "Times New Roman")
        rFonts.set(qn("w:hAnsi"), "Times New Roman")
        rFonts.set(qn("w:eastAsia"), "Times New Roman")

        modified.append((i, text))

print(f"Modified {len(modified)} paragraphs:")
for i, t in modified:
    print(f"  [{i}] {t}")

# Re-mark TOC for refresh
settings = doc.settings.element
for el in settings.findall(qn("w:updateFields")):
    settings.remove(el)
uf = OxmlElement("w:updateFields")
uf.set(qn("w:val"), "true")
settings.append(uf)
print("Marked TOC for refresh")

doc.save(SRC)
print(f"Saved: {SRC}")
