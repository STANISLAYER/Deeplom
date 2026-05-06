# -*- coding: utf-8 -*-
"""Generate final diploma presentation (14 slides max)."""
from __future__ import annotations

import os
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

from pptx import Presentation
from pptx.util import Cm, Pt, Emu
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor


ROOT = Path('.')
ASSETS = ROOT / 'ppt_images_final'
ASSETS.mkdir(exist_ok=True)

# -----------------------------
# Palette & typography
# -----------------------------
NAVY = RGBColor(0x0F, 0x2A, 0x43)
BLUE = RGBColor(0x1E, 0x6F, 0xD9)
CYAN = RGBColor(0x14, 0xB8, 0xC8)
ORANGE = RGBColor(0xF2, 0x9F, 0x05)
RED = RGBColor(0xE6, 0x39, 0x46)
BG = RGBColor(0xF5, 0xF8, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEXT = RGBColor(0x16, 0x26, 0x36)
MUTED = RGBColor(0x5E, 0x6D, 0x7E)

TITLE_FONT = 'Microsoft YaHei'
BODY_FONT = 'Calibri'


def hex_to_rgb(hex_color: str):
    hex_color = hex_color.strip('#')
    return tuple(int(hex_color[i:i+2], 16) / 255.0 for i in (0, 2, 4))


# -----------------------------
# Chart generation
# -----------------------------
def gen_relevance_cards(path: Path):
    fig, ax = plt.subplots(figsize=(12, 5), dpi=160)
    fig.patch.set_facecolor('#F5F8FC')
    ax.set_facecolor('#F5F8FC')
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5)
    ax.axis('off')

    cards = [
        ('3.5 млрд+', 'пользователей\nмессенджеров\nк 2025 году', '#1E6FD9'),
        ('6', 'реализованных\nмикросервисов\nв проекте', '#14B8C8'),
        ('2 канала', 'WebSocket + Kafka\nв одной системе\n(гибридный подход)', '#F29F05'),
    ]

    for i, (num, label, color) in enumerate(cards):
        x = 0.7 + i * 3.85
        rect = FancyBboxPatch(
            (x, 0.55), 3.35, 3.9,
            boxstyle='round,pad=0.02,rounding_size=0.14',
            facecolor='white', edgecolor=color, linewidth=2.2
        )
        ax.add_patch(rect)
        ax.text(x + 1.675, 3.2, num, ha='center', va='center', fontsize=28,
                color=color, fontweight='bold')
        ax.text(x + 1.675, 1.85, label, ha='center', va='center', fontsize=12,
                color='#425466', linespacing=1.4)

    plt.tight_layout()
    fig.savefig(path, facecolor='#F5F8FC', bbox_inches='tight')
    plt.close(fig)


def gen_stack(path: Path):
    fig, ax = plt.subplots(figsize=(12, 5.8), dpi=160)
    fig.patch.set_facecolor('#F5F8FC')
    ax.set_facecolor('#F5F8FC')
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.axis('off')

    cols = [
        ('Backend', ['Java 17', 'Spring Boot 3.2', 'Spring Cloud', 'Spring Security', 'OpenFeign'], '#1E6FD9'),
        ('Data & Events', ['PostgreSQL', 'MongoDB', 'Apache Kafka', 'Zookeeper'], '#14B8C8'),
        ('Frontend & DevOps', ['React 18', 'STOMP.js + SockJS', 'Axios', 'Docker Compose'], '#F29F05'),
    ]

    for i, (title, items, color) in enumerate(cols):
        x = 0.45 + i * 3.95
        header = FancyBboxPatch((x, 5.15), 3.45, 0.62,
                                boxstyle='round,pad=0.03,rounding_size=0.1',
                                facecolor=color, edgecolor='none')
        ax.add_patch(header)
        ax.text(x + 1.72, 5.46, title, ha='center', va='center', fontsize=12,
                color='white', fontweight='bold')

        for j, item in enumerate(items):
            y = 4.42 - j * 0.82
            box = FancyBboxPatch((x, y), 3.45, 0.62,
                                 boxstyle='round,pad=0.03,rounding_size=0.08',
                                 facecolor='white', edgecolor='#D9E2EC', linewidth=1.2)
            ax.add_patch(box)
            ax.text(x + 1.72, y + 0.31, item, ha='center', va='center', fontsize=10.5,
                    color='#223344')

    plt.tight_layout()
    fig.savefig(path, facecolor='#F5F8FC', bbox_inches='tight')
    plt.close(fig)


