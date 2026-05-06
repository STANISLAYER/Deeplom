# -*- coding: utf-8 -*-
"""Insert user UI screenshots into the diploma presentation."""
from __future__ import annotations

from pathlib import Path
from dataclasses import dataclass
from typing import Dict, List, Optional
from datetime import datetime

from PIL import Image
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

SRC_PPT = Path('diploma_presentation_final_14.pptx')
OUT_PPT = Path('diploma_presentation_final_14_with_ui.pptx')
IMG_DIR = Path('presentation_screenshots')
TARGET_SLIDE_IDX = 10  # slide 11: Клиентское SPA

NAVY = RGBColor(0x0F, 0x2A, 0x43)
BLUE = RGBColor(0x1E, 0x6F, 0xD9)
BG = RGBColor(0xF5, 0xF8, 0xFC)
TEXT = RGBColor(0x1D, 0x2D, 0x3D)
MUTED = RGBColor(0x5E, 0x6D, 0x7E)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


@dataclass
class Shot:
    path: Path
    w: int
    h: int

    @property
    def ratio(self) -> float:
        return self.w / self.h

    @property
    def area(self) -> int:
        return self.w * self.h


def load_shots() -> List[Shot]:
    exts = {'.png', '.jpg', '.jpeg', '.webp'}
    shots: List[Shot] = []
    for p in sorted(IMG_DIR.iterdir()):
        if p.is_file() and p.suffix.lower() in exts:
            with Image.open(p) as im:
                w, h = im.size
            shots.append(Shot(p, w, h))
    return shots


def pick(shots: List[Shot], predicate) -> Optional[Shot]:
    candidates = [s for s in shots if predicate(s)]
    if not candidates:
        return None
    return sorted(candidates, key=lambda x: x.area, reverse=True)[0]


def classify(shots: List[Shot]) -> Dict[str, Optional[Shot]]:
    left = shots.copy()

    def take(predicate):
        nonlocal left
        s = pick(left, predicate)
        if s:
            left = [x for x in left if x.path != s.path]
        return s

    classes: Dict[str, Optional[Shot]] = {
        'input_bar': take(lambda s: s.ratio > 8.0),
        'chat_window': take(lambda s: 3.5 < s.ratio <= 8.0),
        'chat_info': take(lambda s: s.h / s.w > 1.9),
        'new_chat_modal': take(lambda s: 1.45 < s.h / s.w <= 1.9 and s.w >= 350),
        'media_message': take(lambda s: 1.45 < s.h / s.w <= 1.9 and s.w < 350),
    }

    regular = sorted([s for s in left if 0.8 <= s.ratio <= 1.7], key=lambda x: x.area, reverse=True)
    if regular:
        classes['login'] = regular[0]
        left.remove(regular[0])
    else:
        classes['login'] = None

    if regular[1:]:
        classes['sidebar'] = regular[1]
        left.remove(regular[1])
    else:
        classes['sidebar'] = take(lambda s: True)

    for key in ['input_bar', 'chat_window', 'chat_info', 'new_chat_modal', 'media_message', 'login', 'sidebar']:
        if classes[key] is None and left:
            classes[key] = left.pop(0)

    return classes


def add_text(slide, left, top, width, height, text, size=12, color=TEXT, bold=False, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.clear()
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = 'Calibri'
    p.alignment = align
    return tb


def remove_content_below(slide, y_cm: float):
    threshold = Cm(y_cm)
    for shape in list(slide.shapes):
        if shape.top >= threshold:
            sp = shape._element
            sp.getparent().remove(sp)


def add_image_card(slide, img_path: Path, x, y, w, h, title: str):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    card.fill.solid()
    card.fill.fore_color.rgb = WHITE
    card.line.color.rgb = RGBColor(0xD7, 0xE1, 0xEC)

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, Cm(0.62))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(0xE9, 0xF0, 0xF8)
    bar.line.fill.background()

    add_text(slide, x + Cm(0.25), y + Cm(0.08), w - Cm(0.5), Cm(0.45), title, size=10, color=NAVY, bold=True)

    img_left = x + Cm(0.22)
    img_top = y + Cm(0.74)
    img_w = w - Cm(0.44)
    img_h = h - Cm(0.95)

    with Image.open(img_path) as im:
        iw, ih = im.size

    # fit image into box preserving aspect ratio
    box_ratio = img_w / img_h
    img_ratio = iw / ih

    if img_ratio > box_ratio:
        draw_w = img_w
        draw_h = img_w / img_ratio
        draw_left = img_left
        draw_top = img_top + (img_h - draw_h) / 2
    else:
        draw_h = img_h
        draw_w = img_h * img_ratio
        draw_top = img_top
        draw_left = img_left + (img_w - draw_w) / 2

    slide.shapes.add_picture(str(img_path), draw_left, draw_top, width=draw_w, height=draw_h)


