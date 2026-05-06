# -*- coding: utf-8 -*-
"""
Insert generated diagrams into diploma_thesis.docx at appropriate locations.
Finds sections by text content and inserts images after the matching paragraph.
"""
from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

path = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/diploma_thesis.docx'
diagrams_dir = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/diagrams'

doc = Document(path)

def set_run(run, size=12, bold=False, italic=False, name='Times New Roman'):
    run.font.size = Pt(size)
    run.font.name = name
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), name)
    rFonts.set(qn('w:hAnsi'), name)
    rFonts.set(qn('w:cs'), name)
    rPr.insert(0, rFonts)

def find_paragraph_index(search_text):
    """Find the index of a paragraph containing the search text."""
    for i, p in enumerate(doc.paragraphs):
        if search_text in p.text:
            return i
    return -1

def insert_image_after(para_index, image_path, caption, width_cm=15):
    """Insert an image and caption after the given paragraph index."""
    # We need to work with the document body element directly
    ref_para = doc.paragraphs[para_index]
    ref_element = ref_para._element

    # Create image paragraph
    img_para = OxmlElement('w:p')
    # Center alignment
    pPr = OxmlElement('w:pPr')
    jc = OxmlElement('w:jc')
    jc.set(qn('w:val'), 'center')
    pPr.append(jc)
    # No first line indent
    ind = OxmlElement('w:ind')
    ind.set(qn('w:firstLine'), '0')
    pPr.append(ind)
    # Space before/after
    spacing = OxmlElement('w:spacing')
    spacing.set(qn('w:before'), '120')
    spacing.set(qn('w:after'), '60')
    pPr.append(spacing)
    img_para.append(pPr)

    # Insert the image paragraph after reference
    ref_element.addnext(img_para)

    # Now create caption paragraph
    cap_para = OxmlElement('w:p')
    capPr = OxmlElement('w:pPr')
    capJc = OxmlElement('w:jc')
    capJc.set(qn('w:val'), 'center')
    capPr.append(capJc)
    capInd = OxmlElement('w:ind')
    capInd.set(qn('w:firstLine'), '0')
    capPr.append(capInd)
    capSpacing = OxmlElement('w:spacing')
    capSpacing.set(qn('w:before'), '60')
    capSpacing.set(qn('w:after'), '120')
    capPr.append(capSpacing)
    cap_para.append(capPr)

    # Add caption text run
    capRun = OxmlElement('w:r')
    capRPr = OxmlElement('w:rPr')
    capSz = OxmlElement('w:sz')
    capSz.set(qn('w:val'), '20')  # 10pt
    capRPr.append(capSz)
    capSzCs = OxmlElement('w:szCs')
    capSzCs.set(qn('w:val'), '20')
    capRPr.append(capSzCs)
    capI = OxmlElement('w:i')
    capRPr.append(capI)
    capFont = OxmlElement('w:rFonts')
    capFont.set(qn('w:ascii'), 'Times New Roman')
    capFont.set(qn('w:hAnsi'), 'Times New Roman')
    capRPr.append(capFont)
    capRun.append(capRPr)
    capText = OxmlElement('w:t')
    capText.text = caption
    capRun.append(capText)
    cap_para.append(capRun)

    # Insert caption after image paragraph
    img_para.addnext(cap_para)

    # Now we need to actually add the image to img_para
    # python-docx makes this tricky with raw XML, so let's use a different approach

    return img_para, cap_para


# Instead of complex XML manipulation, let's use a simpler approach:
# Add images at the end, then we'll note positions

# Better approach: find paragraphs, add content right after using python-docx's
# paragraph manipulation

def add_figure_after_text(search_text, image_path, caption, width_cm=15):
    """
    Find paragraph with search_text, then add image + caption after it.
    Uses python-docx's built-in image insertion.
    """
    idx = find_paragraph_index(search_text)
    if idx == -1:
        print(f'  WARNING: Could not find text: "{search_text}"')
        return False

    ref_para = doc.paragraphs[idx]

    # Create a new paragraph for the image after the reference
    # We need to insert into the body at the right position
    new_p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    jc = OxmlElement('w:jc')
    jc.set(qn('w:val'), 'center')
    pPr.append(jc)
    ind = OxmlElement('w:ind')
    ind.set(qn('w:firstLine'), '0')
    pPr.append(ind)
    spacing = OxmlElement('w:spacing')
    spacing.set(qn('w:before'), '160')
    spacing.set(qn('w:after'), '80')
    pPr.append(spacing)
    new_p.append(pPr)
    ref_para._element.addnext(new_p)

    # Create a Paragraph wrapper and add the image run
    from docx.text.paragraph import Paragraph
    img_paragraph = Paragraph(new_p, doc)
    run = img_paragraph.add_run()
    run.add_picture(image_path, width=Cm(width_cm))

    # Add caption paragraph
    cap_p_elem = OxmlElement('w:p')
    capPr = OxmlElement('w:pPr')
    capJc = OxmlElement('w:jc')
    capJc.set(qn('w:val'), 'center')
    capPr.append(capJc)
    capInd = OxmlElement('w:ind')
    capInd.set(qn('w:firstLine'), '0')
    capPr.append(capInd)
    capSpacing = OxmlElement('w:spacing')
    capSpacing.set(qn('w:before'), '40')
    capSpacing.set(qn('w:after'), '160')
    capPr.append(capSpacing)
    cap_p_elem.append(capPr)
    new_p.addnext(cap_p_elem)

    cap_paragraph = Paragraph(cap_p_elem, doc)
    cap_run = cap_paragraph.add_run(caption)
    set_run(cap_run, size=10, italic=True)

    print(f'  Inserted: {caption}')
    return True


# ============================================================
# INSERT DIAGRAMS
# ============================================================

print('Inserting diagrams into diploma_thesis.docx...')
print()

# 1. Architecture diagram -> section 3.1
# Insert after the paragraph about communication methods
add_figure_after_text(
    'Асинхронная коммуникация реализована через Apache Kafka',
    f'{diagrams_dir}/architecture.png',
    'Фигура 3.1 — Архитектура системы микросервисов',
    width_cm=16
)

# 2. ER diagram -> section 3.2
# Insert after paragraph about MongoDB choice
add_figure_after_text(
    'что эффективно реализуется с помощью индекса на chatRoomId',
    f'{diagrams_dir}/er_diagram.png',
    'Фигура 3.2 — Схема базы данных системы',
    width_cm=16
)

# 3. Sequence diagram -> section 3.4
# Insert after the last step description
add_figure_after_text(
    'масштабировать хранение и уведомления независимо от канала реального времени',
    f'{diagrams_dir}/sequence.png',
    'Фигура 3.3 — Диаграмма последовательности отправки сообщения',
    width_cm=16
)

# 4. Use Case diagram -> section 3.6
# Insert after use case description
add_figure_after_text(
    'просмотр истории и поиск сообщений',
    f'{diagrams_dir}/use_case.png',
    'Фигура 3.4 — Диаграмма прецедентов использования',
    width_cm=14
)

print()
doc.save(path)
print('All diagrams inserted successfully!')
