# -*- coding: utf-8 -*-
"""
Create a diploma thesis presentation (14-15 slides)
"""
import os
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from pptx import Presentation
from pptx.util import Inches, Pt, Emu, Cm
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
from PIL import Image, ImageDraw, ImageFont
import numpy as np

OUT_DIR = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/ppt_images'
os.makedirs(OUT_DIR, exist_ok=True)

# ============================================================
# COLOR SCHEME
# ============================================================
BG_DARK = RGBColor(0x1B, 0x1B, 0x2F)       # Dark navy background
BG_CARD = RGBColor(0x16, 0x21, 0x3E)       # Card background
ACCENT_BLUE = RGBColor(0x00, 0xD2, 0xFF)   # Cyan accent
ACCENT_PURPLE = RGBColor(0x7B, 0x2F, 0xFF) # Purple accent
ACCENT_GREEN = RGBColor(0x00, 0xE6, 0x76)  # Green accent
ACCENT_ORANGE = RGBColor(0xFF, 0x6B, 0x35) # Orange accent
ACCENT_RED = RGBColor(0xFF, 0x41, 0x57)    # Red accent
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GRAY = RGBColor(0xA0, 0xA0, 0xB0)
LIGHT_GRAY = RGBColor(0xD0, 0xD0, 0xDE)

# ============================================================
# PRESENTATION SETUP
# ============================================================
prs = Presentation()
prs.slide_width = Emu(12192000)   # 13.33 inches (widescreen 16:9)
prs.slide_height = Emu(6858000)   # 7.5 inches

def add_bg(slide, color=BG_DARK):
    """Set slide background color."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_shape(slide, left, top, width, height, color, alpha=None):
    """Add a colored rectangle."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

def add_text_box(slide, left, top, width, height, text, font_size=18,
                 color=WHITE, bold=False, align=PP_ALIGN.LEFT, font_name='Calibri'):
    """Add a text box."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = align
    return txBox

def add_multiline_box(slide, left, top, width, height, lines, default_size=16,
                      default_color=LIGHT_GRAY, font_name='Calibri'):
    """Add a text box with multiple formatted paragraphs.
    lines = [(text, size, color, bold, align), ...]
    """
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, line_data in enumerate(lines):
        text, size, color, bold, align = line_data
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = text
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.font.bold = bold
        p.font.name = font_name
        p.alignment = align
        p.space_after = Pt(4)

    return txBox

def add_bullet_box(slide, left, top, width, height, title, bullets,
                   title_size=22, bullet_size=14, title_color=WHITE,
                   bullet_color=LIGHT_GRAY):
    """Add a text box with title and bullet points."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    # Title
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(title_size)
    p.font.color.rgb = title_color
    p.font.bold = True
    p.font.name = 'Calibri'
    p.space_after = Pt(12)

    # Bullets
    for bullet in bullets:
        p = tf.add_paragraph()
        p.text = f'• {bullet}'
        p.font.size = Pt(bullet_size)
        p.font.color.rgb = bullet_color
        p.font.name = 'Calibri'
        p.space_after = Pt(6)
        p.level = 0

    return txBox