def gen_services(path: Path):
    fig, ax = plt.subplots(figsize=(12, 5.8), dpi=160)
    fig.patch.set_facecolor('#F5F8FC')
    ax.set_facecolor('#F5F8FC')
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.axis('off')

    services = [
        (0.5, 3.4, 'Discovery Service', ':8761', 'Eureka registry', '#2A9D8F'),
        (4.2, 3.4, 'API Gateway', ':8080', 'Routing + JWT filter', '#1E6FD9'),
        (7.9, 3.4, 'Auth Service', ':8085', 'JWT auth, users', '#E76F51'),
        (0.5, 1.0, 'Chat Service', ':8082', 'WebSocket + Kafka producer', '#14B8C8'),
        (4.2, 1.0, 'Message Service', ':8083', 'Kafka consumer + MongoDB', '#F29F05'),
        (7.9, 1.0, 'Notification Service', ':8084', 'Kafka consumer', '#8E7CC3'),
    ]

    for x, y, name, port, desc, color in services:
        box = FancyBboxPatch((x, y), 3.2, 1.6,
                             boxstyle='round,pad=0.04,rounding_size=0.12',
                             facecolor='white', edgecolor=color, linewidth=2)
        ax.add_patch(box)
        ax.text(x + 1.6, y + 1.13, f'{name} {port}', ha='center', va='center',
                fontsize=10.4, color=color, fontweight='bold')
        ax.text(x + 1.6, y + 0.56, desc, ha='center', va='center',
                fontsize=9.2, color='#425466')

    # guide arrows
    arrows = [((3.7, 4.2), (4.2, 4.2)), ((7.4, 4.2), (7.9, 4.2)), ((5.8, 3.35), (5.8, 2.62))]
    for (x1, y1), (x2, y2) in arrows:
        arr = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='->', mutation_scale=12,
                              linewidth=1.4, color='#7A8A9A')
        ax.add_patch(arr)

    plt.tight_layout()
    fig.savefig(path, facecolor='#F5F8FC', bbox_inches='tight')
    plt.close(fig)


def gen_comm(path: Path):
    fig, ax = plt.subplots(figsize=(12, 5.2), dpi=160)
    fig.patch.set_facecolor('#F5F8FC')
    ax.set_facecolor('#F5F8FC')
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5.2)
    ax.axis('off')

    # left card
    l = FancyBboxPatch((0.5, 0.55), 5.3, 4.1,
                       boxstyle='round,pad=0.05,rounding_size=0.12',
                       facecolor='white', edgecolor='#1E6FD9', linewidth=2)
    ax.add_patch(l)
    ax.text(3.15, 4.3, 'Синхронная коммуникация', ha='center', va='center',
            fontsize=13, color='#1E6FD9', fontweight='bold')
    sync_items = ['REST API', 'WebSocket / STOMP', 'Немедленный отклик', 'Подходит для real-time UX']
    for i, t in enumerate(sync_items):
        ax.text(1.0, 3.62 - i * 0.8, f'• {t}', fontsize=11, color='#2B3C4D')

    # right card
    r = FancyBboxPatch((6.2, 0.55), 5.3, 4.1,
                       boxstyle='round,pad=0.05,rounding_size=0.12',
                       facecolor='white', edgecolor='#F29F05', linewidth=2)
    ax.add_patch(r)
    ax.text(8.85, 4.3, 'Асинхронная коммуникация', ha='center', va='center',
            fontsize=13, color='#C07400', fontweight='bold')
    async_items = ['Apache Kafka', 'Topic: chat-messages', 'Publish/Subscribe', 'Надежность и развязка сервисов']
    for i, t in enumerate(async_items):
        ax.text(6.7, 3.62 - i * 0.8, f'• {t}', fontsize=11, color='#2B3C4D')

    plt.tight_layout()
    fig.savefig(path, facecolor='#F5F8FC', bbox_inches='tight')
    plt.close(fig)


