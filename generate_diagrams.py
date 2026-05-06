# -*- coding: utf-8 -*-
"""
Generate diagrams for the diploma thesis and insert them into diploma_thesis.docx
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np
import os

OUT_DIR = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/diagrams'
os.makedirs(OUT_DIR, exist_ok=True)

# Common style
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 10

# ============================================================
# 1. SYSTEM ARCHITECTURE DIAGRAM
# ============================================================
def draw_architecture():
    fig, ax = plt.subplots(1, 1, figsize=(14, 10))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis('off')
    ax.set_aspect('equal')

    def draw_box(x, y, w, h, text, color='#4A90D9', text_color='white', fontsize=9, subtext=None):
        box = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1",
                             facecolor=color, edgecolor='#2C3E50', linewidth=1.5)
        ax.add_patch(box)
        if subtext:
            ax.text(x + w/2, y + h/2 + 0.15, text, ha='center', va='center',
                    fontsize=fontsize, fontweight='bold', color=text_color)
            ax.text(x + w/2, y + h/2 - 0.2, subtext, ha='center', va='center',
                    fontsize=7, color=text_color, style='italic')
        else:
            ax.text(x + w/2, y + h/2, text, ha='center', va='center',
                    fontsize=fontsize, fontweight='bold', color=text_color)

    def draw_arrow(x1, y1, x2, y2, text='', color='#2C3E50', style='->', lw=1.5):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle=style, color=color, lw=lw))
        if text:
            mx, my = (x1+x2)/2, (y1+y2)/2
            ax.text(mx, my + 0.15, text, ha='center', va='bottom',
                    fontsize=7, color=color, style='italic',
                    bbox=dict(boxstyle='round,pad=0.2', facecolor='white', edgecolor='none', alpha=0.8))

    def draw_db(x, y, text, color='#E67E22'):
        # Cylinder shape for database
        w, h = 1.8, 0.8
        ellipse_h = 0.15
        # Body
        rect = plt.Rectangle((x, y), w, h, facecolor=color, edgecolor='#2C3E50', linewidth=1.5)
        ax.add_patch(rect)
        # Top ellipse
        top = matplotlib.patches.Ellipse((x + w/2, y + h), w, ellipse_h*2,
                                          facecolor=color, edgecolor='#2C3E50', linewidth=1.5)
        ax.add_patch(top)
        # Bottom ellipse
        bot = matplotlib.patches.Ellipse((x + w/2, y), w, ellipse_h*2,
                                          facecolor=color, edgecolor='#2C3E50', linewidth=1.5)
        ax.add_patch(bot)
        ax.text(x + w/2, y + h/2, text, ha='center', va='center',
                fontsize=8, fontweight='bold', color='white')

    # Title
    ax.text(7, 9.6, 'Архитектура системы микросервисов', ha='center', va='center',
            fontsize=14, fontweight='bold', color='#2C3E50')

    # Client (React)
    draw_box(5.5, 8.2, 3, 0.8, 'React SPA', color='#61DAFB', text_color='#1a1a1a',
             fontsize=11, subtext='порт 3000')

    # API Gateway
    draw_box(5, 6.5, 4, 0.8, 'API Gateway', color='#8E44AD',
             fontsize=11, subtext='порт 8080')

    # Discovery Service
    draw_box(11, 6.5, 2.5, 0.8, 'Discovery Service', color='#27AE60',
             fontsize=9, subtext='Eureka :8761')

    # Microservices row
    draw_box(0.3, 4.2, 2.5, 0.8, 'Auth Service', color='#E74C3C',
             fontsize=9, subtext='порт 8085')
    draw_box(3.5, 4.2, 2.5, 0.8, 'Chat Service', color='#3498DB',
             fontsize=9, subtext='порт 8082')
    draw_box(6.7, 4.2, 2.5, 0.8, 'Message Service', color='#F39C12',
             fontsize=9, subtext='порт 8083')
    draw_box(10, 4.2, 2.8, 0.8, 'Notification Service', color='#1ABC9C',
             fontsize=9, subtext='порт 8084')

    # Kafka
    draw_box(5.5, 2.3, 3, 0.7, 'Apache Kafka', color='#2C3E50',
             fontsize=10, subtext='топик: chat-messages')

    # Databases
    draw_db(0.3, 0.5, 'PostgreSQL\nauth_db', color='#336791')
    draw_db(3.2, 0.5, 'PostgreSQL\nchat_db', color='#336791')
    draw_db(6.5, 0.5, 'MongoDB\nmessages_db', color='#4DB33D')
    draw_db(10, 0.5, 'File System\nuploads/', color='#95A5A6')

    # Arrows: Client -> Gateway
    draw_arrow(7, 8.2, 7, 7.35, 'REST / WebSocket')

    # Gateway -> Services
    draw_arrow(5.5, 6.5, 1.55, 5.05, 'REST')
    draw_arrow(6.2, 6.5, 4.75, 5.05, 'REST/WS')
    draw_arrow(7.8, 6.5, 7.95, 5.05, 'REST')
    draw_arrow(8.5, 6.5, 11.4, 5.05, 'REST')

    # Gateway <-> Discovery
    draw_arrow(9, 6.9, 11, 6.9, 'Eureka', style='<->')

    # Chat Service -> Kafka
    draw_arrow(4.75, 4.2, 6.2, 3.05, 'publish')

    # Kafka -> Message Service
    draw_arrow(7.8, 2.3, 7.95, 4.15, 'consume', color='#E67E22')

    # Kafka -> Notification Service
    draw_arrow(8.5, 2.65, 11.4, 4.15, 'consume', color='#1ABC9C')

    # Services -> Databases
    draw_arrow(1.55, 4.2, 1.2, 1.45, '')
    draw_arrow(4.75, 4.2, 4.1, 1.45, '')
    draw_arrow(7.95, 4.2, 7.4, 1.45, '')
    draw_arrow(7.95, 4.2, 10.9, 1.45, '')

    # Chat Service -> Auth Service (Feign)
    draw_arrow(3.5, 4.6, 2.8, 4.6, 'Feign', color='#9B59B6', style='<->')

    # Legend
    legend_y = 0.0
    ax.text(0.3, legend_y, 'REST', fontsize=7, color='#2C3E50', style='italic')
    ax.text(1.3, legend_y, '— синхронная коммуникация', fontsize=7, color='#666')
    ax.text(5.5, legend_y, 'Kafka', fontsize=7, color='#2C3E50', style='italic')
    ax.text(6.4, legend_y, '— асинхронная коммуникация', fontsize=7, color='#666')

    plt.tight_layout()
    plt.savefig(f'{OUT_DIR}/architecture.png', dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print('Architecture diagram saved.')


# ============================================================
# 2. MESSAGE SEQUENCE DIAGRAM
# ============================================================
def draw_sequence():
    fig, ax = plt.subplots(1, 1, figsize=(14, 10))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 11)
    ax.axis('off')

    ax.text(7, 10.6, 'Диаграмма последовательности: отправка сообщения',
            ha='center', fontsize=13, fontweight='bold', color='#2C3E50')

    # Actors/components
    actors = [
        (1.5, 'Пользователь A\n(React)', '#61DAFB'),
        (4, 'Chat Service\n(WebSocket)', '#3498DB'),
        (6.5, 'STOMP\nБрокер', '#8E44AD'),
        (9, 'Message\nService', '#F39C12'),
        (11.5, 'Notification\nService', '#1ABC9C'),
    ]

    # Draw actor boxes at top
    for x, name, color in actors:
        box = FancyBboxPatch((x-0.7, 9.6), 1.4, 0.8, boxstyle="round,pad=0.08",
                             facecolor=color, edgecolor='#2C3E50', linewidth=1.2)
        ax.add_patch(box)
        ax.text(x, 10.0, name, ha='center', va='center', fontsize=8,
                fontweight='bold', color='white' if color != '#61DAFB' else '#1a1a1a')

    # Lifelines
    for x, _, _ in actors:
        ax.plot([x, x], [1.0, 9.6], '--', color='#BDC3C7', linewidth=1, zorder=0)

    # Kafka box (between Message and Notification lifelines)
    kafka_x = 7.5
    kafka_box = FancyBboxPatch((kafka_x-0.5, 5.8), 1.0, 0.5, boxstyle="round,pad=0.05",
                                facecolor='#2C3E50', edgecolor='#2C3E50', linewidth=1)
    ax.add_patch(kafka_box)
    ax.text(kafka_x, 6.05, 'Kafka', ha='center', va='center', fontsize=8,
            fontweight='bold', color='white')

    def msg(x1, x2, y, text, color='#2C3E50', dashed=False):
        style = 'simple,head_width=4,head_length=3'
        ls = '--' if dashed else '-'
        ax.annotate('', xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(arrowstyle='->', color=color, lw=1.5,
                                    linestyle=ls))
        mid = (x1 + x2) / 2
        ax.text(mid, y + 0.15, text, ha='center', va='bottom', fontsize=7.5,
                color=color, style='italic',
                bbox=dict(facecolor='white', edgecolor='none', alpha=0.9, pad=1))

    def step_label(y, num, text):
        ax.text(0.1, y, f'{num}.', fontsize=9, fontweight='bold', color='#E74C3C')
        ax.text(0.35, y, text, fontsize=7.5, color='#555')

    # Step 1: User sends message via WebSocket
    y = 9.0
    step_label(y, 1, 'Отправка')
    msg(1.5, 4, y, '/app/chat/{id}  [WebSocket]', '#3498DB')

    # Step 2: Chat Service broadcasts via STOMP
    y = 8.0
    step_label(y, 2, 'Трансляция')
    msg(4, 6.5, y, 'convertAndSend()', '#8E44AD')

    # Step 3: STOMP delivers to subscribers
    y = 7.2
    step_label(y, 3, 'Доставка')
    msg(6.5, 1.5, y, '/topic/chat/{id}  [real-time]', '#27AE60')
    ax.text(1.5, y - 0.3, 'Пользователь B', ha='center', fontsize=7, color='#27AE60',
            style='italic')

    # Step 4: Chat Service publishes to Kafka
    y = 6.05
    step_label(y, 4, 'Публикация')
    msg(4, kafka_x - 0.5, y, 'publish(chat-messages)', '#2C3E50')

    # Step 5: Message Service consumes from Kafka
    y = 5.0
    step_label(y, 5, 'Сохранение')
    msg(kafka_x, 9, y, 'consume()', '#F39C12', dashed=True)

    # Step 6: Save to MongoDB
    y = 4.2
    msg(9, 10.5, y, 'save → MongoDB', '#F39C12')
    # MongoDB icon
    mongo_box = FancyBboxPatch((10.3, y-0.25), 1.2, 0.5, boxstyle="round,pad=0.05",
                                facecolor='#4DB33D', edgecolor='#2C3E50', linewidth=1)
    ax.add_patch(mongo_box)
    ax.text(10.9, y, 'MongoDB', ha='center', va='center', fontsize=7,
            fontweight='bold', color='white')

    # Step 7: Notification Service consumes from Kafka
    y = 3.2
    step_label(y, 6, 'Уведомление')
    msg(kafka_x, 11.5, y, 'consume()', '#1ABC9C', dashed=True)

    # Step 8: Create notification
    y = 2.4
    msg(11.5, 12.5, y, 'notify', '#1ABC9C')
    notif_box = FancyBboxPatch((12.3, y-0.25), 1.2, 0.5, boxstyle="round,pad=0.05",
                                facecolor='#1ABC9C', edgecolor='#2C3E50', linewidth=1)
    ax.add_patch(notif_box)
    ax.text(12.9, y, 'In-memory', ha='center', va='center', fontsize=7,
            fontweight='bold', color='white')

    # Legend
    ax.plot([0.5, 1.2], [1.3, 1.3], '-', color='#3498DB', lw=1.5)
    ax.text(1.4, 1.3, '— синхронно (WebSocket/REST)', fontsize=7.5, va='center', color='#555')
    ax.plot([6, 6.7], [1.3, 1.3], '--', color='#F39C12', lw=1.5)
    ax.text(6.9, 1.3, '— асинхронно (Kafka)', fontsize=7.5, va='center', color='#555')

    plt.tight_layout()
    plt.savefig(f'{OUT_DIR}/sequence.png', dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print('Sequence diagram saved.')


# ============================================================
# 3. DATABASE ER DIAGRAM
# ============================================================
def draw_er_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(14, 8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis('off')

    ax.text(7, 7.6, 'Схема базы данных', ha='center', fontsize=13,
            fontweight='bold', color='#2C3E50')

    def draw_table(x, y, title, fields, color='#336791', width=3.2):
        h_title = 0.45
        h_field = 0.32
        total_h = h_title + h_field * len(fields)

        # Title bar
        title_box = FancyBboxPatch((x, y - h_title), width, h_title,
                                    boxstyle="round,pad=0.02",
                                    facecolor=color, edgecolor='#2C3E50', linewidth=1.2)
        ax.add_patch(title_box)
        ax.text(x + width/2, y - h_title/2, title, ha='center', va='center',
                fontsize=9, fontweight='bold', color='white')

        # Fields
        for i, (fname, ftype, is_key) in enumerate(fields):
            fy = y - h_title - h_field * (i + 1)
            field_box = plt.Rectangle((x, fy), width, h_field,
                                       facecolor='#F8F9FA' if i % 2 == 0 else '#FFFFFF',
                                       edgecolor='#DEE2E6', linewidth=0.5)
            ax.add_patch(field_box)
            prefix = 'PK ' if is_key else '    '
            ax.text(x + 0.15, fy + h_field/2, f'{prefix}{fname}', ha='left', va='center',
                    fontsize=7.5, fontweight='bold' if is_key else 'normal', color='#2C3E50')
            ax.text(x + width - 0.15, fy + h_field/2, ftype, ha='right', va='center',
                    fontsize=7, color='#7F8C8D', style='italic')

        return y - h_title, y - h_title - h_field * len(fields)

    # PostgreSQL label
    ax.text(3.3, 7.15, 'PostgreSQL', fontsize=11, fontweight='bold', color='#336791')

    # Table: users (auth_db)
    users_fields = [
        ('id', 'BIGINT PK', True),
        ('username', 'VARCHAR(50)', False),
        ('email', 'VARCHAR', False),
        ('password', 'VARCHAR', False),
        ('role', 'ENUM', False),
        ('created_at', 'TIMESTAMP', False),
        ('is_active', 'BOOLEAN', False),
    ]
    draw_table(0.3, 6.7, 'users  (auth_db)', users_fields, color='#336791')

    # Table: chat_rooms (chat_db)
    rooms_fields = [
        ('id', 'BIGINT PK', True),
        ('name', 'VARCHAR(100)', False),
        ('type', 'ENUM', False),
        ('creator_id', 'BIGINT', False),
        ('avatar_url', 'VARCHAR', False),
        ('created_at', 'TIMESTAMP', False),
    ]
    draw_table(4.2, 6.7, 'chat_rooms  (chat_db)', rooms_fields, color='#336791')

    # Table: chat_participants
    parts_fields = [
        ('id', 'BIGINT PK', True),
        ('chat_room_id', 'BIGINT FK', True),
        ('user_id', 'BIGINT', False),
        ('joined_at', 'TIMESTAMP', False),
    ]
    draw_table(4.2, 3.8, 'chat_participants  (chat_db)', parts_fields, color='#336791')

    # MongoDB label
    ax.text(11.5, 7.15, 'MongoDB', fontsize=11, fontweight='bold', color='#4DB33D')

    # Collection: messages (messages_db)
    msg_fields = [
        ('_id', 'ObjectId PK', True),
        ('chatRoomId', 'Long (indexed)', False),
        ('senderId', 'Long', False),
        ('senderUsername', 'String', False),
        ('content', 'String', False),
        ('messageType', 'String', False),
        ('fileUrl', 'String', False),
        ('timestamp', 'DateTime (indexed)', False),
        ('status', 'String', False),
    ]
    draw_table(9.5, 6.7, 'messages  (messages_db)', msg_fields, color='#4DB33D', width=3.8)

    # Relationships arrows
    # chat_rooms 1 -> N chat_participants
    ax.annotate('', xy=(5.8, 3.8), xytext=(5.8, 4.78),
                arrowprops=dict(arrowstyle='->', color='#E74C3C', lw=1.5))
    ax.text(6.05, 4.3, '1 : N', fontsize=8, color='#E74C3C', fontweight='bold')

    # Unique constraint label
    ax.text(4.4, 2.25, 'UNIQUE (chat_room_id, user_id)', fontsize=7,
            color='#9B59B6', style='italic')

    plt.tight_layout()
    plt.savefig(f'{OUT_DIR}/er_diagram.png', dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print('ER diagram saved.')


# ============================================================
# 4. USE CASE DIAGRAM
# ============================================================
def draw_use_case():
    fig, ax = plt.subplots(1, 1, figsize=(12, 10))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.axis('off')

    ax.text(6, 9.6, 'Диаграмма прецедентов использования (Use Case)',
            ha='center', fontsize=13, fontweight='bold', color='#2C3E50')

    # Actor (stick figure)
    def draw_actor(x, y, label):
        # Head
        circle = plt.Circle((x, y + 0.3), 0.2, facecolor='white', edgecolor='#2C3E50', linewidth=1.5)
        ax.add_patch(circle)
        # Body
        ax.plot([x, x], [y + 0.1, y - 0.3], '-', color='#2C3E50', lw=1.5)
        # Arms
        ax.plot([x - 0.25, x + 0.25], [y, y], '-', color='#2C3E50', lw=1.5)
        # Legs
        ax.plot([x, x - 0.2], [y - 0.3, y - 0.6], '-', color='#2C3E50', lw=1.5)
        ax.plot([x, x + 0.2], [y - 0.3, y - 0.6], '-', color='#2C3E50', lw=1.5)
        # Label
        ax.text(x, y - 0.85, label, ha='center', fontsize=9, fontweight='bold', color='#2C3E50')

    def draw_usecase(x, y, text, color='#EBF5FB'):
        ellipse = matplotlib.patches.Ellipse((x, y), 3.2, 0.6,
                                              facecolor=color, edgecolor='#2980B9', linewidth=1.2)
        ax.add_patch(ellipse)
        ax.text(x, y, text, ha='center', va='center', fontsize=8, color='#2C3E50')

    # System boundary
    sys_box = FancyBboxPatch((2.5, 0.5), 7.5, 8.5, boxstyle="round,pad=0.15",
                              facecolor='#FAFAFA', edgecolor='#BDC3C7', linewidth=1.5,
                              linestyle='--')
    ax.add_patch(sys_box)
    ax.text(6.25, 8.7, 'Система онлайн-чата', ha='center', fontsize=10,
            fontweight='bold', color='#7F8C8D', style='italic')

    # Actor
    draw_actor(1.0, 5.5, 'Пользователь')

    # Use cases
    cases = [
        (6, 8.2, 'Регистрация'),
        (6, 7.4, 'Вход в систему (JWT)'),
        (6, 6.5, 'Создание чата (личный / групповой)'),
        (6, 5.7, 'Отправка текстового сообщения'),
        (6, 4.9, 'Отправка изображения / видео'),
        (6, 4.1, 'Запись голосового сообщения'),
        (6, 3.3, 'Просмотр истории сообщений'),
        (6, 2.5, 'Поиск по сообщениям'),
        (6, 1.7, 'Управление чатом (удаление, аватар)'),
        (6, 0.9, 'Закрепление чата'),
    ]

    colors = ['#EBF5FB', '#EBF5FB', '#E8F8F5', '#FEF9E7', '#FEF9E7',
              '#FEF9E7', '#F5EEF8', '#F5EEF8', '#FDEDEC', '#FDEDEC']

    for (x, y, text), color in zip(cases, colors):
        draw_usecase(x, y, text, color)
        # Connect actor to use case
        ax.plot([1.3, x - 1.6], [5.2, y], '-', color='#BDC3C7', lw=0.8)

    plt.tight_layout()
    plt.savefig(f'{OUT_DIR}/use_case.png', dpi=200, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    plt.close()
    print('Use case diagram saved.')


# ============================================================
# RUN ALL
# ============================================================
draw_architecture()
draw_sequence()
draw_er_diagram()
draw_use_case()
print(f'\nAll diagrams saved to: {OUT_DIR}')