def add_accent_line(slide, left, top, width, color=ACCENT_BLUE):
    """Add a thin accent line."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, Pt(3))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

def add_image_safe(slide, img_path, left, top, width=None, height=None):
    """Add image to slide."""
    if width and height:
        slide.shapes.add_picture(img_path, left, top, width, height)
    elif width:
        slide.shapes.add_picture(img_path, left, top, width=width)
    elif height:
        slide.shapes.add_picture(img_path, left, top, height=height)


# ============================================================
# GENERATE PRESENTATION IMAGES
# ============================================================
print('Generating images for presentation...')

# --- Stats infographic ---
def create_stats_image():
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')
    fig.patch.set_facecolor('#1B1B2F')

    stats = [
        ('3.5 млрд+', 'пользователей\nмессенджеров\nв мире', '#00D2FF'),
        ('78%', 'компаний\nиспользуют\nмикросервисы', '#7B2FFF'),
        ('60%', 'бизнес-коммуникаций\nчерез мессенджеры', '#00E676'),
    ]

    for i, (num, label, color) in enumerate(stats):
        x = 1.5 + i * 3
        box = FancyBboxPatch((x-1, 0.5), 2.4, 3.8, boxstyle="round,pad=0.15",
                             facecolor='#16213E', edgecolor=color, linewidth=2)
        ax.add_patch(box)
        ax.text(x+0.2, 3.2, num, ha='center', va='center', fontsize=28,
                fontweight='bold', color=color)
        ax.text(x+0.2, 1.7, label, ha='center', va='center', fontsize=11,
                color='#D0D0DE', linespacing=1.4)

    plt.savefig(f'{OUT_DIR}/stats.png', dpi=150, bbox_inches='tight',
                facecolor='#1B1B2F', edgecolor='none')
    plt.close()

create_stats_image()
print('  stats.png')

# --- Tech stack image ---
def create_tech_stack():
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5)
    ax.axis('off')
    fig.patch.set_facecolor('#1B1B2F')

    categories = [
        ('Backend', ['Java 17', 'Spring Boot 3.2', 'Spring Cloud', 'Spring Security', 'Spring Kafka'], '#00D2FF'),
        ('Frontend', ['React 18', 'Axios', 'STOMP.js', 'SockJS', 'React Router'], '#7B2FFF'),
        ('Инфраструктура', ['PostgreSQL', 'MongoDB', 'Apache Kafka', 'Docker Compose', 'Eureka'], '#00E676'),
    ]

    for i, (cat, items, color) in enumerate(categories):
        x = 0.3 + i * 4
        # Category header
        header = FancyBboxPatch((x, 3.8), 3.4, 0.7, boxstyle="round,pad=0.08",
                                facecolor=color, edgecolor='none')
        ax.add_patch(header)
        ax.text(x + 1.7, 4.15, cat, ha='center', va='center',
                fontsize=13, fontweight='bold', color='#1B1B2F')

        # Items
        for j, item in enumerate(items):
            y = 3.2 - j * 0.65
            item_box = FancyBboxPatch((x, y), 3.4, 0.5, boxstyle="round,pad=0.05",
                                      facecolor='#16213E', edgecolor='#333355', linewidth=0.5)
            ax.add_patch(item_box)
            ax.text(x + 1.7, y + 0.25, item, ha='center', va='center',
                    fontsize=10, color='#D0D0DE')

    plt.savefig(f'{OUT_DIR}/tech_stack.png', dpi=150, bbox_inches='tight',
                facecolor='#1B1B2F', edgecolor='none')
    plt.close()

create_tech_stack()
print('  tech_stack.png')

# --- Communication comparison ---
def create_comm_comparison():
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.patch.set_facecolor('#1B1B2F')

    for ax in axes:
        ax.set_xlim(0, 6)
        ax.set_ylim(0, 5)
        ax.axis('off')

    # Synchronous
    ax = axes[0]
    header = FancyBboxPatch((0.2, 4.0), 5.6, 0.7, boxstyle="round,pad=0.08",
                            facecolor='#00D2FF', edgecolor='none')
    ax.add_patch(header)
    ax.text(3, 4.35, 'Синхронная', ha='center', va='center',
            fontsize=14, fontweight='bold', color='#1B1B2F')

    sync_items = ['REST API (HTTP)', 'WebSocket + STOMP', 'Feign Client', 'Мгновенный отклик', 'Real-time доставка']
    for i, item in enumerate(sync_items):
        y = 3.3 - i * 0.65
        box = FancyBboxPatch((0.2, y), 5.6, 0.5, boxstyle="round,pad=0.05",
                             facecolor='#16213E', edgecolor='#00D2FF40', linewidth=0.5)
        ax.add_patch(box)
        ax.text(3, y+0.25, item, ha='center', va='center', fontsize=11, color='#D0D0DE')

    # Asynchronous
    ax = axes[1]
    header = FancyBboxPatch((0.2, 4.0), 5.6, 0.7, boxstyle="round,pad=0.08",
                            facecolor='#FF6B35', edgecolor='none')
    ax.add_patch(header)
    ax.text(3, 4.35, 'Асинхронная', ha='center', va='center',
            fontsize=14, fontweight='bold', color='white')

    async_items = ['Apache Kafka', 'Топик: chat-messages', 'Publish-Subscribe', 'Гарантия доставки', 'Развязка компонентов']
    for i, item in enumerate(async_items):
        y = 3.3 - i * 0.65
        box = FancyBboxPatch((0.2, y), 5.6, 0.5, boxstyle="round,pad=0.05",
                             facecolor='#16213E', edgecolor='#FF6B3540', linewidth=0.5)
        ax.add_patch(box)
        ax.text(3, y+0.25, item, ha='center', va='center', fontsize=11, color='#D0D0DE')

    plt.tight_layout()
    plt.savefig(f'{OUT_DIR}/comm_comparison.png', dpi=150, bbox_inches='tight',
                facecolor='#1B1B2F', edgecolor='none')
    plt.close()

create_comm_comparison()
print('  comm_comparison.png')

# --- Message flow diagram (simplified for slide) ---
def create_message_flow():
    fig, ax = plt.subplots(figsize=(12, 4.5))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 4.5)
    ax.axis('off')
    fig.patch.set_facecolor('#1B1B2F')

    steps = [
        (0.5, 'React\nClient', '#61DAFB'),
        (2.8, 'WebSocket\n/STOMP', '#00D2FF'),
        (5.1, 'Chat\nService', '#3498DB'),
        (7.4, 'Apache\nKafka', '#2C3E50'),
        (9.7, 'Message\nService', '#FF6B35'),
    ]

    for x, label, color in steps:
        box = FancyBboxPatch((x, 1.2), 1.8, 2.0, boxstyle="round,pad=0.1",
                             facecolor=color, edgecolor='white', linewidth=1)
        ax.add_patch(box)
        ax.text(x+0.9, 2.2, label, ha='center', va='center',
                fontsize=11, fontweight='bold', color='white', linespacing=1.3)

    # Arrows
    for i in range(len(steps)-1):
        x1 = steps[i][0] + 1.8
        x2 = steps[i+1][0]
        ax.annotate('', xy=(x2, 2.2), xytext=(x1, 2.2),
                    arrowprops=dict(arrowstyle='->', color='#00D2FF', lw=2))

    # Labels
    labels = ['отправка', 'трансляция', 'publish', 'consume + save']
    for i, label in enumerate(labels):
        x = (steps[i][0] + 1.8 + steps[i+1][0]) / 2
        ax.text(x, 3.5, label, ha='center', va='center', fontsize=9,
                color='#A0A0B0', style='italic')

    # MongoDB at the end
    mongo = FancyBboxPatch((9.7, 0.0), 1.8, 0.8, boxstyle="round,pad=0.05",
                            facecolor='#4DB33D', edgecolor='white', linewidth=1)
    ax.add_patch(mongo)
    ax.text(10.6, 0.4, 'MongoDB', ha='center', va='center',
            fontsize=10, fontweight='bold', color='white')
    ax.annotate('', xy=(10.6, 0.8), xytext=(10.6, 1.2),
                arrowprops=dict(arrowstyle='->', color='#4DB33D', lw=2))

    plt.savefig(f'{OUT_DIR}/message_flow.png', dpi=150, bbox_inches='tight',
                facecolor='#1B1B2F', edgecolor='none')
    plt.close()

create_message_flow()
print('  message_flow.png')

# --- Database schema (simplified for slide) ---
def create_db_schema():
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5)
    ax.axis('off')
    fig.patch.set_facecolor('#1B1B2F')

    tables = [
        (0.3, 'users', 'PostgreSQL (auth_db)', ['id PK', 'username', 'email', 'password', 'role'], '#336791'),
        (3.3, 'chat_rooms', 'PostgreSQL (chat_db)', ['id PK', 'name', 'type', 'creator_id', 'avatar_url'], '#336791'),
        (6.3, 'chat_participants', 'PostgreSQL (chat_db)', ['id PK', 'chat_room_id FK', 'user_id', 'joined_at'], '#336791'),
        (9.3, 'messages', 'MongoDB (messages_db)', ['_id', 'chatRoomId', 'senderId', 'content', 'messageType'], '#4DB33D'),
    ]

    for x, name, db, fields, color in tables:
        # Header
        header = FancyBboxPatch((x, 3.8), 2.6, 0.6, boxstyle="round,pad=0.05",
                                facecolor=color, edgecolor='none')
        ax.add_patch(header)
        ax.text(x+1.3, 4.1, name, ha='center', va='center',
                fontsize=10, fontweight='bold', color='white')
        ax.text(x+1.3, 3.5, db, ha='center', va='center',
                fontsize=7, color='#A0A0B0', style='italic')

        # Fields
        for i, field in enumerate(fields):
            y = 3.1 - i * 0.5
            box = FancyBboxPatch((x, y), 2.6, 0.4, boxstyle="round,pad=0.03",
                                 facecolor='#16213E', edgecolor='#333355', linewidth=0.5)
            ax.add_patch(box)
            ax.text(x+1.3, y+0.2, field, ha='center', va='center',
                    fontsize=9, color='#D0D0DE')

    # Relationship arrow
    ax.annotate('', xy=(6.3, 2.6), xytext=(5.9, 3.5),
                arrowprops=dict(arrowstyle='->', color='#FF4157', lw=1.5))
    ax.text(5.7, 3.0, '1:N', fontsize=9, color='#FF4157', fontweight='bold')

    plt.savefig(f'{OUT_DIR}/db_schema.png', dpi=150, bbox_inches='tight',
                facecolor='#1B1B2F', edgecolor='none')
    plt.close()

create_db_schema()
print('  db_schema.png')

# --- Services overview ---
def create_services():
    fig, ax = plt.subplots(figsize=(12, 5.5))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5.5)
    ax.axis('off')
    fig.patch.set_facecolor('#1B1B2F')

    services = [
        (0.3, 3.5, 'Discovery\nService', ':8761', 'Eureka реестр\nсервисов', '#27AE60'),
        (4, 3.5, 'API\nGateway', ':8080', 'Маршрутизация\n+ JWT фильтр', '#8E44AD'),
        (7.7, 3.5, 'Auth\nService', ':8085', 'Регистрация\nJWT-токены', '#E74C3C'),
        (0.3, 0.8, 'Chat\nService', ':8082', 'WebSocket\n+ Kafka Producer', '#3498DB'),
        (4, 0.8, 'Message\nService', ':8083', 'Kafka Consumer\n+ MongoDB', '#F39C12'),
        (7.7, 0.8, 'Notification\nService', ':8084', 'Kafka Consumer\nуведомления', '#1ABC9C'),
    ]

    for x, y, name, port, desc, color in services:
        box = FancyBboxPatch((x, y), 3.2, 1.5, boxstyle="round,pad=0.1",
                             facecolor='#16213E', edgecolor=color, linewidth=2)
        ax.add_patch(box)

        # Color bar at top
        bar = FancyBboxPatch((x+0.05, y+1.1), 3.1, 0.35, boxstyle="round,pad=0.02",
                             facecolor=color, edgecolor='none')
        ax.add_patch(bar)
        ax.text(x+1.6, y+1.27, f'{name}  {port}', ha='center', va='center',
                fontsize=9, fontweight='bold', color='white')

        ax.text(x+1.6, y+0.5, desc, ha='center', va='center',
                fontsize=8, color='#A0A0B0', linespacing=1.4)

    plt.savefig(f'{OUT_DIR}/services.png', dpi=150, bbox_inches='tight',
                facecolor='#1B1B2F', edgecolor='none')
    plt.close()

create_services()
print('  services.png')

print('All images generated.')
print()

# ============================================================
# BUILD PRESENTATION
# ============================================================
print('Building presentation...')

# We'll use the existing architecture diagram too
arch_img = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/diagrams/architecture.png'
seq_img = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/diagrams/sequence.png'
usecase_img = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/diagrams/use_case.png'

# ============================
# SLIDE 1 — Title
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
add_bg(slide)

# Accent shapes
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_BLUE)
add_shape(slide, Cm(0), Cm(8), Cm(33.87), Cm(0.15), ACCENT_BLUE)

add_text_box(slide, Cm(2.5), Cm(1.5), Cm(28), Cm(2),
             'Молдавский государственный университет', 16, GRAY, False, PP_ALIGN.LEFT)
add_text_box(slide, Cm(2.5), Cm(2.5), Cm(28), Cm(2),
             'Факультет Математики и Информатики | Департамент Информатики', 12, GRAY, False, PP_ALIGN.LEFT)

add_text_box(slide, Cm(2.5), Cm(4.5), Cm(28), Cm(4),
             'Система микросервисов с синхронной\nи асинхронной коммуникацией на Spring\nдля обработки онлайн-чата',
             28, WHITE, True, PP_ALIGN.LEFT)

add_accent_line(slide, Cm(2.5), Cm(10.5), Cm(8), ACCENT_BLUE)

add_text_box(slide, Cm(2.5), Cm(11), Cm(14), Cm(1.5),
             'Студент: Maximenco Stanislav, I-2101', 14, LIGHT_GRAY, False, PP_ALIGN.LEFT)
add_text_box(slide, Cm(2.5), Cm(12.2), Cm(14), Cm(1.5),
             'Руководитель: Ulmanu Cristian, Dr. conf. univ', 14, LIGHT_GRAY, False, PP_ALIGN.LEFT)

add_text_box(slide, Cm(2.5), Cm(16), Cm(14), Cm(1.5),
             'Кишинев, 2025', 14, GRAY, False, PP_ALIGN.LEFT)

# Дипломная работа badge
badge = add_shape(slide, Cm(24), Cm(11), Cm(8), Cm(2.5), ACCENT_BLUE)
add_text_box(slide, Cm(24.5), Cm(11.3), Cm(7), Cm(2),
             'ДИПЛОМНАЯ\nРАБОТА', 18, BG_DARK, True, PP_ALIGN.CENTER)

print('  Slide 1: Title')

# ============================
# SLIDE 2 — Contents
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_PURPLE)

add_text_box(slide, Cm(2.5), Cm(1), Cm(20), Cm(2),
             'Содержание', 32, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(3), Cm(5), ACCENT_PURPLE)

sections = [
    ('01', 'Актуальность и цели работы', ACCENT_BLUE),
    ('02', 'Теоретические основы', ACCENT_PURPLE),
    ('03', 'Используемые технологии', ACCENT_GREEN),
    ('04', 'Архитектура системы', ACCENT_BLUE),
    ('05', 'Реализация микросервисов', ACCENT_ORANGE),
    ('06', 'Демонстрация приложения', ACCENT_RED),
    ('07', 'Выводы и перспективы', ACCENT_GREEN),
]

for i, (num, title, color) in enumerate(sections):
    y = Cm(4 + i * 1.8)
    # Number circle
    circle = slide.shapes.add_shape(MSO_SHAPE.OVAL, Cm(2.5), y, Cm(1.2), Cm(1.2))
    circle.fill.solid()
    circle.fill.fore_color.rgb = color
    circle.line.fill.background()
    add_text_box(slide, Cm(2.55), Pt(y + Cm(0.15)), Cm(1.1), Cm(0.9),
                 num, 14, BG_DARK, True, PP_ALIGN.CENTER)

    add_text_box(slide, Cm(4.5), y + Cm(0.1), Cm(20), Cm(1),
                 title, 18, WHITE, False)

print('  Slide 2: Contents')

# ============================
# SLIDE 3 — Актуальность
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_BLUE)

add_text_box(slide, Cm(2.5), Cm(0.8), Cm(20), Cm(2),
             'Актуальность темы', 32, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(2.8), Cm(5), ACCENT_BLUE)

add_image_safe(slide, f'{OUT_DIR}/stats.png', Cm(1.5), Cm(3.5), width=Cm(30))

add_bullet_box(slide, Cm(2), Cm(11), Cm(29), Cm(7), '', [
    'Мессенджеры стали основой повседневной и деловой коммуникации',
    'Монолитные архитектуры не справляются с масштабируемостью и отказоустойчивостью',
    'Микросервисы — стандарт индустрии: Netflix, Uber, Spotify, WhatsApp',
    'Актуально для Молдовы: цифровизация бизнеса и государственных услуг',
], title_size=1, bullet_size=13, bullet_color=LIGHT_GRAY)

print('  Slide 3: Relevance')

# ============================
# SLIDE 4 — Цели и задачи
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_GREEN)

add_text_box(slide, Cm(2.5), Cm(0.8), Cm(20), Cm(2),
             'Цель и задачи работы', 32, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(2.8), Cm(5), ACCENT_GREEN)

# Goal card
goal_card = add_shape(slide, Cm(2), Cm(3.5), Cm(29), Cm(3), BG_CARD)
add_text_box(slide, Cm(3), Cm(3.8), Cm(27), Cm(2.5),
             'Цель: проектирование и реализация системы микросервисов, использующей '
             'синхронную (REST API, WebSocket/STOMP) и асинхронную (Apache Kafka) '
             'коммуникацию для обработки онлайн-чата в реальном времени.',
             14, LIGHT_GRAY, False, PP_ALIGN.LEFT)

add_bullet_box(slide, Cm(2), Cm(7.5), Cm(15), Cm(10), 'Теоретические задачи', [
    'Анализ микросервисной архитектуры',
    'Исследование паттернов коммуникации',
    'Изучение WebSocket/STOMP и Apache Kafka',
    'Анализ Service Discovery и API Gateway',
], title_size=18, bullet_size=12, title_color=ACCENT_BLUE)

add_bullet_box(slide, Cm(17), Cm(7.5), Cm(15), Cm(10), 'Практические задачи', [
    'Разработка 6 микросервисов на Spring Boot',
    'JWT-аутентификация, WebSocket, Kafka',
    'PostgreSQL + MongoDB (Database per Service)',
    'Клиентское SPA на React 18',
], title_size=18, bullet_size=12, title_color=ACCENT_GREEN)

print('  Slide 4: Goals')

# ============================
# SLIDE 5 — Новизна и значимость
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_PURPLE)

add_text_box(slide, Cm(2.5), Cm(0.8), Cm(20), Cm(2),
             'Новизна и значимость', 32, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(2.8), Cm(5), ACCENT_PURPLE)

cards = [
    ('Новизна', 'Гибридный подход к коммуникации:\nсинхронный WebSocket для мгновенной\nдоставки + асинхронный Kafka для\nнадёжного сохранения данных', ACCENT_BLUE, Cm(1.5)),
    ('Теоретическая\nзначимость', 'Систематизация и сравнительный\nанализ паттернов синхронной\nи асинхронной коммуникации\nв микросервисных системах', ACCENT_PURPLE, Cm(11.5)),
    ('Практическая\nзначимость', 'Система может служить основой\nдля корпоративных мессенджеров,\nсистем поддержки клиентов,\nплатформ совместной работы', ACCENT_GREEN, Cm(21.5)),
]

for title, desc, color, left in cards:
    card = add_shape(slide, left, Cm(4), Cm(9), Cm(8.5), BG_CARD)
    # Color top bar
    add_shape(slide, left, Cm(4), Cm(9), Cm(0.3), color)
    add_text_box(slide, left + Cm(0.8), Cm(4.8), Cm(7.5), Cm(2),
                 title, 18, color, True, PP_ALIGN.LEFT)
    add_text_box(slide, left + Cm(0.8), Cm(7), Cm(7.5), Cm(5),
                 desc, 13, LIGHT_GRAY, False, PP_ALIGN.LEFT)

print('  Slide 5: Novelty')

# ============================
# SLIDE 6 — Технологии
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_GREEN)

add_text_box(slide, Cm(2.5), Cm(0.8), Cm(20), Cm(2),
             'Используемые технологии', 32, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(2.8), Cm(5), ACCENT_GREEN)

add_image_safe(slide, f'{OUT_DIR}/tech_stack.png', Cm(1), Cm(3.5), width=Cm(31))

print('  Slide 6: Technologies')

# ============================
# SLIDE 7 — Архитектура
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, RGBColor(0xFF, 0xFF, 0xFF))  # White bg for architecture diagram
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_BLUE)

add_text_box(slide, Cm(2.5), Cm(0.3), Cm(20), Cm(1.5),
             'Архитектура системы', 28, RGBColor(0x2C, 0x3E, 0x50), True)

add_image_safe(slide, arch_img, Cm(0.5), Cm(2), width=Cm(32))

print('  Slide 7: Architecture')

# ============================
# SLIDE 8 — 6 микросервисов
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_ORANGE)

add_text_box(slide, Cm(2.5), Cm(0.8), Cm(20), Cm(2),
             '6 микросервисов', 32, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(2.8), Cm(5), ACCENT_ORANGE)

add_image_safe(slide, f'{OUT_DIR}/services.png', Cm(0.5), Cm(3.5), width=Cm(31))

add_text_box(slide, Cm(11.5), Cm(3.5), Cm(20), Cm(1),
             'Каждый сервис — независимый Spring Boot процесс со своей БД',
             11, GRAY, False, PP_ALIGN.CENTER)

print('  Slide 8: Microservices')

# ============================
# SLIDE 9 — Коммуникация
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_BLUE)

add_text_box(slide, Cm(2.5), Cm(0.8), Cm(25), Cm(2),
             'Синхронная vs Асинхронная коммуникация', 28, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(2.8), Cm(5), ACCENT_BLUE)

add_image_safe(slide, f'{OUT_DIR}/comm_comparison.png', Cm(1), Cm(3.5), width=Cm(31))

print('  Slide 9: Communication')

# ============================
# SLIDE 10 — Поток сообщений
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_ORANGE)

add_text_box(slide, Cm(2.5), Cm(0.8), Cm(20), Cm(2),
             'Поток обработки сообщения', 32, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(2.8), Cm(5), ACCENT_ORANGE)

add_image_safe(slide, f'{OUT_DIR}/message_flow.png', Cm(0.5), Cm(3.5), width=Cm(32))

add_bullet_box(slide, Cm(1.5), Cm(10), Cm(30), Cm(7.5), '', [
    'WebSocket обеспечивает мгновенную доставку пользователям (< 50мс)',
    'Kafka гарантирует надёжное сохранение в MongoDB (at-least-once)',
    'Два независимых Consumer: Message Service и Notification Service',
    'Разделение синхронного и асинхронного каналов позволяет масштабировать независимо',
], title_size=1, bullet_size=13, bullet_color=LIGHT_GRAY)

print('  Slide 10: Message Flow')

# ============================
# SLIDE 11 — База данных
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_PURPLE)

add_text_box(slide, Cm(2.5), Cm(0.8), Cm(20), Cm(2),
             'Проектирование базы данных', 32, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(2.8), Cm(5), ACCENT_PURPLE)

add_image_safe(slide, f'{OUT_DIR}/db_schema.png', Cm(0.5), Cm(3.5), width=Cm(32))

add_text_box(slide, Cm(2), Cm(11.5), Cm(29), Cm(3),
             'Паттерн Database per Service: PostgreSQL для реляционных данных '
             '(пользователи, чаты) • MongoDB для документоориентированного хранения сообщений '
             '• Индексы на chatRoomId и timestamp для быстрых запросов',
             12, GRAY, False, PP_ALIGN.LEFT)

print('  Slide 11: Database')

# ============================
# SLIDE 12 — React клиент
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, RGBColor(0x61, 0xDA, 0xFB))

add_text_box(slide, Cm(2.5), Cm(0.8), Cm(20), Cm(2),
             'Клиентское приложение (React)', 32, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(2.8), Cm(5), RGBColor(0x61, 0xDA, 0xFB))

features = [
    ('Аутентификация', 'JWT-токены\nРегистрация / Вход\nsessionStorage', ACCENT_BLUE),
    ('Обмен сообщениями', 'WebSocket + STOMP\nReal-time доставка\nИстория с пагинацией', ACCENT_GREEN),
    ('Мультимедиа', 'Изображения и видео\nГолосовые сообщения\nMediaRecorder API', ACCENT_ORANGE),
    ('Управление чатами', 'Создание / удаление\nЗакрепление\nИзменение аватара', ACCENT_PURPLE),
]

for i, (title, desc, color) in enumerate(features):
    x = Cm(1.5 + i * 7.8)
    card = add_shape(slide, x, Cm(4), Cm(7), Cm(8.5), BG_CARD)
    add_shape(slide, x, Cm(4), Cm(7), Cm(0.3), color)
    add_text_box(slide, x + Cm(0.5), Cm(4.8), Cm(6), Cm(1.5),
                 title, 16, color, True, PP_ALIGN.CENTER)
    add_text_box(slide, x + Cm(0.5), Cm(6.5), Cm(6), Cm(5),
                 desc, 13, LIGHT_GRAY, False, PP_ALIGN.CENTER)

print('  Slide 12: React Client')

# ============================
# SLIDE 13 — Тестирование
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_GREEN)

add_text_box(slide, Cm(2.5), Cm(0.8), Cm(20), Cm(2),
             'Тестирование и результаты', 32, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(2.8), Cm(5), ACCENT_GREEN)

tests = [
    ('✓', 'Микросервисная инфраструктура', '5 сервисов зарегистрированы в Eureka, статус UP', ACCENT_GREEN),
    ('✓', 'Аутентификация', 'JWT-токены: регистрация, вход, валидация, ошибки 401/400', ACCENT_GREEN),
    ('✓', 'Обмен сообщениями', 'WebSocket real-time доставка + сохранение в MongoDB через Kafka', ACCENT_GREEN),
    ('✓', 'Мультимедиа', 'Загрузка изображений, видео и голосовых сообщений (до 50 МБ)', ACCENT_GREEN),
    ('✓', 'Управление чатами', 'Создание, удаление (только владелец), аватары, закрепление', ACCENT_GREEN),
]

for i, (icon, title, desc, color) in enumerate(tests):
    y = Cm(3.8 + i * 2.2)
    card = add_shape(slide, Cm(2), y, Cm(29), Cm(1.8), BG_CARD)
    # Check icon
    add_text_box(slide, Cm(2.5), y + Cm(0.2), Cm(1.5), Cm(1.5),
                 icon, 20, color, True, PP_ALIGN.CENTER)
    add_text_box(slide, Cm(4.5), y + Cm(0.1), Cm(8), Cm(1.5),
                 title, 16, WHITE, True, PP_ALIGN.LEFT)
    add_text_box(slide, Cm(13), y + Cm(0.2), Cm(17), Cm(1.5),
                 desc, 12, GRAY, False, PP_ALIGN.LEFT)

print('  Slide 13: Testing')

# ============================
# SLIDE 14 — Выводы
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_shape(slide, Cm(0), Cm(0), Cm(0.5), prs.slide_height, ACCENT_BLUE)

add_text_box(slide, Cm(2.5), Cm(0.8), Cm(20), Cm(2),
             'Выводы', 32, WHITE, True)
add_accent_line(slide, Cm(2.5), Cm(2.8), Cm(5), ACCENT_BLUE)

conclusions = [
    ('Разработана', 'микросервисная система из 6 независимых сервисов\nна Java 17 / Spring Boot 3.2 / Spring Cloud', ACCENT_BLUE),
    ('Реализован', 'гибридный подход: синхронная коммуникация (WebSocket)\n+ асинхронная обработка (Apache Kafka)', ACCENT_PURPLE),
    ('Обеспечена', 'безопасность через JWT-аутентификацию\nи API Gateway фильтрацию', ACCENT_RED),
    ('Создано', 'клиентское SPA на React 18 с мультимедиа,\nreal-time сообщениями и адаптивным интерфейсом', ACCENT_GREEN),
    ('Подтверждена', 'корректность работы всех компонентов\nпри тестировании полного цикла', ACCENT_ORANGE),
]

for i, (word, desc, color) in enumerate(conclusions):
    y = Cm(3.5 + i * 2.3)
    add_shape(slide, Cm(2), y, Cm(0.3), Cm(1.8), color)
    add_text_box(slide, Cm(3), y + Cm(0.1), Cm(5), Cm(1.5),
                 word, 18, color, True, PP_ALIGN.LEFT)
    add_text_box(slide, Cm(9), y + Cm(0.15), Cm(22), Cm(1.5),
                 desc, 13, LIGHT_GRAY, False, PP_ALIGN.LEFT)

print('  Slide 14: Conclusions')

# ============================
# SLIDE 15 — Спасибо
# ============================
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)

# Big centered "Thank you"
add_text_box(slide, Cm(0), Cm(5), Cm(33.87), Cm(3),
             'Спасибо за внимание!', 44, WHITE, True, PP_ALIGN.CENTER)

add_accent_line(slide, Cm(13), Cm(9), Cm(7), ACCENT_BLUE)

add_text_box(slide, Cm(0), Cm(10), Cm(33.87), Cm(2),
             'Maximenco Stanislav | I-2101 | Прикладная информатика',
             16, GRAY, False, PP_ALIGN.CENTER)

add_text_box(slide, Cm(0), Cm(12), Cm(33.87), Cm(2),
             'Кишинев, 2025', 14, GRAY, False, PP_ALIGN.CENTER)

print('  Slide 15: Thank you')

# ============================================================
# SAVE
# ============================================================
output_path = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/diploma_presentation.pptx'
prs.save(output_path)
print(f'\nPresentation saved: {output_path}')
print(f'Total slides: {len(prs.slides)}')