def gen_pipeline(path: Path):
    fig, ax = plt.subplots(figsize=(12, 4.6), dpi=160)
    fig.patch.set_facecolor('#F5F8FC')
    ax.set_facecolor('#F5F8FC')
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 4.6)
    ax.axis('off')

    steps = [
        (0.5, 'React\nClient', '#1E6FD9'),
        (2.75, 'Chat\nService', '#14B8C8'),
        (5.0, 'Kafka\nchat-messages', '#F29F05'),
        (7.25, 'Message\nService', '#E76F51'),
        (9.5, 'MongoDB\n+ Notifications', '#2A9D8F'),
    ]

    for x, label, color in steps:
        box = FancyBboxPatch((x, 1.3), 1.9, 1.95,
                             boxstyle='round,pad=0.05,rounding_size=0.1',
                             facecolor='white', edgecolor=color, linewidth=2)
        ax.add_patch(box)
        ax.text(x + 0.95, 2.27, label, ha='center', va='center', fontsize=10.2,
                color='#203040', fontweight='bold')

    arrows = [
        (2.4, 2.28, 2.75, 2.28),
        (4.65, 2.28, 5.0, 2.28),
        (6.9, 2.28, 7.25, 2.28),
        (9.15, 2.28, 9.5, 2.28),
    ]
    for x1, y1, x2, y2 in arrows:
        ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle='->',
                                     mutation_scale=12, linewidth=1.6, color='#6B7C8C'))

    labels = ['send', 'publish', 'consume', 'persist + notify']
    xs = [2.58, 4.83, 7.08, 9.33]
    for x, t in zip(xs, labels):
        ax.text(x, 3.52, t, fontsize=9.5, color='#6B7C8C', ha='center')

    plt.tight_layout()
    fig.savefig(path, facecolor='#F5F8FC', bbox_inches='tight')
    plt.close(fig)


def gen_impact(path: Path):
    fig, ax = plt.subplots(figsize=(12, 5.2), dpi=160)
    fig.patch.set_facecolor('#F5F8FC')
    ax.set_facecolor('#F5F8FC')
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5.2)
    ax.axis('off')

    left = FancyBboxPatch((0.5, 0.55), 5.3, 4.1,
                          boxstyle='round,pad=0.05,rounding_size=0.12',
                          facecolor='white', edgecolor='#1E6FD9', linewidth=2)
    right = FancyBboxPatch((6.2, 0.55), 5.3, 4.1,
                           boxstyle='round,pad=0.05,rounding_size=0.12',
                           facecolor='white', edgecolor='#14B8C8', linewidth=2)
    ax.add_patch(left)
    ax.add_patch(right)

    ax.text(3.15, 4.3, 'Польза для Республики Молдова', ha='center', va='center',
            fontsize=13, color='#1E6FD9', fontweight='bold')
    md = [
        '• Основа для цифровых гос- и муниципальных сервисов',
        '• Поддержка локальных SME: мессенджеры и support-чаты',
        '• Снижение стоимости масштабирования IT-решений',
        '• Технологическая база для eGov и EdTech-проектов',
    ]
    for i, t in enumerate(md):
        ax.text(0.85, 3.65 - i * 0.8, t, fontsize=10.3, color='#2B3C4D')

    ax.text(8.85, 4.3, 'Глобальная применимость', ha='center', va='center',
            fontsize=13, color='#0F7E8A', fontweight='bold')
    gl = [
        '• Реплицируемый шаблон гибридной коммуникации',
        '• Подходит для финтеха, e-commerce, collaborative apps',
        '• Устойчивость при высоких пиковых нагрузках',
        '• Быстрая интеграция новых сервисов без остановки системы',
    ]
    for i, t in enumerate(gl):
        ax.text(6.55, 3.65 - i * 0.8, t, fontsize=10.3, color='#2B3C4D')

    plt.tight_layout()
    fig.savefig(path, facecolor='#F5F8FC', bbox_inches='tight')
    plt.close(fig)


def generate_assets():
    gen_relevance_cards(ASSETS / 'relevance.png')
    gen_stack(ASSETS / 'stack.png')
    gen_services(ASSETS / 'services.png')
    gen_comm(ASSETS / 'comm.png')
    gen_pipeline(ASSETS / 'pipeline.png')
    gen_impact(ASSETS / 'impact.png')


# -----------------------------
# PPT helpers
# -----------------------------
def add_bg(slide):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = BG


