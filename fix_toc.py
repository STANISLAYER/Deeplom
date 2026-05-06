# -*- coding: utf-8 -*-
"""
1. Revert colored hyperlinks in TOC back to plain text
2. Apply Word Heading styles to all chapter/section headings
3. Replace manual TOC with an auto-generated TOC field (Оглавление)
   User needs to update it in Word: right-click TOC → Update Field → Update entire table
"""
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from copy import deepcopy

path = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/diploma_thesis.docx'
doc = Document(path)

def set_run(run, size=12, bold=False, italic=False, name='Times New Roman'):
    run.font.size = Pt(size)
    run.font.name = name
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = RGBColor(0, 0, 0)  # Black
    rPr = run._element.get_or_add_rPr()
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), name)
    rFonts.set(qn('w:hAnsi'), name)
    rFonts.set(qn('w:cs'), name)
    rPr.insert(0, rFonts)

# ============================================================
# STEP 1: Configure Heading styles to look like our formatting
# ============================================================
print('Step 1: Configuring Heading styles...')

# Heading 1 — for chapter titles (14pt, bold, center, CAPS)
h1_style = doc.styles['Heading 1']
h1_style.font.name = 'Times New Roman'
h1_style.font.size = Pt(14)
h1_style.font.bold = True
h1_style.font.color.rgb = RGBColor(0, 0, 0)
h1_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
h1_style.paragraph_format.space_before = Pt(0)
h1_style.paragraph_format.space_after = Pt(14)
h1_style.paragraph_format.first_line_indent = Cm(0)
h1_style.paragraph_format.line_spacing = 1.5
# Remove numbering
h1_rPr = h1_style.element.find(qn('w:rPr'))
if h1_rPr is None:
    h1_rPr = OxmlElement('w:rPr')
    h1_style.element.append(h1_rPr)
rFonts = OxmlElement('w:rFonts')
rFonts.set(qn('w:ascii'), 'Times New Roman')
rFonts.set(qn('w:hAnsi'), 'Times New Roman')
rFonts.set(qn('w:cs'), 'Times New Roman')
h1_rPr.insert(0, rFonts)

# Heading 2 — for section titles (12pt, bold, left with indent)
h2_style = doc.styles['Heading 2']
h2_style.font.name = 'Times New Roman'
h2_style.font.size = Pt(12)
h2_style.font.bold = True
h2_style.font.color.rgb = RGBColor(0, 0, 0)
h2_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
h2_style.paragraph_format.space_before = Pt(12)
h2_style.paragraph_format.space_after = Pt(8)
h2_style.paragraph_format.first_line_indent = Cm(1.25)
h2_style.paragraph_format.line_spacing = 1.5
h2_rPr = h2_style.element.find(qn('w:rPr'))
if h2_rPr is None:
    h2_rPr = OxmlElement('w:rPr')
    h2_style.element.append(h2_rPr)
rFonts2 = OxmlElement('w:rFonts')
rFonts2.set(qn('w:ascii'), 'Times New Roman')
rFonts2.set(qn('w:hAnsi'), 'Times New Roman')
rFonts2.set(qn('w:cs'), 'Times New Roman')
h2_rPr.insert(0, rFonts2)

# Heading 3 — for subsection titles (12pt, bold italic)
h3_style = doc.styles['Heading 3']
h3_style.font.name = 'Times New Roman'
h3_style.font.size = Pt(12)
h3_style.font.bold = True
h3_style.font.italic = True
h3_style.font.color.rgb = RGBColor(0, 0, 0)
h3_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
h3_style.paragraph_format.space_before = Pt(10)
h3_style.paragraph_format.space_after = Pt(6)
h3_style.paragraph_format.first_line_indent = Cm(1.25)
h3_style.paragraph_format.line_spacing = 1.5
h3_rPr = h3_style.element.find(qn('w:rPr'))
if h3_rPr is None:
    h3_rPr = OxmlElement('w:rPr')
    h3_style.element.append(h3_rPr)
rFonts3 = OxmlElement('w:rFonts')
rFonts3.set(qn('w:ascii'), 'Times New Roman')
rFonts3.set(qn('w:hAnsi'), 'Times New Roman')
rFonts3.set(qn('w:cs'), 'Times New Roman')
h3_rPr.insert(0, rFonts3)

print('  Heading styles configured.')

# ============================================================
# STEP 2: Apply Heading styles to all headings in the document
# ============================================================
print('Step 2: Applying Heading styles to document headings...')

# Chapter titles (Heading 1) — centered, uppercase, bold 14pt
heading1_texts = [
    'СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ',
    'АННОТАЦИЯ',
    'ADNOTARE',
    'ANNOTATION',
    'ВВЕДЕНИЕ',
    'ЗАКЛЮЧЕНИЕ',
    'БИБЛИОГРАФИЯ',
    'ПРИЛОЖЕНИЯ',
]

heading1_partial = [
    'ТЕОРЕТИЧЕСКИЕ ОСНОВЫ МИКРОСЕРВИСНОЙ АРХИТЕКТУРЫ',
    'ИСПОЛЬЗУЕМЫЕ ТЕХНОЛОГИИ И ИНСТРУМЕНТЫ',
    'ПРОЕКТИРОВАНИЕ И РЕАЛИЗАЦИЯ СИСТЕМЫ',
]

