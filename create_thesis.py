# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# === Page setup (section 1 — title pages, no page numbers) ===
section = doc.sections[0]
section.top_margin = Cm(2.0)
section.bottom_margin = Cm(2.0)
section.left_margin = Cm(2.5)
section.right_margin = Cm(1.5)
section.different_first_page_header_footer = False

# Hide page numbers on title pages section
footer = section.footer
footer.is_linked_to_previous = False
for p in footer.paragraphs:
    p.text = ''

style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.first_line_indent = Cm(1.25)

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

def add_para(text, align=WD_ALIGN_PARAGRAPH.CENTER, size=12, bold=False, italic=False, space_before=0, space_after=0, indent=None):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if indent is not None:
        p.paragraph_format.first_line_indent = Cm(indent)
    else:
        p.paragraph_format.first_line_indent = Cm(0)
    run = p.add_run(text)
    set_run(run, size=size, bold=bold, italic=italic)
    return p

def add_empty_lines(count, space=12):
    for _ in range(count):
        add_para('', space_after=space)

# ============================
# TITLE PAGE 1 (simple/presentation style)
# ============================
add_empty_lines(3, space=6)
add_para('Молдавский государственный университет', size=16, bold=True, space_after=6)

add_empty_lines(3, space=14)

add_para('Система микросервисов с синхронной и асинхронной', size=22, bold=True, space_after=0)
add_para('коммуникацией на Spring для обработки онлайн-чата', size=22, bold=True, space_after=12)

add_empty_lines(2, space=14)