def add_header(slide, title: str, subtitle: str = ''):
    add_bg(slide)

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Cm(0), Cm(0), Cm(33.867), Cm(1.25))
    bar.fill.solid()
    bar.fill.fore_color.rgb = NAVY
    bar.line.fill.background()

    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Cm(0), Cm(1.25), Cm(33.867), Cm(0.15))
    accent.fill.solid()
    accent.fill.fore_color.rgb = CYAN
    accent.line.fill.background()

    title_box = slide.shapes.add_textbox(Cm(1.2), Cm(1.8), Cm(30), Cm(1.6))
    tf = title_box.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.name = TITLE_FONT
    p.font.color.rgb = NAVY

    if subtitle:
        sub_box = slide.shapes.add_textbox(Cm(1.2), Cm(3.05), Cm(31), Cm(1.0))
        st = sub_box.text_frame
        st.clear()
        sp = st.paragraphs[0]
        sp.text = subtitle
        sp.font.size = Pt(14)
        sp.font.name = BODY_FONT
        sp.font.color.rgb = MUTED


def add_text(slide, left, top, width, height, text, size=16, color=TEXT,
             bold=False, align=PP_ALIGN.LEFT, font=BODY_FONT):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.clear()
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font
    p.alignment = align
    return box


def add_bullets(slide, left, top, width, height, bullets, size=13, color=TEXT):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True
    tf.clear()
    for i, b in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f'• {b}'
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.font.name = BODY_FONT
        p.space_after = Pt(6)



def add_card(slide, left, top, width, height, title, body, accent_color=BLUE):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = RGBColor(0xD8, 0xE1, 0xEA)

    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, Cm(0.22), height)
    accent.fill.solid()
    accent.fill.fore_color.rgb = accent_color
    accent.line.fill.background()

    add_text(slide, left + Cm(0.45), top + Cm(0.25), width - Cm(0.8), Cm(1.2),
             title, size=15, color=accent_color, bold=True)
    add_text(slide, left + Cm(0.45), top + Cm(1.2), width - Cm(0.8), height - Cm(1.5),
             body, size=12.3, color=TEXT)