# Section titles (Heading 2) — 1.1, 2.1, 3.1 etc.
heading2_prefixes = [
    '1.1 ', '1.2 ', '1.3 ', '1.4 ', '1.5 ', '1.6 ',
    '2.1 ', '2.2 ', '2.3 ', '2.4 ', '2.5 ', '2.6 ', '2.7 ',
    '3.1 ', '3.2 ', '3.3 ', '3.4 ', '3.5 ', '3.6 ', '3.7 ',
]

# Subsection titles (Heading 3) — 1.3.1, 3.3.1 etc.
heading3_prefixes = [
    '1.3.1 ', '1.3.2 ',
    '3.3.1 ', '3.3.2 ', '3.3.3 ', '3.3.4 ', '3.3.5 ', '3.3.6 ',
]

# Appendix titles (Heading 2)
appendix_prefixes = [
    'Приложение А',
    'Приложение Б',
    'Приложение В',
    'Приложение Г',
    'Приложение Д',
]

# Find TOC end to skip TOC paragraphs
toc_start = -1
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() in ('СОДЕРЖАНИЕ', 'Оглавление', 'ОГЛАВЛЕНИЕ'):
        toc_start = i
        break

content_start = toc_start + 35 if toc_start >= 0 else 0

applied_count = 0
for i in range(content_start, len(doc.paragraphs)):
    p = doc.paragraphs[i]
    text = p.text.strip()

    if not text:
        continue

    # Check Heading 1 (exact match)
    if text in heading1_texts:
        p.style = doc.styles['Heading 1']
        # Reapply formatting since style change may reset
        for run in p.runs:
            set_run(run, size=14, bold=True)
        applied_count += 1
        print(f'  H1: {text[:50]}')
        continue

    # Check Heading 1 (partial match for chapter titles with Roman numerals)
    matched_h1 = False
    for partial in heading1_partial:
        if partial in text:
            p.style = doc.styles['Heading 1']
            for run in p.runs:
                set_run(run, size=14, bold=True)
            applied_count += 1
            print(f'  H1: {text[:50]}')
            matched_h1 = True
            break
    if matched_h1:
        continue

    # Check Heading 3 (subsections - check before H2 since 1.3.1 starts with 1.3)
    matched_h3 = False
    for prefix in heading3_prefixes:
        if text.startswith(prefix) and len(text) < 120:
            p.style = doc.styles['Heading 3']
            for run in p.runs:
                set_run(run, size=12, bold=True, italic=True)
            applied_count += 1
            print(f'  H3: {text[:50]}')
            matched_h3 = True
            break
    if matched_h3:
        continue

    # Check Heading 2 (sections)
    matched_h2 = False
    for prefix in heading2_prefixes:
        if text.startswith(prefix) and len(text) < 100:
            p.style = doc.styles['Heading 2']
            for run in p.runs:
                set_run(run, size=12, bold=True)
            applied_count += 1
            print(f'  H2: {text[:50]}')
            matched_h2 = True
            break
    if matched_h2:
        continue

    # Check appendix titles
    for prefix in appendix_prefixes:
        if text.startswith(prefix) and len(text) < 80:
            p.style = doc.styles['Heading 2']
            for run in p.runs:
                set_run(run, size=14, bold=True)
            applied_count += 1
            print(f'  H2 (appendix): {text[:50]}')
            break

    # Check "Выводы по главе" (mini-conclusions) — also Heading 2
    if 'Выводы по главе' in text and len(text) < 30:
        p.style = doc.styles['Heading 2']
        for run in p.runs:
            set_run(run, size=12, bold=True)
        applied_count += 1
        print(f'  H2: {text[:50]}')

print(f'  Applied {applied_count} heading styles.')

# ============================================================
# STEP 3: Replace manual TOC with auto-generated TOC field
# ============================================================
print('Step 3: Replacing manual TOC with auto-generated field...')

# Find СОДЕРЖАНИЕ heading and all TOC entries after it
toc_heading_idx = -1
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if t in ('СОДЕРЖАНИЕ', 'Оглавление', 'ОГЛАВЛЕНИЕ'):
        toc_heading_idx = i
        break

if toc_heading_idx == -1:
    print('  ERROR: Could not find TOC heading')
