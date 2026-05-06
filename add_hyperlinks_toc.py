# -*- coding: utf-8 -*-
"""
Add clickable hyperlinks in the Table of Contents (СОДЕРЖАНИЕ) section.
Each TOC item becomes a link that jumps to the corresponding heading in the document.
"""
from docx import Document
from docx.shared import Pt, Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

path = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/diploma_thesis.docx'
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

# TOC items and their bookmark names
toc_entries = [
    ('СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ', 'bm_abbreviations', True),
    ('АННОТАЦИЯ', 'bm_annotation', True),
    ('ВВЕДЕНИЕ', 'bm_introduction', True),
    ('I. ТЕОРЕТИЧЕСКИЕ ОСНОВЫ МИКРОСЕРВИСНОЙ АРХИТЕКТУРЫ', 'bm_chapter1', True),
    ('1.1 Эволюция архитектурных подходов: от монолита к микросервисам', 'bm_s1_1', False),
    ('1.2 Принципы микросервисной архитектуры', 'bm_s1_2', False),
    ('1.3 Паттерны межсервисной коммуникации', 'bm_s1_3', False),
    ('1.4 Service Discovery и API Gateway', 'bm_s1_4', False),
    ('1.5 Протокол WebSocket и STOMP для real-time коммуникации', 'bm_s1_5', False),
    ('1.6 Apache Kafka как платформа потоковой обработки событий', 'bm_s1_6', False),
    ('II. ИСПОЛЬЗУЕМЫЕ ТЕХНОЛОГИИ И ИНСТРУМЕНТЫ', 'bm_chapter2', True),
    ('2.1 Платформа Java и фреймворк Spring Boot', 'bm_s2_1', False),
    ('2.2 Spring Cloud (Eureka, Gateway)', 'bm_s2_2', False),
    ('2.3 Apache Kafka', 'bm_s2_3', False),
    ('2.4 Базы данных: PostgreSQL и MongoDB', 'bm_s2_4', False),
    ('2.5 Библиотека React и экосистема фронтенда', 'bm_s2_5', False),
    ('2.6 Docker и контейнеризация сервисов', 'bm_s2_6', False),
    ('2.7 Среда разработки и вспомогательные инструменты', 'bm_s2_7', False),
    ('III. ПРОЕКТИРОВАНИЕ И РЕАЛИЗАЦИЯ СИСТЕМЫ', 'bm_chapter3', True),
    ('3.1 Общая архитектура системы', 'bm_s3_1', False),
    ('3.2 Проектирование базы данных', 'bm_s3_2', False),
    ('3.3 Реализация сервисов', 'bm_s3_3', False),
    ('3.4 Поток сообщений: синхронный и асинхронный', 'bm_s3_4', False),
    ('3.5 Реализация клиентского приложения на React', 'bm_s3_5', False),
    ('3.6 Диаграммы', 'bm_s3_6', False),
    ('3.7 Тестирование системы и результаты', 'bm_s3_7', False),
    ('ЗАКЛЮЧЕНИЕ', 'bm_conclusion', True),
    ('БИБЛИОГРАФИЯ', 'bm_bibliography', True),
    ('ПРИЛОЖЕНИЯ', 'bm_appendices', True),
]

def add_bookmark_to_paragraph(paragraph, bookmark_name):
    """Add a bookmark at the start of a paragraph (the target to jump to)."""
    # Create bookmark start
    bm_start = OxmlElement('w:bookmarkStart')
    bm_start.set(qn('w:id'), str(hash(bookmark_name) % 100000))
    bm_start.set(qn('w:name'), bookmark_name)

    # Create bookmark end
    bm_end = OxmlElement('w:bookmarkEnd')
    bm_end.set(qn('w:id'), str(hash(bookmark_name) % 100000))

    # Insert at beginning of paragraph
    paragraph._element.insert(0, bm_start)
    paragraph._element.append(bm_end)


def make_hyperlink_paragraph(paragraph, bookmark_name, text, is_bold):
    """Replace paragraph content with a hyperlink to a bookmark."""
    # Clear existing runs
    for run in paragraph.runs:
        run._element.getparent().remove(run._element)

    # Also remove any direct text nodes
    for child in list(paragraph._element):
        if child.tag == qn('w:r'):
            paragraph._element.remove(child)

    # Create hyperlink element
    hyperlink = OxmlElement('w:hyperlink')
    hyperlink.set(qn('w:anchor'), bookmark_name)
    hyperlink.set(qn('w:history'), '1')

    # Create run inside hyperlink
    run_elem = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')

    # Font
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), 'Times New Roman')
    rFonts.set(qn('w:hAnsi'), 'Times New Roman')
    rFonts.set(qn('w:cs'), 'Times New Roman')
    rPr.append(rFonts)

    # Size 12pt = 24 half-points
    sz = OxmlElement('w:sz')
    sz.set(qn('w:val'), '24')
    rPr.append(sz)
    szCs = OxmlElement('w:szCs')
    szCs.set(qn('w:val'), '24')
    rPr.append(szCs)

    # Bold
    if is_bold:
        b = OxmlElement('w:b')
        rPr.append(b)

    # Blue color for links
    color = OxmlElement('w:color')
    color.set(qn('w:val'), '2E74B5')
    rPr.append(color)

    # Underline
    u = OxmlElement('w:u')
    u.set(qn('w:val'), 'single')
    rPr.append(u)

    run_elem.append(rPr)

    # Text
    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = text
    run_elem.append(t)

    hyperlink.append(run_elem)
    paragraph._element.append(hyperlink)


