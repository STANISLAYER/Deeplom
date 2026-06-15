"""
Apply supervisor-requested fixes to diploma_thesis.docx in-place.

1. Title page: 'КИШИНЕВ –2026 Г.' -> 'КИШИНЕВ – 2026 Г.'
2. Title page: add 'lector universitar' after 'Cristian Ulmanu,'
3. Reorder front matter: СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ moves from before АННОТАЦИЯ
   to between ANNOTATION and ВВЕДЕНИЕ.
4. Apply Heading 1 to АННОТАЦИЯ and СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ so they appear in TOC.
5. Populate СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ with abbreviation entries.
6. Page size -> A4 (21.0 x 29.7 cm).
7. Unify body: TNR 12pt, line_spacing 1.5, justify, first-line indent 1.25 cm
   (code listings in Consolas preserved).
8. Add trailing period to all figure captions.
9. Mark TOC field for refresh on next open.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from copy import deepcopy

SRC = "diploma_thesis.docx"

doc = Document(SRC)
paragraphs = doc.paragraphs

# ---------- 1. Title page text fix: 'КИШИНЕВ –2026 Г.' ----------
print("[1] Title page: КИШИНЕВ spacing")
for p in paragraphs[:35]:
    if "КИШИНЕВ" in p.text and "2026" in p.text:
        for r in p.runs:
            if "–2026" in r.text:
                r.text = r.text.replace("–2026", "– 2026")
                print(f"  fixed: {p.text!r}")
                break
        else:
            # fallback: rewrite all runs as single text
            full = p.text.replace("–2026", "– 2026")
            for r in p.runs:
                r.text = ""
            p.runs[0].text = full if p.runs else full
            print(f"  fixed (rebuilt): {p.text!r}")

# ---------- 2. Supervisor position 'lector universitar' ----------
print("[2] Supervisor position")
supervisor_idx = None
for i, p in enumerate(paragraphs[:40]):
    if "Cristian Ulmanu" in p.text and "Научный руководитель" in p.text:
        supervisor_idx = i
        break
if supervisor_idx is not None:
    super_p = paragraphs[supervisor_idx]
    # The director uses an inline line-break pattern: text then a new paragraph "conferențiar universitar"
    # Look at paragraph immediately after — if empty, write there; else insert a new paragraph.
    next_p = paragraphs[supervisor_idx + 1]
    if not next_p.text.strip():
        # reuse this empty paragraph by setting text
        # Find a sibling above with same style and copy its formatting
        if next_p.runs:
            for r in next_p.runs:
                r.text = ""
            next_p.runs[0].text = "lector universitar"
        else:
            new_run = next_p.add_run("lector universitar")
            # match font from super_p first run
            if super_p.runs:
                src_run = super_p.runs[-1]
                if src_run.font.name:
                    new_run.font.name = src_run.font.name
                if src_run.font.size:
                    new_run.font.size = src_run.font.size
        # copy alignment from super_p
        next_p.alignment = super_p.alignment
        print(f"  set next paragraph (idx {supervisor_idx+1}) to 'lector universitar'")
    else:
        # insert a new paragraph after super_p
        new_p = OxmlElement("w:p")
        super_p._element.addnext(new_p)
        # re-parse with python-docx-style
        from docx.text.paragraph import Paragraph
        wrapper = Paragraph(new_p, super_p._parent)
        wrapper.alignment = super_p.alignment
        r = wrapper.add_run("lector universitar")
        if super_p.runs:
            src_run = super_p.runs[-1]
            if src_run.font.name:
                r.font.name = src_run.font.name
            if src_run.font.size:
                r.font.size = src_run.font.size
        print(f"  inserted new paragraph after idx {supervisor_idx}")

# Refresh paragraphs list since we may have added one
paragraphs = doc.paragraphs

# ---------- 6. Page size -> A4 ----------
print("[6] Page size -> A4 (21.0 x 29.7 cm)")
for s in doc.sections:
    s.page_width = Cm(21.0)
    s.page_height = Cm(29.7)

# ---------- 4. Apply Heading 1 to АННОТАЦИЯ and СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ ----------
print("[4] Heading 1 on АННОТАЦИЯ + СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ")

def find_para(text_exact):
    for i, p in enumerate(doc.paragraphs):
        if p.text.strip() == text_exact:
            return i
    return None

annot_idx = find_para("АННОТАЦИЯ")
abbr_idx = find_para("СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ")
print(f"  АННОТАЦИЯ at idx {annot_idx}")
print(f"  СПИСОК at idx {abbr_idx}")

heading1_style = doc.styles["Heading 1"]
if annot_idx is not None:
    doc.paragraphs[annot_idx].style = heading1_style
    print(f"  applied Heading 1 to АННОТАЦИЯ")
if abbr_idx is not None:
    doc.paragraphs[abbr_idx].style = heading1_style
    print(f"  applied Heading 1 to СПИСОК (will be moved next)")

# ---------- 3 + 5. Reorder + populate СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ ----------
print("[3+5] Reorder + populate СПИСОК")

# Re-locate after style changes
abbr_idx = find_para("СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ")
intro_idx = find_para("ВВЕДЕНИЕ")
print(f"  СПИСОК at idx {abbr_idx}, ВВЕДЕНИЕ at idx {intro_idx}")

if abbr_idx is not None and intro_idx is not None and abbr_idx < intro_idx:
    abbr_p = doc.paragraphs[abbr_idx]
    intro_p = doc.paragraphs[intro_idx]
    # Move heading paragraph
    abbr_elem = abbr_p._element
    abbr_elem.getparent().remove(abbr_elem)
    intro_p._element.addprevious(abbr_elem)
    print("  moved СПИСОК heading before ВВЕДЕНИЕ")

# Now add body for abbreviations right after СПИСОК heading, before ВВЕДЕНИЕ
abbr_idx = find_para("СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ")
intro_idx = find_para("ВВЕДЕНИЕ")
abbr_p = doc.paragraphs[abbr_idx]
intro_p = doc.paragraphs[intro_idx]

ABBREVIATIONS = [
    ("API", "Application Programming Interface — программный интерфейс приложения"),
    ("BD", "База Данных"),
    ("CRUD", "Create, Read, Update, Delete — базовые операции с данными"),
    ("DTO", "Data Transfer Object — объект передачи данных"),
    ("HTTP", "HyperText Transfer Protocol — протокол передачи гипертекста"),
    ("IDE", "Integrated Development Environment — интегрированная среда разработки"),
    ("JPA", "Java Persistence API — стандарт работы с реляционными данными в Java"),
    ("JSON", "JavaScript Object Notation — текстовый формат обмена данными"),
    ("JVM", "Java Virtual Machine — виртуальная машина Java"),
    ("JWT", "JSON Web Token — стандарт токенов аутентификации"),
    ("ORM", "Object-Relational Mapping — объектно-реляционное отображение"),
    ("REST", "Representational State Transfer — архитектурный стиль веб-сервисов"),
    ("SPA", "Single Page Application — одностраничное веб-приложение"),
    ("SQL", "Structured Query Language — язык структурированных запросов"),
    ("STOMP", "Simple Text Oriented Messaging Protocol — простой текстовый протокол обмена сообщениями"),
    ("UML", "Unified Modeling Language — унифицированный язык моделирования"),
    ("URL", "Uniform Resource Locator — единый указатель ресурса"),
    ("WebSocket", "протокол двунаправленной связи поверх TCP"),
]

# Remove any existing empty paragraphs between СПИСОК heading and ВВЕДЕНИЕ that
# are remnants — but keep going carefully. Insert new content right after abbr_p.
from docx.text.paragraph import Paragraph

# Insert paragraphs in reverse order using addnext so they appear in correct order
# Order will be: abbr_p, [entry1, entry2, ...], intro_p
prev_elem = abbr_p._element
for code, desc in ABBREVIATIONS:
    new_p = OxmlElement("w:p")
    prev_elem.addnext(new_p)
    wp = Paragraph(new_p, abbr_p._parent)
    wp.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    wp.paragraph_format.first_line_indent = Cm(1.25)
    r = wp.add_run(code)
    r.bold = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(12)
    r2 = wp.add_run(f" — {desc}.")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(12)
    prev_elem = new_p
print(f"  added {len(ABBREVIATIONS)} abbreviation entries")

# ---------- 8. Figure captions: add trailing period ----------
print("[8] Figure captions: trailing periods")
import re
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    m = re.match(r"^(Фигура\s+\d+\.\d+\s+[—-].*)$", t)
    if m and not t.endswith(".") and not t.endswith("。"):
        # add period to last run
        if p.runs:
            p.runs[-1].text = p.runs[-1].text.rstrip() + "."
            print(f"  [{i}] added period: {p.text[:80]}")

# ---------- 7. Unify body formatting ----------
print("[7] Body formatting: TNR 12, line_spacing 1.5, justify, indent")

# Update Normal style globally
normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
# East-Asia font hint for proper TNR rendering of Cyrillic
rPr = normal.element.get_or_add_rPr()
rFonts = rPr.find(qn("w:rFonts"))
if rFonts is None:
    rFonts = OxmlElement("w:rFonts")
    rPr.insert(0, rFonts)
rFonts.set(qn("w:ascii"), "Times New Roman")
rFonts.set(qn("w:hAnsi"), "Times New Roman")
rFonts.set(qn("w:cs"), "Times New Roman")
rFonts.set(qn("w:eastAsia"), "Times New Roman")

normal.paragraph_format.line_spacing = 1.5

# Locate the start of real body: from ВВЕДЕНИЕ onward, but skip
#   - code blocks (Consolas)
#   - headings
#   - figure captions
#   - empty paragraphs
intro_idx = find_para("ВВЕДЕНИЕ")
body_start = intro_idx if intro_idx is not None else 0
print(f"  body start at idx {body_start}")
modified = 0
for i in range(body_start, len(doc.paragraphs)):
    p = doc.paragraphs[i]
    style_name = p.style.name if p.style else ""
    if style_name.startswith("Heading") or style_name == "Title":
        continue
    # skip code (Consolas)
    is_code = any(r.font.name == "Consolas" for r in p.runs)
    if is_code:
        continue
    # skip figure captions (centered) and empty
    t = p.text.strip()
    if not t:
        continue
    if t.startswith("Фигура"):
        continue
    if p.alignment == WD_PARAGRAPH_ALIGNMENT.CENTER:
        continue
    # apply
    p.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing = 1.5
    if style_name == "Normal" and pf.first_line_indent is None:
        pf.first_line_indent = Cm(1.25)
    # set runs to TNR 12 if unset
    for r in p.runs:
        if r.font.name is None:
            r.font.name = "Times New Roman"
            # also set rFonts eastAsia for Cyrillic
            rPr_r = r._element.get_or_add_rPr()
            rfn = rPr_r.find(qn("w:rFonts"))
            if rfn is None:
                rfn = OxmlElement("w:rFonts")
                rPr_r.insert(0, rfn)
            rfn.set(qn("w:ascii"), "Times New Roman")
            rfn.set(qn("w:hAnsi"), "Times New Roman")
            rfn.set(qn("w:eastAsia"), "Times New Roman")
        if r.font.size is None:
            r.font.size = Pt(12)
    modified += 1
print(f"  unified {modified} body paragraphs")

# ---------- 9. Mark TOC field for refresh ----------
print("[9] TOC: mark for refresh on next open")
settings = doc.settings.element
# remove existing updateFields if any
for el in settings.findall(qn("w:updateFields")):
    settings.remove(el)
uf = OxmlElement("w:updateFields")
uf.set(qn("w:val"), "true")
settings.append(uf)
print("  added <w:updateFields w:val='true'/>")

# ---------- Save ----------
doc.save(SRC)
print(f"\nSaved: {SRC}")