else:
    # Remove all TOC entry paragraphs (they come after the heading until page break)
    # Find the range of TOC entries
    toc_entries_to_remove = []
    for i in range(toc_heading_idx + 1, min(toc_heading_idx + 35, len(doc.paragraphs))):
        p = doc.paragraphs[i]
        text = p.text.strip()
        # Check if this is still a TOC entry (has content and is short-ish)
        # Stop at first non-TOC content (like abbreviations heading in content)
        if not text:
            # Could be empty line in TOC or page break — check next
            # Look for page break
            pXml = p._element.xml
            if 'w:br' in pXml and 'type="page"' in pXml:
                break
            toc_entries_to_remove.append(i)
            continue
        # TOC entries are lines like "ВВЕДЕНИЕ" or "1.1 Something"
        if any(text.startswith(prefix) for prefix in ['I.', 'II.', 'III.', '1.', '2.', '3.', 'СПИСОК', 'АННОТАЦИЯ', 'ВВЕДЕНИЕ', 'ЗАКЛЮЧЕНИЕ', 'БИБЛИОГРАФИЯ', 'ПРИЛОЖЕНИЯ']):
            toc_entries_to_remove.append(i)
        else:
            break

    print(f'  Found {len(toc_entries_to_remove)} TOC entries to remove.')

    # Remove TOC entries (from last to first to preserve indices)
    for idx in reversed(toc_entries_to_remove):
        p = doc.paragraphs[idx]
        p._element.getparent().remove(p._element)

    # Rename heading to "Оглавление" (like supervisor's)
    toc_heading = doc.paragraphs[toc_heading_idx]
    # Clear existing content
    for run in toc_heading.runs:
        run._element.getparent().remove(run._element)
    # Also remove any hyperlink elements
    for child in list(toc_heading._element):
        if child.tag == qn('w:hyperlink') or child.tag == qn('w:r'):
            toc_heading._element.remove(child)

    run = toc_heading.add_run('Оглавление')
    set_run(run, size=14, bold=True)
    toc_heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    toc_heading.paragraph_format.first_line_indent = Cm(0)
    toc_heading.paragraph_format.space_after = Pt(12)

    # Insert TOC field after the heading
    # Create a new paragraph with the TOC field code
    toc_para = OxmlElement('w:p')

    # Paragraph properties
    pPr = OxmlElement('w:pPr')
    pStyle = OxmlElement('w:pStyle')
    pStyle.set(qn('w:val'), 'TOC1')  # Will fallback to Normal if TOC1 doesn't exist
    ind = OxmlElement('w:ind')
    ind.set(qn('w:firstLine'), '0')
    pPr.append(ind)
    toc_para.append(pPr)

    # TOC field: begin
    r1 = OxmlElement('w:r')
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    r1.append(fldChar1)
    toc_para.append(r1)

    # TOC field: instruction
    r2 = OxmlElement('w:r')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    # \o "1-3" = outline levels 1-3
    # \h = hyperlinks
    # \z = hide tab leader and page numbers in Web Layout
    # \u = use paragraph outline level
    instrText.text = ' TOC \\o "1-3" \\h \\z \\u '
    r2.append(instrText)
    toc_para.append(r2)

    # TOC field: separate
    r3 = OxmlElement('w:r')
    fldChar3 = OxmlElement('w:fldChar')
    fldChar3.set(qn('w:fldCharType'), 'separate')
    r3.append(fldChar3)
    toc_para.append(r3)

    # Placeholder text
    r4 = OxmlElement('w:r')
    rPr4 = OxmlElement('w:rPr')
    rFonts4 = OxmlElement('w:rFonts')
    rFonts4.set(qn('w:ascii'), 'Times New Roman')
    rFonts4.set(qn('w:hAnsi'), 'Times New Roman')
    rPr4.append(rFonts4)
    sz4 = OxmlElement('w:sz')
    sz4.set(qn('w:val'), '24')
    rPr4.append(sz4)
    r4.append(rPr4)
    t4 = OxmlElement('w:t')
    t4.text = 'Обновите это поле: нажмите на текст правой кнопкой мыши → Обновить поле → Обновить целиком'
    r4.append(t4)
    toc_para.append(r4)

    # TOC field: end
    r5 = OxmlElement('w:r')
    fldChar5 = OxmlElement('w:fldChar')
    fldChar5.set(qn('w:fldCharType'), 'end')
    r5.append(fldChar5)
    toc_para.append(r5)

    # Insert after the heading
    toc_heading._element.addnext(toc_para)

    print('  TOC field inserted.')

# ============================================================
# STEP 4: Remove old bookmarks (cleanup from previous attempt)
# ============================================================
print('Step 4: Cleaning up old bookmarks...')
body = doc.element.body
bm_starts = body.findall('.//' + qn('w:bookmarkStart'))
bm_ends = body.findall('.//' + qn('w:bookmarkEnd'))
removed = 0
for bm in bm_starts:
    name = bm.get(qn('w:name'), '')
    if name.startswith('bm_'):
        bm.getparent().remove(bm)
        removed += 1
for bm in bm_ends:
    bm_id = bm.get(qn('w:id'), '')
    # Remove all our custom bookmark ends
    parent = bm.getparent()
    if parent is not None:
        # Check if corresponding start was removed
        existing_starts = body.findall('.//' + qn('w:bookmarkStart') + f'[@{qn("w:id")}="{bm_id}"]')
        if not existing_starts:
            parent.remove(bm)
            removed += 1

print(f'  Removed {removed} old bookmark elements.')

print()
doc.save(path)
print('Done! Open diploma_thesis.docx in Word, then:')
print('  1. Right-click on "Обновите это поле..." text')
print('  2. Select "Обновить поле" (Update Field)')
print('  3. Choose "Обновить целиком" (Update entire table)')
print('  The TOC will auto-generate with dot leaders, page numbers, and clickable links.')
