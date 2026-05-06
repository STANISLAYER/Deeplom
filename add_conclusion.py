# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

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

def add_chapter_title(text):
    doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    run = p.add_run(text.upper())
    set_run(run, size=14, bold=True)

def add_text(text, indent=1.25, space_after=6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Cm(indent)
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    set_run(run, size=12)
    return p

def add_mixed(parts, indent=1.25, space_after=6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Cm(indent)
    p.paragraph_format.space_after = Pt(space_after)
    for text, bold, italic in parts:
        run = p.add_run(text)
        set_run(run, size=12, bold=bold, italic=italic)
    return p

# ============================================================
# ЗАКЛЮЧЕНИЕ
# ============================================================
add_chapter_title('Заключение')

add_text(
    'В рамках данной дипломной работы была спроектирована и реализована '
    'система микросервисов с синхронной и асинхронной коммуникацией '
    'для обработки онлайн-чата. Система построена на платформе Java 17 '
    'с использованием фреймворков Spring Boot 3.2 и Spring Cloud 2023.0 '
    'и включает шесть независимых микросервисов: Discovery Service, '
    'API Gateway, Auth Service, Chat Service, Message Service '
    'и Notification Service.'
)

add_text(
    'В ходе выполнения работы были решены все поставленные '
    'теоретические и практические задачи.'
)

add_text(
    'В теоретической части работы исследована эволюция архитектурных '
    'подходов от монолитных систем к микросервисной архитектуре. '
    'Проанализированы ключевые принципы микросервисного подхода: '
    'единая ответственность, слабая связанность, независимое '
    'развертывание и децентрализованное управление данными. '
    'Исследованы паттерны синхронной (REST, WebSocket/STOMP) '
    'и асинхронной (Apache Kafka) межсервисной коммуникации, '
    'их преимущества и ограничения. Изучены механизмы Service Discovery '
    'и API Gateway как ключевые элементы инфраструктуры '
    'микросервисных систем.'
)

add_text(
    'В практической части разработана архитектура системы из шести '
    'микросервисов с чётким разделением ответственности. Реализована '
    'JWT-аутентификация для безопасного доступа пользователей. '
    'Организован обмен сообщениями в реальном времени через WebSocket '
    'с использованием протокола STOMP. Реализована асинхронная '
    'обработка сообщений через Apache Kafka, обеспечивающая надёжное '
    'сохранение данных в MongoDB и параллельное создание уведомлений. '
    'Спроектирована схема базы данных с использованием PostgreSQL '
    'для реляционных данных (пользователи, чат-комнаты) и MongoDB '
    'для документоориентированного хранения сообщений. Разработано '
    'клиентское одностраничное приложение на React 18 с поддержкой '
    'мультимедийных сообщений (изображения, видео, голосовые '
    'сообщения) и адаптивного интерфейса.'
)

add_text(
    'Главным результатом работы является демонстрация гибридного '
    'подхода к межсервисной коммуникации в рамках единой системы. '
    'Синхронный канал (WebSocket) обеспечивает мгновенную доставку '
    'сообщений пользователям с минимальной задержкой, а асинхронный '
    'канал (Kafka) гарантирует надёжное сохранение данных и развязку '
    'компонентов. Такое сочетание позволяет объединить преимущества '
    'обоих подходов: пользователь получает сообщения мгновенно, '
    'а система сохраняет их надёжно и независимо от скорости '
    'синхронного канала.'
)

add_text(
    'Тестирование подтвердило корректность взаимодействия всех '
    'компонентов системы: регистрация и авторизация пользователей, '
    'создание и управление чатами, отправка и получение текстовых '
    'и мультимедийных сообщений в реальном времени, персистентное '
    'сохранение через Kafka и формирование уведомлений.'
)

add_mixed([
    ('Перспективы дальнейшего развития ', True, False),
    ('проекта включают несколько направлений. Во-первых, внедрение '
     'механизма индикации статуса пользователя (онлайн/офлайн) '
     'и отображения статуса прочтения сообщений. Во-вторых, '
     'добавление шифрования сообщений на уровне клиента (end-to-end '
     'encryption) для повышения конфиденциальности. В-третьих, '
     'реализация полноценного хранилища уведомлений с использованием '
     'базы данных вместо in-memory хранения. В-четвёртых, '
     'контейнеризация микросервисов и настройка оркестрации '
     'через Kubernetes для обеспечения автоматического '
     'масштабирования в производственной среде. В-пятых, '
     'интеграция с внешними системами уведомлений (push-уведомления, '
     'email) для информирования пользователей о новых сообщениях '
     'при отсутствии активного подключения.', False, False),
])

# ============================================================
# БИБЛИОГРАФИЯ
# ============================================================
add_chapter_title('Библиография')

bibliography = [
    'Dragoni, N. et al. Microservices: Yesterday, Today, and Tomorrow. — '
    'In: Present and Ulterior Software Engineering. — Springer, 2017. — P. 195–216.',

    'Fowler, M., Lewis, J. Microservices: a definition of this new architectural term '
    '[Электронный ресурс]. — 2014. — URL: https://martinfowler.com/articles/microservices.html '
    '(дата обращения: 15.04.2025).',

    'Newman, S. Building Microservices: Designing Fine-Grained Systems. — '
    '2nd ed. — O\'Reilly Media, 2021. — 616 p.',

    'Richardson, C. Microservices Patterns: With Examples in Java. — '
    'Manning Publications, 2018. — 520 p.',

    'Walls, C. Spring in Action. — 6th ed. — Manning Publications, 2022. — 520 p.',

    'Gutierrez, F. Pro Spring Boot 3: An Authoritative Guide to Building '
    'Microservices with Spring Boot. — 3rd ed. — Apress, 2023. — 702 p.',

    'Spilcă, L. Spring Security in Action. — 2nd ed. — Manning Publications, '
    '2024. — 560 p.',

    'Narkhede, N., Shapira, G., Palino, T. Kafka: The Definitive Guide: '
    'Real-Time Data and Stream Processing at Scale. — 2nd ed. — O\'Reilly Media, '
    '2021. — 488 p.',

    'Bejeck, W.P. Kafka Streams in Action: Real-time apps and microservices '
    'with the Kafka Streams API. — Manning Publications, 2018. — 280 p.',

    'Bradshaw, S., Brazil, E., Chodorow, K. MongoDB: The Definitive Guide. — '
    '3rd ed. — O\'Reilly Media, 2019. — 514 p.',

    'Fenton, S., Day, A. PostgreSQL 16 Administration Cookbook. — '
    'Packt Publishing, 2024. — 608 p.',

    'Banks, A., Porcello, E. Learning React: Modern Patterns for Developing '
    'React Apps. — 2nd ed. — O\'Reilly Media, 2020. — 310 p.',

    'Accomazzo, A. et al. Fullstack React: The Complete Guide to ReactJS '
    'and Friends. — Fullstack.io, 2020. — 836 p.',

    'Subramanian, V. WebSocket: Lightweight Client-Server Communications. — '
    'O\'Reilly Media, 2015. — 144 p.',

    'Carnell, J., Sánchez, I.H. Spring Microservices in Action. — '
    '2nd ed. — Manning Publications, 2021. — 446 p.',

    'Rajput, D. Hands-On Microservices with Spring Boot and Spring Cloud. — '
    'Packt Publishing, 2019. — 590 p.',

    'Nickoloff, S., Kuenzli, S. Docker in Action. — 2nd ed. — '
    'Manning Publications, 2019. — 336 p.',

    'Burns, B. Designing Distributed Systems: Patterns and Paradigms '
    'for Scalable, Reliable Services. — O\'Reilly Media, 2018. — 166 p.',

    'Kleppmann, M. Designing Data-Intensive Applications: The Big Ideas '
    'Behind Reliable, Scalable, and Maintainable Systems. — O\'Reilly Media, '
    '2017. — 616 p.',

    'Spring Boot Reference Documentation [Электронный ресурс]. — '
    'VMware, 2024. — URL: https://docs.spring.io/spring-boot/docs/current/reference/html/ '
    '(дата обращения: 20.04.2025).',

    'Apache Kafka Documentation [Электронный ресурс]. — '
    'Apache Software Foundation, 2024. — URL: https://kafka.apache.org/documentation/ '
    '(дата обращения: 22.04.2025).',

    'React Documentation [Электронный ресурс]. — '
    'Meta Platforms, 2024. — URL: https://react.dev/ '
    '(дата обращения: 25.04.2025).',

    'MongoDB Manual [Электронный ресурс]. — '
    'MongoDB Inc., 2024. — URL: https://www.mongodb.com/docs/manual/ '
    '(дата обращения: 22.04.2025).',

    'PostgreSQL Documentation [Электронный ресурс]. — '
    'The PostgreSQL Global Development Group, 2024. — '
    'URL: https://www.postgresql.org/docs/16/ '
    '(дата обращения: 20.04.2025).',

    'Docker Documentation [Электронный ресурс]. — '
    'Docker Inc., 2024. — URL: https://docs.docker.com/ '
    '(дата обращения: 25.04.2025).',
]

for i, item in enumerate(bibliography, 1):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Cm(1.25)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(f'{i}. {item}')
    set_run(run, size=12)

doc.save(path)
print('Conclusion and Bibliography added successfully!')