# -----------------------------
# Build presentation
# -----------------------------
def build_presentation() -> Path:
    prs = Presentation()
    prs.slide_width = Emu(12192000)
    prs.slide_height = Emu(6858000)

    arch_img = ROOT / 'diagrams' / 'architecture.png'
    seq_img = ROOT / 'diagrams' / 'sequence.png'
    use_case_img = ROOT / 'diagrams' / 'use_case.png'
    er_img = ROOT / 'diagrams' / 'er_diagram.png'

    # 1. Title
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide)
    top = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Cm(0), Cm(0), Cm(33.867), Cm(2.0))
    top.fill.solid()
    top.fill.fore_color.rgb = NAVY
    top.line.fill.background()
    stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Cm(0), Cm(2.0), Cm(33.867), Cm(0.2))
    stripe.fill.solid()
    stripe.fill.fore_color.rgb = CYAN
    stripe.line.fill.background()

    add_text(slide, Cm(1.2), Cm(0.42), Cm(31), Cm(1.2),
             'Молдавский государственный университет', size=17, color=WHITE, font=TITLE_FONT, bold=True)
    add_text(slide, Cm(1.2), Cm(3.1), Cm(31), Cm(4.2),
             'Система микросервисов с синхронной\nи асинхронной коммуникацией на Spring\nдля обработки онлайн-чата',
             size=34, color=NAVY, bold=True, font=TITLE_FONT)
    add_text(slide, Cm(1.2), Cm(10.6), Cm(16), Cm(2.2),
             'Студент: Maximenco Stanislav\nГруппа: I-2302\nРуководитель: Ulmanu Cristian',
             size=14, color=MUTED)
    badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Cm(22.5), Cm(10.7), Cm(9.9), Cm(2.5))
    badge.fill.solid()
    badge.fill.fore_color.rgb = BLUE
    badge.line.fill.background()
    add_text(slide, Cm(22.9), Cm(11.2), Cm(9), Cm(1.8), 'ДИПЛОМНАЯ\nРАБОТА', size=19,
             color=WHITE, bold=True, align=PP_ALIGN.CENTER, font=TITLE_FONT)
    add_text(slide, Cm(1.2), Cm(17.2), Cm(10), Cm(0.8), 'Кишинев, 2026', size=12, color=MUTED)

    # 2. Relevance
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Актуальность темы', 'Почему задача важна сегодня')
    slide.shapes.add_picture(str(ASSETS / 'relevance.png'), Cm(1.0), Cm(4.0), width=Cm(31.8))
    add_bullets(slide, Cm(1.4), Cm(10.8), Cm(31), Cm(5.4), [
        'Монолитные системы ограничивают масштабирование и усложняют развитие продукта.',
        'Для real-time чатов критичны одновременно скорость доставки и надежное сохранение сообщений.',
        'Тема соответствует современным требованиям к отказоустойчивым распределенным системам.',
    ], size=13)

    # 3. Goal & tasks
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Цель, объект и задачи исследования')
    add_card(slide, Cm(1.2), Cm(4.0), Cm(31.2), Cm(2.9),
             'Цель работы',
             'Проектирование и реализация микросервисной системы онлайн-чата, сочетающей синхронную (REST/WebSocket) и асинхронную (Kafka) коммуникацию.')
    add_card(slide, Cm(1.2), Cm(7.2), Cm(15.2), Cm(8.5),
             'Теоретические задачи',
             'Анализ эволюции архитектур от монолита к микросервисам.\nСравнение синхронных и асинхронных паттернов.\nИзучение WebSocket/STOMP, Kafka, Service Discovery и API Gateway.',
             accent_color=BLUE)
    add_card(slide, Cm(17.2), Cm(7.2), Cm(15.2), Cm(8.5),
             'Практические задачи',
             'Реализация 6 микросервисов на Spring Boot/Spring Cloud.\nJWT-аутентификация, WebSocket, Kafka, PostgreSQL + MongoDB.\nКлиентское SPA на React и проверка полного цикла сообщений.',
             accent_color=CYAN)

    # 4. Novelty and significance
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Научная новизна и значимость')
    add_card(slide, Cm(1.2), Cm(4.0), Cm(10.1), Cm(10.8),
             'Новизна',
             'В единой системе объединены:\n• мгновенная доставка через WebSocket\n• надежная асинхронная обработка через Kafka\nЭто снижает связанность сервисов и повышает устойчивость.',
             accent_color=ORANGE)
    add_card(slide, Cm(11.8), Cm(4.0), Cm(10.1), Cm(10.8),
             'Теоретическая значимость',
             'Систематизированы критерии выбора каналов межсервисного взаимодействия в зависимости от требований к задержке, надежности и масштабу.',
             accent_color=BLUE)
    add_card(slide, Cm(22.4), Cm(4.0), Cm(10.1), Cm(10.8),
             'Практическая значимость',
             'Архитектура применима как основа для корпоративных мессенджеров, клиентской поддержки и платформ совместной работы.',
             accent_color=CYAN)

    # 5. Tech stack
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Технологический стек проекта')
    slide.shapes.add_picture(str(ASSETS / 'stack.png'), Cm(1.0), Cm(3.9), width=Cm(31.8))

    # 6. Architecture
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Общая архитектура системы')
    slide.shapes.add_picture(str(arch_img), Cm(0.8), Cm(3.6), width=Cm(32.2))
    add_text(slide, Cm(1.1), Cm(16.2), Cm(31), Cm(1.2),
             'Единая точка входа (API Gateway), централизованное обнаружение сервисов (Eureka), разделение доменов ответственности.',
             size=12, color=MUTED)

    # 7. Services
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Реализация: 6 микросервисов')
    slide.shapes.add_picture(str(ASSETS / 'services.png'), Cm(1.0), Cm(3.9), width=Cm(31.8))
    add_text(slide, Cm(1.2), Cm(16.0), Cm(31), Cm(1.5),
             'Сервисы разворачиваются независимо и взаимодействуют через REST/WebSocket/Kafka.', size=12.2, color=MUTED)

    # 8. Data model
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Модель данных и хранение')
    slide.shapes.add_picture(str(er_img), Cm(1.2), Cm(4.0), width=Cm(17.6))
    add_card(slide, Cm(19.3), Cm(4.1), Cm(13.0), Cm(10.8),
             'Паттерн Database per Service',
             'Auth Service и Chat Service используют PostgreSQL (auth_db, chat_db).\nMessage Service использует MongoDB для сообщений.\nТакое разделение повышает автономность и упрощает масштабирование.',
             accent_color=BLUE)

    # 9. Sync vs Async
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Синхронная и асинхронная коммуникация')
    slide.shapes.add_picture(str(ASSETS / 'comm.png'), Cm(1.0), Cm(4.1), width=Cm(31.8))

    # 10. Message pipeline
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Сквозной поток обработки сообщения')
    slide.shapes.add_picture(str(ASSETS / 'pipeline.png'), Cm(1.0), Cm(4.0), width=Cm(31.8))
    add_text(slide, Cm(1.2), Cm(11.0), Cm(15.4), Cm(5.0),
             'Этапы:\n1) клиент отправляет сообщение\n2) Chat Service транслирует по WebSocket\n3) событие публикуется в Kafka\n4) consumers сохраняют данные и формируют уведомления',
             size=12.5)
    slide.shapes.add_picture(str(seq_img), Cm(17.0), Cm(10.8), width=Cm(15.9))

    # 11. Frontend features
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Клиентское SPA на React')
    add_card(slide, Cm(1.2), Cm(4.0), Cm(10.0), Cm(4.8),
             'Аутентификация',
             'Регистрация/вход, JWT в sessionStorage, защищенные API-запросы.',
             accent_color=BLUE)
    add_card(slide, Cm(11.8), Cm(4.0), Cm(10.0), Cm(4.8),
             'Сообщения',
             'Real-time подписки через STOMP, история сообщений, группировка по дате.',
             accent_color=CYAN)
    add_card(slide, Cm(22.4), Cm(4.0), Cm(10.0), Cm(4.8),
             'Мультимедиа',
             'Изображения, видео, голосовые сообщения (MediaRecorder), загрузка файлов до 50MB.',
             accent_color=ORANGE)
    add_card(slide, Cm(1.2), Cm(9.2), Cm(10.0), Cm(4.8),
             'Управление чатами',
             'Создание личных/групповых чатов, добавление участников, удаление владельцем.',
             accent_color=BLUE)
    add_card(slide, Cm(11.8), Cm(9.2), Cm(10.0), Cm(4.8),
             'UX-функции',
             'Закрепление чатов, аватары, адаптивный интерфейс, светлая/темная темы.',
             accent_color=CYAN)
    slide.shapes.add_picture(str(use_case_img), Cm(22.4), Cm(9.2), width=Cm(10.0))

    # 12. Testing
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Тестирование и результаты')
    add_bullets(slide, Cm(1.4), Cm(4.3), Cm(31), Cm(11), [
        'Проверена регистрация сервисов в Eureka: AUTH, CHAT, MESSAGE, NOTIFICATION, API-GATEWAY со статусом UP.',
        'Подтверждены сценарии JWT-аутентификации: корректный вход/регистрация, ошибки 401 и 400 для невалидных сценариев.',
        'Проверен полный цикл сообщений: мгновенная доставка по WebSocket + сохранение в MongoDB через Kafka.',
        'Проверены мультимедиа-сценарии: изображения, видео и voice-сообщения.',
        'Подтверждена корректность операций управления чатами и разграничения прав.',
    ], size=13)

    # 13. Moldova and global impact
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Практическая польза: Молдова и глобальный контекст')
    slide.shapes.add_picture(str(ASSETS / 'impact.png'), Cm(1.0), Cm(4.0), width=Cm(31.8))

    # 14. Conclusions
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, 'Выводы и перспективы развития')
    add_bullets(slide, Cm(1.4), Cm(4.2), Cm(31), Cm(10.5), [
        'Реализована рабочая микросервисная система онлайн-чата на Spring/React с гибридной коммуникацией.',
        'WebSocket обеспечивает real-time пользовательский опыт, Kafka — надежное асинхронное сохранение и расширяемость.',
        'Архитектура демонстрирует масштабируемость, модульность и готовность к производственному развитию.',
        'Перспективы: observability (Prometheus/Grafana), CI/CD, horizontal scaling и cloud deployment.',
    ], size=13)

    thanks = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Cm(8.8), Cm(14.8), Cm(16.2), Cm(2.1))
    thanks.fill.solid()
    thanks.fill.fore_color.rgb = NAVY
    thanks.line.fill.background()
    add_text(slide, Cm(9.1), Cm(15.2), Cm(15.6), Cm(1.2), 'Спасибо за внимание!',
             size=21, color=WHITE, bold=True, align=PP_ALIGN.CENTER, font=TITLE_FONT)

    out = ROOT / 'diploma_presentation_final_14.pptx'
    prs.save(str(out))
    return out


if __name__ == '__main__':
    generate_assets()
    output_path = build_presentation()
    print(f'Created: {output_path}')