def main():
    if not SRC_PPT.exists():
        raise FileNotFoundError(f'Не найден файл презентации: {SRC_PPT}')

    shots = load_shots()
    if len(shots) < 4:
        raise RuntimeError('Нужно минимум 4 изображения в папке presentation_screenshots (лучше 6).')

    mapping = classify(shots)

    prs = Presentation(str(SRC_PPT))
    slide = prs.slides[TARGET_SLIDE_IDX]

    remove_content_below(slide, 3.85)

    # subtitle for screenshot slide
    add_text(slide, Cm(1.2), Cm(3.15), Cm(31), Cm(0.7),
             'Скриншоты реализованного пользовательского интерфейса',
             size=12, color=MUTED)

    # layout
    if len(shots) <= 4:
        layouts = [
            ('login', 'Экран входа', 1.2, 4.0, 12.8, 10.4),
            ('chat_info', 'Информация о чате', 14.4, 4.0, 8.8, 10.4),
            ('sidebar', 'Список чатов', 23.6, 4.0, 9.2, 6.2),
            ('input_bar', 'Панель ввода сообщения', 23.6, 10.5, 9.2, 3.9),
            ('chat_window', 'Окно чата', 14.4, 14.8, 18.4, 2.8),
            ('new_chat_modal', 'Создание нового чата', 1.2, 14.8, 12.8, 2.8),
            ('media_message', 'Мультимедиа-сообщение', 1.2, 14.8, 12.8, 2.8),
        ]
    elif len(shots) == 5:
        layouts = [
            ('login', 'Экран входа', 1.2, 4.0, 12.4, 9.6),
            ('new_chat_modal', 'Создание нового чата', 13.9, 4.0, 11.7, 9.6),
            ('chat_info', 'Информация о чате', 25.9, 4.0, 6.9, 9.6),
            ('sidebar', 'Список чатов', 1.2, 13.9, 12.4, 3.9),
            ('input_bar', 'Панель ввода сообщения', 13.9, 13.9, 18.9, 3.9),
            ('chat_window', 'Окно чата', 13.9, 13.9, 18.9, 3.9),
            ('media_message', 'Мультимедиа-сообщение', 13.9, 13.9, 18.9, 3.9),
        ]
    else:
        layouts = [
            ('login', 'Экран входа', 1.2, 4.0, 11.8, 8.8),
            ('chat_window', 'Окно чата (desktop)', 13.4, 4.0, 19.4, 4.8),
            ('sidebar', 'Список чатов', 13.4, 9.1, 6.2, 4.6),
            ('chat_info', 'Информация о чате', 19.9, 9.1, 5.8, 8.2),
            ('new_chat_modal', 'Создание нового чата', 26.0, 9.1, 6.8, 8.2),
            ('media_message', 'Мультимедиа-сообщение', 13.4, 14.0, 6.2, 3.3),
        ]

    used_paths = set()
    fallback_order = ['login', 'chat_info', 'sidebar', 'input_bar', 'chat_window', 'new_chat_modal', 'media_message']
    available = [k for k in fallback_order if mapping.get(k) is not None]

    for key, title, x, y, w, h in layouts:
        shot = mapping.get(key)
        if shot is None or shot.path in used_paths:
            for fk in available:
                cand = mapping.get(fk)
                if cand is not None and cand.path not in used_paths:
                    shot = cand
                    break
        if shot is not None and shot.path not in used_paths:
            used_paths.add(shot.path)
            add_image_card(slide, shot.path, Cm(x), Cm(y), Cm(w), Cm(h), title)

    output_path = OUT_PPT
    try:
        prs.save(str(output_path))
    except PermissionError:
        suffix = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_path = Path(f'diploma_presentation_final_14_with_ui_{suffix}.pptx')
        prs.save(str(output_path))

    print('Готово.')
    print(f'Входная презентация: {SRC_PPT}')
    print(f'Выходная презентация: {output_path}')
    print('Использованные файлы:')
    for k, v in mapping.items():
        if v:
            print(f'  {k}: {v.path.name} ({v.w}x{v.h})')


if __name__ == '__main__':
    main()