def find_paragraph_by_text(text, start_from=0):
    """Find paragraph index containing the exact text."""
    for i in range(start_from, len(doc.paragraphs)):
        p_text = doc.paragraphs[i].text.strip()
        if p_text == text or text in p_text:
            return i
    return -1


# ============================================================
# STEP 1: Find TOC section and add hyperlinks
# ============================================================
print('Step 1: Adding hyperlinks to TOC entries...')

# Find the СОДЕРЖАНИЕ heading
toc_start = find_paragraph_by_text('СОДЕРЖАНИЕ')
if toc_start == -1:
    print('ERROR: Could not find СОДЕРЖАНИЕ')
    exit(1)

print(f'  Found СОДЕРЖАНИЕ at paragraph {toc_start}')

# For each TOC entry, find its paragraph in the TOC area and make it a hyperlink
toc_search_start = toc_start + 1
for toc_text, bookmark_name, is_bold in toc_entries:
    # Find this entry in TOC (should be near the start)
    idx = find_paragraph_by_text(toc_text, toc_search_start)
    if idx != -1 and idx < toc_start + 35:  # Stay within TOC area
        make_hyperlink_paragraph(doc.paragraphs[idx], bookmark_name, toc_text, is_bold)
        print(f'  TOC link: {toc_text[:50]}...')
    else:
        print(f'  WARNING: TOC entry not found: {toc_text[:50]}...')


# ============================================================
# STEP 2: Add bookmarks to target headings in the document
# ============================================================
print()
print('Step 2: Adding bookmarks to section headings...')

# Map of heading texts to search for -> bookmark names
# We search for the heading text in the actual content (after TOC)
heading_targets = {
    'СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ': 'bm_abbreviations',
    'АННОТАЦИЯ': 'bm_annotation',
    'ВВЕДЕНИЕ': 'bm_introduction',
    'ТЕОРЕТИЧЕСКИЕ ОСНОВЫ МИКРОСЕРВИСНОЙ АРХИТЕКТУРЫ': 'bm_chapter1',
    'ИСПОЛЬЗУЕМЫЕ ТЕХНОЛОГИИ И ИНСТРУМЕНТЫ': 'bm_chapter2',
    'ПРОЕКТИРОВАНИЕ И РЕАЛИЗАЦИЯ СИСТЕМЫ': 'bm_chapter3',
    'ЗАКЛЮЧЕНИЕ': 'bm_conclusion',
    'БИБЛИОГРАФИЯ': 'bm_bibliography',
    'ПРИЛОЖЕНИЯ': 'bm_appendices',
}

# Section titles (1.1, 2.1, etc.)
section_targets = {
    '1.1 Эволюция архитектурных подходов': 'bm_s1_1',
    '1.2 Принципы микросервисной архитектуры': 'bm_s1_2',
    '1.3 Паттерны межсервисной коммуникации': 'bm_s1_3',
    '1.4 Service Discovery и API Gateway': 'bm_s1_4',
    '1.5 Протокол WebSocket и STOMP': 'bm_s1_5',
    '1.6 Apache Kafka как платформа': 'bm_s1_6',
    '2.1 Платформа Java и фреймворк Spring Boot': 'bm_s2_1',
    '2.2 Spring Cloud': 'bm_s2_2',
    '2.3 Apache Kafka': 'bm_s2_3',
    '2.4 Базы данных: PostgreSQL и MongoDB': 'bm_s2_4',
    '2.5 Библиотека React': 'bm_s2_5',
    '2.6 Docker и контейнеризация': 'bm_s2_6',
    '2.7 Среда разработки': 'bm_s2_7',
    '3.1 Общая архитектура системы': 'bm_s3_1',
    '3.2 Проектирование базы данных': 'bm_s3_2',
    '3.3 Реализация сервисов': 'bm_s3_3',
    '3.4 Поток сообщений': 'bm_s3_4',
    '3.5 Реализация клиентского приложения': 'bm_s3_5',
    '3.6 Диаграммы': 'bm_s3_6',
    '3.7 Тестирование системы': 'bm_s3_7',
}

# Search for headings after the TOC (skip first ~35 paragraphs which are TOC)
content_start = toc_start + 35

# Add bookmarks to chapter headings
for search_text, bm_name in heading_targets.items():
    # Search in content area (not TOC)
    for i in range(content_start, len(doc.paragraphs)):
        p_text = doc.paragraphs[i].text.strip()
        if search_text in p_text:
            add_bookmark_to_paragraph(doc.paragraphs[i], bm_name)
            print(f'  Bookmark: {bm_name} -> "{p_text[:50]}..."')
            break
    else:
        print(f'  WARNING: Heading not found: {search_text}')

# Add bookmarks to section titles
for search_text, bm_name in section_targets.items():
    for i in range(content_start, len(doc.paragraphs)):
        p_text = doc.paragraphs[i].text.strip()
        if search_text in p_text and len(p_text) < 100:
            add_bookmark_to_paragraph(doc.paragraphs[i], bm_name)
            print(f'  Bookmark: {bm_name} -> "{p_text[:50]}..."')
            break
    else:
        print(f'  WARNING: Section not found: {search_text}')

print()
doc.save(path)
print('Done! Table of Contents now has clickable links.')