# Student and supervisor in two-column style
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.left_indent = Cm(5)
p.paragraph_format.space_after = Pt(4)
run = p.add_run('Студент:')
set_run(run, size=16, bold=True)
run2 = p.add_run('\tMaximenco Stanislav')
set_run(run2, size=16, bold=True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.left_indent = Cm(5)
p.paragraph_format.space_after = Pt(24)
# Add tab with proper position
run = p.add_run('\t\t\tI-2101')
set_run(run, size=16, bold=True)

add_empty_lines(1, space=14)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.left_indent = Cm(5)
p.paragraph_format.space_after = Pt(4)
run = p.add_run('Руководитель:')
set_run(run, size=16, bold=True)
run2 = p.add_run('\tUlmanu Cristian')
set_run(run2, size=16, bold=True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.left_indent = Cm(5)
p.paragraph_format.space_after = Pt(6)
run = p.add_run('\t\t\tDr. conf. univ')
set_run(run, size=16, bold=True)

add_empty_lines(3, space=14)

add_para('Chișinău, 2025', size=16, bold=True)

doc.add_page_break()

# ============================
# TITLE PAGE 2 (official/formal)
# ============================
add_para('МОЛДАВСКИЙ ГОСУДАРСТВЕННЫЙ УНИВЕРСИТЕТ', size=16, bold=True, space_after=4)
add_para('ФАКУЛЬТЕТ МАТЕМАТИКИ И ИНФОРМАТИКИ', size=16, bold=True, space_after=4)
add_para('ДЕПАРТАМЕНТ ИНФОРМАТИКИ', size=16, bold=True, space_after=24)

add_empty_lines(1, space=6)

add_para('Maximenco Stanislav', size=16, bold=True, space_after=24)

add_para('Система микросервисов с синхронной и асинхронной коммуникацией', size=16, bold=True, space_after=0)
add_para('на Spring для обработки онлайн-чата', size=16, bold=True, space_after=18)

add_para('I-2101 Прикладная информатика', size=16, bold=True, space_after=12)

add_para('Дипломная работа', size=16, bold=True, space_after=36)

# Director
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.space_after = Pt(2)
run = p.add_run('Директор департамента: _______________ Titu Capcelea, doctor,')
set_run(run, size=16, bold=True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.left_indent = Cm(5.5)
p.paragraph_format.space_after = Pt(24)
run = p.add_run('conferențiar universitar')
set_run(run, size=16, bold=True)

# Supervisor
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.space_after = Pt(2)
run = p.add_run('Научный руководитель: _______________ Cristian Ulmanu,')
set_run(run, size=16, bold=True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.left_indent = Cm(5.5)
p.paragraph_format.space_after = Pt(24)
run = p.add_run('doctor, conferențiar universitar')
set_run(run, size=16, bold=True)

# Author
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.LEFT
p.paragraph_format.first_line_indent = Cm(0)
p.paragraph_format.space_after = Pt(6)
run = p.add_run('Автор: ___________________')
set_run(run, size=16, bold=True)

add_empty_lines(3, space=14)

add_para('КИШИНЕВ – 2025 Г.', size=16, bold=True)

# ============================
# NEW SECTION — content pages with page numbering
# ============================
# Add a section break (new page) to start numbering from here
new_section = doc.add_section()
new_section.top_margin = Cm(2.0)
new_section.bottom_margin = Cm(2.0)
new_section.left_margin = Cm(2.5)
new_section.right_margin = Cm(1.5)
new_section.start_type = 2  # New page

# Add page number to footer of new section (centered, TNR 12)
footer2 = new_section.footer
footer2.is_linked_to_previous = False

fp = footer2.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fp.paragraph_format.first_line_indent = Cm(0)

# PAGE field
run_footer = fp.add_run()
set_run(run_footer, size=12)
fldChar1 = OxmlElement('w:fldChar')
fldChar1.set(qn('w:fldCharType'), 'begin')
run_footer._element.append(fldChar1)

run_footer2 = fp.add_run()
set_run(run_footer2, size=12)
instrText = OxmlElement('w:instrText')
instrText.set(qn('xml:space'), 'preserve')
instrText.text = ' PAGE '
run_footer2._element.append(instrText)

run_footer3 = fp.add_run()
set_run(run_footer3, size=12)
fldChar2 = OxmlElement('w:fldChar')
fldChar2.set(qn('w:fldCharType'), 'end')
run_footer3._element.append(fldChar2)

# Set page numbering to start from 1 in this section
# (title pages don't count)
pgNumType = OxmlElement('w:pgNumType')
pgNumType.set(qn('w:start'), '1')
new_section._sectPr.append(pgNumType)

# ============================
# TABLE OF CONTENTS
# ============================
add_para('СОДЕРЖАНИЕ', size=14, bold=True, space_after=12)

toc_items = [
    ('СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ', True),
    ('АННОТАЦИЯ', True),
    ('ВВЕДЕНИЕ', True),
    ('I. ТЕОРЕТИЧЕСКИЕ ОСНОВЫ МИКРОСЕРВИСНОЙ АРХИТЕКТУРЫ', True),
    ('1.1 Эволюция архитектурных подходов: от монолита к микросервисам', False),
    ('1.2 Принципы микросервисной архитектуры', False),
    ('1.3 Паттерны межсервисной коммуникации', False),
    ('1.4 Service Discovery и API Gateway', False),
    ('1.5 Протокол WebSocket и STOMP для real-time коммуникации', False),
    ('1.6 Apache Kafka как платформа потоковой обработки событий', False),
    ('II. ИСПОЛЬЗУЕМЫЕ ТЕХНОЛОГИИ И ИНСТРУМЕНТЫ', True),
    ('2.1 Платформа Java и фреймворк Spring Boot', False),
    ('2.2 Spring Cloud (Eureka, Gateway)', False),
    ('2.3 Apache Kafka', False),
    ('2.4 Базы данных: PostgreSQL и MongoDB', False),
    ('2.5 Библиотека React и экосистема фронтенда', False),
    ('2.6 Docker и контейнеризация сервисов', False),
    ('2.7 Среда разработки и вспомогательные инструменты', False),
    ('III. ПРОЕКТИРОВАНИЕ И РЕАЛИЗАЦИЯ СИСТЕМЫ', True),
    ('3.1 Общая архитектура системы', False),
    ('3.2 Проектирование базы данных', False),
    ('3.3 Реализация сервисов', False),
    ('3.4 Поток сообщений: синхронный и асинхронный', False),
    ('3.5 Реализация клиентского приложения на React', False),
    ('3.6 Диаграммы', False),
    ('3.7 Тестирование системы и результаты', False),
    ('ЗАКЛЮЧЕНИЕ', True),
    ('БИБЛИОГРАФИЯ', True),
    ('ПРИЛОЖЕНИЯ', True),
]

for item, is_bold in toc_items:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_after = Pt(2)
    if not is_bold:
        p.paragraph_format.left_indent = Cm(1)
    run = p.add_run(item)
    set_run(run, size=12, bold=is_bold)

doc.add_page_break()

# ============================
# ABBREVIATIONS
# ============================
add_para('СПИСОК ПРИНЯТЫХ СОКРАЩЕНИЙ', size=14, bold=True, space_after=18)

abbreviations = [
    ('API', 'Application Programming Interface', 'программный интерфейс приложения, набор определений и протоколов для интеграции программного обеспечения.'),
    ('CSS', 'Cascading Style Sheets', 'каскадные таблицы стилей, язык описания внешнего вида веб-страниц.'),
    ('DTO', 'Data Transfer Object', 'объект передачи данных между слоями приложения.'),
    ('ER', 'Entity-Relationship', 'модель сущность-связь для описания концептуальной схемы базы данных.'),
    ('HTTP', 'HyperText Transfer Protocol', 'протокол передачи гипертекста, основа коммуникации в сети Интернет.'),
    ('IDE', 'Integrated Development Environment', 'интегрированная среда разработки.'),
    ('JPA', 'Java Persistence API', 'спецификация Java для управления реляционными данными.'),
    ('JSON', 'JavaScript Object Notation', 'текстовый формат обмена данными.'),
    ('JWT', 'JSON Web Token', 'стандарт создания токенов доступа для аутентификации.'),
    ('MVC', 'Model-View-Controller', 'архитектурный паттерн разделения приложения на три компонента.'),
    ('ORM', 'Object-Relational Mapping', 'технология объектно-реляционного отображения данных.'),
    ('REST', 'Representational State Transfer', 'архитектурный стиль взаимодействия компонентов распределённого приложения.'),
    ('SPA', 'Single Page Application', 'одностраничное приложение, загружающееся один раз.'),
    ('SQL', 'Structured Query Language', 'язык структурированных запросов для управления базами данных.'),
    ('STOMP', 'Simple Text Oriented Messaging Protocol', 'текстовый протокол обмена сообщениями поверх WebSocket.'),
]

table = doc.add_table(rows=1, cols=3)
table.style = 'Table Grid'

for i, header in enumerate(['Аббревиатура', 'Расшифровка', 'Описание']):
    cell = table.rows[0].cells[i]
    cell.text = ''
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    run = p.add_run(header)
    set_run(run, size=12, bold=True)

for abbr, full, desc in abbreviations:
    row = table.add_row()

    cell0 = row.cells[0]
    cell0.text = ''
    p = cell0.paragraphs[0]
    p.paragraph_format.first_line_indent = Cm(0)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(abbr)
    set_run(run, size=12, bold=True)

    cell1 = row.cells[1]
    cell1.text = ''
    p = cell1.paragraphs[0]
    p.paragraph_format.first_line_indent = Cm(0)
    run = p.add_run(full)
    set_run(run, size=12)

    cell2 = row.cells[2]
    cell2.text = ''
    p = cell2.paragraphs[0]
    p.paragraph_format.first_line_indent = Cm(0)
    run = p.add_run(desc)
    set_run(run, size=12)

for row in table.rows:
    row.cells[0].width = Cm(3.0)
    row.cells[1].width = Cm(5.0)
    row.cells[2].width = Cm(9.0)
    for cell in row.cells:
        for paragraph in cell.paragraphs:
            paragraph.paragraph_format.line_spacing = 1.0

doc.add_page_break()

# ============================
# ANNOTATION (3 languages)
# ============================
add_para('АННОТАЦИЯ', size=14, bold=True, space_after=12)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(6)
run = p.add_run('Тема работы: ')
set_run(run, bold=True)
run2 = p.add_run('Система микросервисов с синхронной и асинхронной коммуникацией на Spring для обработки онлайн-чата.')
set_run(run2)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(6)
run = p.add_run('Автор работы: ')
set_run(run, bold=True)
run2 = p.add_run('Максименко Станислав, факультет Математики и Информатики, Департамент Информатики, специальность Прикладная Информатика.')
set_run(run2)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(12)
run = p.add_run('Целью работы является проектирование и реализация системы микросервисов с использованием синхронной (REST API, WebSocket) и асинхронной (Apache Kafka) коммуникации для обработки онлайн-чата. В работе реализовано 6 микросервисов на основе Spring Boot и Spring Cloud, клиентское приложение на React, а также продемонстрирован полный цикл обработки сообщений в реальном времени.')
set_run(run)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(18)
run = p.add_run('Дипломная работа состоит из введения, 3 глав и заключения. В первой главе описаны теоретические основы микросервисной архитектуры и паттерны коммуникации. Во второй главе рассмотрены используемые технологии и инструменты. Третья глава посвящена проектированию и реализации системы.')
set_run(run)

# Romanian
add_para('ADNOTARE', size=14, bold=True, space_after=12)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(6)
run = p.add_run('Tema lucrării: ')
set_run(run, bold=True)
run2 = p.add_run('Sistemul de microservicii cu comunicare sincronă și asincronă pe Spring pentru procesarea chatului online.')
set_run(run2)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(6)
run = p.add_run('Autorul lucrării: ')
set_run(run, bold=True)
run2 = p.add_run('Maximenco Stanislav, Facultatea de Matematică și Informatică, Departamentul de Informatică, specialitatea Informatică Aplicată.')
set_run(run2)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(12)
run = p.add_run('Scopul lucrării este proiectarea și implementarea unui sistem de microservicii utilizând comunicarea sincronă (REST API, WebSocket) și asincronă (Apache Kafka) pentru procesarea chatului online. În lucrare au fost implementate 6 microservicii bazate pe Spring Boot și Spring Cloud, o aplicație client în React, precum și demonstrarea ciclului complet de procesare a mesajelor în timp real.')
set_run(run)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(18)
run = p.add_run('Teza constă din introducere, 3 capitole și concluzii. Primul capitol descrie fundamentele teoretice ale arhitecturii microserviciilor și modelele de comunicare. Al doilea capitol examinează tehnologiile și instrumentele utilizate. Al treilea capitol este dedicat proiectării și implementării sistemului.')
set_run(run)

# English
add_para('ANNOTATION', size=14, bold=True, space_after=12)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(6)
run = p.add_run('Topic: ')
set_run(run, bold=True)
run2 = p.add_run('Microservices System with Synchronous and Asynchronous Communication on Spring for Online Chat Processing.')
set_run(run2)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(6)
run = p.add_run('Author: ')
set_run(run, bold=True)
run2 = p.add_run('Maximenco Stanislav, Faculty of Mathematics and Informatics, Department of Informatics, specialty Applied Informatics.')
set_run(run2)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(12)
run = p.add_run('The purpose of this work is to design and implement a microservices system using synchronous (REST API, WebSocket) and asynchronous (Apache Kafka) communication for online chat processing. The work implements 6 microservices based on Spring Boot and Spring Cloud, a client application in React, and demonstrates the complete real-time message processing cycle.')
set_run(run)

p = doc.add_paragraph()
p.paragraph_format.first_line_indent = Cm(1.25)
p.paragraph_format.space_after = Pt(6)
run = p.add_run('The thesis consists of an introduction, 3 chapters and a conclusion. The first chapter describes the theoretical foundations of microservices architecture and communication patterns. The second chapter examines the technologies and tools used. The third chapter is dedicated to the design and implementation of the system.')
set_run(run)

# Save
output_path = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/diploma_thesis.docx'
doc.save(output_path)
print('Saved successfully!')
