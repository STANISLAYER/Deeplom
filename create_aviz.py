"""
Generate Aviz.docx — supervisor's review of Stanislav Maximenco's diploma thesis.
Russian language, structure mirrors example by V. Ungureanu.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r"C:\Users\samma\OneDrive\Рабочий стол\Deeplom\Aviz.docx"

doc = Document()

# Page setup A4, normal margins
for s in doc.sections:
    s.page_width = Cm(21.0)
    s.page_height = Cm(29.7)
    s.top_margin = Cm(2.0)
    s.bottom_margin = Cm(2.0)
    s.left_margin = Cm(2.5)
    s.right_margin = Cm(1.5)

# Default style
normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(12)
rPr = normal.element.get_or_add_rPr()
rFonts = rPr.find(qn("w:rFonts"))
if rFonts is None:
    rFonts = OxmlElement("w:rFonts")
    rPr.insert(0, rFonts)
rFonts.set(qn("w:ascii"), "Times New Roman")
rFonts.set(qn("w:hAnsi"), "Times New Roman")
rFonts.set(qn("w:eastAsia"), "Times New Roman")
rFonts.set(qn("w:cs"), "Times New Roman")

def add_para(text, *, align=WD_PARAGRAPH_ALIGNMENT.JUSTIFY, bold=False, size=12, first_line=Cm(1.0), space_after=Pt(6), line_spacing=1.5):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.first_line_indent = first_line
    pf.space_after = space_after
    pf.line_spacing = line_spacing
    r = p.add_run(text)
    r.bold = bold
    r.font.name = "Times New Roman"
    r.font.size = Pt(size)
    rPr = r._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    rFonts.set(qn("w:eastAsia"), "Times New Roman")
    return p

# Title
add_para("ОТЗЫВ", align=WD_PARAGRAPH_ALIGNMENT.CENTER, bold=True, size=14, first_line=Cm(0), space_after=Pt(6))

# Subtitle (3 lines, centered, no indent)
add_para(
    "на дипломную работу «Система микросервисов с синхронной и асинхронной "
    "коммуникацией на Spring для обработки онлайн-чата»,",
    align=WD_PARAGRAPH_ALIGNMENT.CENTER, first_line=Cm(0), space_after=Pt(0)
)
add_para(
    "выполненную Максименко Станиславом,",
    align=WD_PARAGRAPH_ALIGNMENT.CENTER, first_line=Cm(0), space_after=Pt(0)
)
add_para(
    "студентом Факультета математики и информатики",
    align=WD_PARAGRAPH_ALIGNMENT.CENTER, first_line=Cm(0), space_after=Pt(12)
)

# Body paragraphs
body = [
    "Дипломная работа Максименко Станислава посвящена актуальной теме, представляющей "
    "интерес как для специалистов в области информационных технологий, так и для широкой "
    "аудитории разработчиков современных распределённых систем. Тема работы, связанная с "
    "построением микросервисной архитектуры с синхронной и асинхронной коммуникацией на "
    "платформе Spring для обработки онлайн-чата, отражает растущую потребность в "
    "масштабируемых и отказоустойчивых решениях для систем обмена сообщениями в реальном времени.",

    "В работе рассматриваются фундаментальные концепции современной разработки "
    "распределённых систем: микросервисная архитектура, синхронное взаимодействие через "
    "REST API, асинхронная коммуникация на основе Apache Kafka и WebSocket/STOMP, а также "
    "вопросы безопасности с применением JWT. Эти темы детально проанализированы и "
    "формируют прочную теоретическую базу для понимания того, как современные технологии "
    "могут быть эффективно применены при построении чат-систем реального времени.",

    "Центральным элементом работы является разработка полнофункциональной системы, "
    "объединяющей несколько микросервисов на базе Spring Boot, взаимодействующих как "
    "синхронно, так и асинхронно. Подобный модульный подход обеспечивает гибкость, "
    "масштабируемость и отказоустойчивость, упрощая дальнейшую адаптацию приложения к "
    "меняющимся требованиям.",

    "Основным результатом работы является создание действующей системы онлайн-чата, "
    "способной обрабатывать сообщения пользователей в реальном времени с применением как "
    "синхронных, так и асинхронных механизмов передачи данных.",

    "Работа хорошо структурирована: содержит чёткое введение, три главы, охватывающие "
    "теоретические, методологические и практические аспекты, а также заключение, "
    "обобщающее полученные результаты. Текст написан в доступном стиле, способствующем "
    "восприятию основных идей. В целом работа логична и легко читается, демонстрируя "
    "последовательную организацию материала.",

    "Дипломант тщательно изучил материал, необходимый для реализации идеи работы, "
    "превратив абстрактную концепцию в функциональное приложение и конкретный программный "
    "продукт. Максименко Станислав обладает отличными навыками в области информатики, "
    "проделанная работа заслуживает высокой оценки и присуждения автору наивысшего балла "
    "за защиту дипломной работы.",
]

for t in body:
    add_para(t)

# Spacer
add_para("", first_line=Cm(0), space_after=Pt(12))

# Signature block
add_para("Научный руководитель,", align=WD_PARAGRAPH_ALIGNMENT.LEFT, first_line=Cm(0), space_after=Pt(0))

# Position + name with tab separator
p = doc.add_paragraph()
p.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
pf = p.paragraph_format
pf.first_line_indent = Cm(0)
pf.space_after = Pt(0)
pf.line_spacing = 1.5
r = p.add_run("lector universitar")
r.font.name = "Times New Roman"
r.font.size = Pt(12)
r2 = p.add_run("\t\t\t\t\t\tC. Ulmanu")
r2.font.name = "Times New Roman"
r2.font.size = Pt(12)

doc.save(OUT)
print(f"Saved: {OUT}")

# Word count of body
wc = sum(len(t.split()) for t in body)
print(f"Body word count: {wc}")
