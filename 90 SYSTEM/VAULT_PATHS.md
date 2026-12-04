# VAULT_PATHS

Машинно-читаемый список фактических папок и файлов Obsidian vault HIPN.

Источник: фактическая файловая система (перегенерирован 04-12-2026).

Назначение файла:
- проверка точных путей агентами;
- аудит структуры;
- предотвращение фантазирования отсутствующих файлов и папок;
- различение визуального дерева и фактических путей.

Правила использования:
- каждая строка ниже — путь относительно корня vault;
- не реконструировать структуру по памяти;
- не использовать `Vault Tree.md` для проверки точных путей, если доступен этот файл;
- для точных проверок использовать разделы `Directories` и `Markdown files`;
- не считать служебные маркеры File Tree Generator частью имён файлов;
- служебные каталоги `.git/`, `.obsidian/`, `.smart-env/`, `.copilot-index/` в список не входят;
- при любом изменении структуры (создание/переименование/удаление папок и файлов) этот файл и `Vault Tree.md` должны быть перегенерированы.

---

## Directories

```text
00 CORE
01 TOMES
01 TOMES/TOM 0
01 TOMES/TOM 1
01 TOMES/TOM 2
01 TOMES/TOM 3
01 TOMES/TOM 4
01 TOMES/TOM 5
01 TOMES/TOM 6
01 TOMES/TOM 7
01 TOMES/TOM 8
02 CONCEPTS
02 CONCEPTS/Core
02 CONCEPTS/Distortions
02 CONCEPTS/Dynamics
02 CONCEPTS/Environment
02 CONCEPTS/Mechanisms
02 CONCEPTS/Mind
02 CONCEPTS/Network
02 CONCEPTS/Practices
02 CONCEPTS/States
03 OBSERVATIONS
03 OBSERVATIONS/Cases
03 OBSERVATIONS/Experiments
03 OBSERVATIONS/Patterns
03 OBSERVATIONS/Phenomena
04 EXPERIMENTS
05 REFERENCES
06 DRAFTS
07 META
08 MEDIA
09 MODELS
10 STRUCTURES
10 STRUCTURES/Attention Dynamics
10 STRUCTURES/Environmental Layers
10 STRUCTURES/Flow Maps
10 STRUCTURES/Layers
10 STRUCTURES/Layers/Layer 1 — Physical
10 STRUCTURES/Layers/Layer 2 — Emotional
10 STRUCTURES/Layers/Layer 2 — Emotional/Practices
10 STRUCTURES/Layers/Layer 3 — Cognitive
10 STRUCTURES/Layers/Layer 3 — Cognitive/Components
10 STRUCTURES/Layers/Layer 3 — Cognitive/Distortions
10 STRUCTURES/Layers/Layer 3 — Cognitive/Practices
10 STRUCTURES/Layers/Layer 3 — Cognitive/Processes
10 STRUCTURES/Layers/Layer 3 — Cognitive/States
10 STRUCTURES/Layers/Layer 4 — Social
10 STRUCTURES/Layers/Layer 5 — Digital
10 STRUCTURES/Layers/Layer 6 — Symbolic
10 STRUCTURES/Layers/Layer 7 — Inner
10 STRUCTURES/Node Types
10 STRUCTURES/Resonance Patterns
10 STRUCTURES/Signal Types
10 STRUCTURES/Stability Models
90 SYSTEM
99 RAW SOURCES
99 RAW SOURCES/Books
99 RAW SOURCES/Zametkas
_KIMI
copilot
copilot/copilot-conversations
copilot/copilot-custom-prompts
copilot/memory
```

---

## Markdown files

```text
00 CORE/Manifest.md
00 CORE/Methodology.md
00 CORE/Ontology.md
00 CORE/Taxonomy.md
00 CORE/Terminology.md
01 TOMES/TOM 0/0.0 Вместо предисловия.md
01 TOMES/TOM 0/0.1 Что такое HIPN.md
01 TOMES/TOM 0/0.2 Почему эта система появилась.md
01 TOMES/TOM 0/0.3 Что HIPN НЕ пытается доказать.md
01 TOMES/TOM 0/0.4 Наблюдение вместо веры.md
01 TOMES/TOM 0/0.5 Почему люди чувствуют, что «что-то есть».md
01 TOMES/TOM 0/0.6 Ограничения человеческого восприятия.md
01 TOMES/TOM 0/0.7 Проблема языка при описании сознания.md
01 TOMES/TOM 1/1.0 Введение к Тому I.md
01 TOMES/TOM 1/1.1 Ощущение «волны».md
01 TOMES/TOM 1/1.10 Информационные эпидемии.md
01 TOMES/TOM 1/1.11 Мем как психический объект.md
01 TOMES/TOM 1/1.12 Ритмы общения.md
01 TOMES/TOM 1/1.13 Люди как усилители сигналов.md
01 TOMES/TOM 1/1.14 Тишина как форма передачи.md
01 TOMES/TOM 1/1.15 Почему некоторые разговоры меняют жизнь.md
01 TOMES/TOM 1/1.2 Синхронные мысли.md
01 TOMES/TOM 1/1.3 Повторяющиеся совпадения.md
01 TOMES/TOM 1/1.4 Изменение атмосферы в группе.md
01 TOMES/TOM 1/1.5 Эмоциональное заражение.md
01 TOMES/TOM 1/1.6 Ощущение чужого внимания.md
01 TOMES/TOM 1/1.7 Почему некоторые люди «давят».md
01 TOMES/TOM 1/1.8 Коллективное состояние толпы.md
01 TOMES/TOM 1/1.9 Почему интернет усиливает состояния.md
01 TOMES/TOM 2/2.1 Человек как узел.md
01 TOMES/TOM 2/2.10 Внутренние конфликты как рассинхрон.md
01 TOMES/TOM 2/2.11 Субъективное ощущение энергии.md
01 TOMES/TOM 2/2.12 Внимание как направленный импульс.md
01 TOMES/TOM 2/2.13 Психическая гигиена.md
01 TOMES/TOM 2/2.14 Состояния после взаимодействия с людьми.md
01 TOMES/TOM 2/2.15 Внутренний центр устойчивости.md
01 TOMES/TOM 2/2.2 Внутренние уровни обработки.md
01 TOMES/TOM 2/2.3 Сознание и автоматизмы.md
01 TOMES/TOM 2/2.4 Энергия внимания.md
01 TOMES/TOM 2/2.5 Эмоция как транспорт сигнала.md
01 TOMES/TOM 2/2.6 Намерение.md
01 TOMES/TOM 2/2.7 Страх как искажение маршрутизации.md
01 TOMES/TOM 2/2.8 Роль тела.md
01 TOMES/TOM 2/2.9 Роль речи.md
01 TOMES/TOM 3/3.1 Физический уровень.md
01 TOMES/TOM 3/3.2 Инстинктивный уровень.md
01 TOMES/TOM 3/3.3 Эмоциональный уровень.md
01 TOMES/TOM 3/3.4 Когнитивный уровень.md
01 TOMES/TOM 3/3.5 Социальный уровень.md
01 TOMES/TOM 3/3.6 Символьный, архетипический уровень.md
01 TOMES/TOM 3/3.7 Уровень намерения и внутреннего центра.md
01 TOMES/TOM 3/3.8 Почему «7».md
01 TOMES/TOM 3/3.9 Ограничения модели уровней.md
01 TOMES/TOM 4/4.0 Введение в сетевую модель человека.md
01 TOMES/TOM 4/4.1 Что значит быть узлом.md
01 TOMES/TOM 4/4.10 Друзья, группы и рабочие контуры.md
01 TOMES/TOM 4/4.11 Интернет как расширенная нервная система.md
01 TOMES/TOM 4/4.12 Алгоритмы как усилители сигналов.md
01 TOMES/TOM 4/4.13 Мемы как переносчики состояний.md
01 TOMES/TOM 4/4.14 Коллективное состояние.md
01 TOMES/TOM 4/4.15 Почему человек не изолирован.md
01 TOMES/TOM 4/4.2 Связи между людьми.md
01 TOMES/TOM 4/4.3 Каналы передачи состояния.md
01 TOMES/TOM 4/4.4 Как человек принимает сигналы.md
01 TOMES/TOM 4/4.5 Как человек усиливает сигналы.md
01 TOMES/TOM 4/4.6 Как человек искажает сигналы.md
01 TOMES/TOM 4/4.7 Эмоциональная маршрутизация между людьми.md
01 TOMES/TOM 4/4.8 Локальная сеть человека.md
01 TOMES/TOM 4/4.9 Семья как первая сеть.md
01 TOMES/TOM 5/5.1 Почему процессы ломаются.md
01 TOMES/TOM 5/5.2 Интервалы.md
01 TOMES/TOM 5/5.3 Потеря импульса.md
01 TOMES/TOM 5/5.4 Коллективные октавы.md
01 TOMES/TOM 5/5.5 Развитие личности как музыкальный процесс.md
01 TOMES/TOM 5/5.7 История как суперпозиция октав.md
01 TOMES/TOM 5/Без названия.md
01 TOMES/TOM 6/6.1 Самообман.md
01 TOMES/TOM 6/6.2 Паранойя связей.md
01 TOMES/TOM 6/6.3 Ложные синхронии.md
01 TOMES/TOM 6/6.4 Желание видеть скрытый смысл.md
01 TOMES/TOM 6/6.5 Информационные культы.md
01 TOMES/TOM 6/6.6 Психические вирусы.md
01 TOMES/TOM 6/6.7 Почему человек создаёт мифы.md
01 TOMES/TOM 6/6.8 Опасность «избранности».md
01 TOMES/TOM 7/7.1 Как наблюдать состояния.md
01 TOMES/TOM 7/7.2 Дневник резонансов.md
01 TOMES/TOM 7/7.3 Карта связей.md
01 TOMES/TOM 7/7.4 Наблюдение групп.md
01 TOMES/TOM 7/7.5 Ритмы дня.md
01 TOMES/TOM 7/7.6 Информационная диета.md
01 TOMES/TOM 7/7.7 Осознанность без мистификации.md
01 TOMES/TOM 7/7.8 Практика остановки автоматизма.md
01 TOMES/TOM 8/8.1 Сознание как сеть.md
01 TOMES/TOM 8/8.2 Реальность как процесс синхронизации.md
01 TOMES/TOM 8/8.3 Возможно ли коллективное мышление.md
01 TOMES/TOM 8/8.4 Может ли человечество стать единым разумом.md
01 TOMES/TOM 8/8.5 Технологии как внешняя нервная система.md
01 TOMES/TOM 8/8.6 HIPN и будущее.md
02 CONCEPTS/Core/HIPN.md
02 CONCEPTS/Core/Механичность.md
02 CONCEPTS/Core/Осознанность.md
02 CONCEPTS/Core/Паттерн.md
02 CONCEPTS/Core/Сеть.md
02 CONCEPTS/Core/Состояние.md
02 CONCEPTS/Core/Узел.md
02 CONCEPTS/Distortions/Автоматическое ретранслирование.md
02 CONCEPTS/Distortions/Зацикливание.md
02 CONCEPTS/Distortions/Иллюзия автономности.md
02 CONCEPTS/Distortions/Инерция мышления.md
02 CONCEPTS/Distortions/Информационная зависимость.md
02 CONCEPTS/Distortions/Ложный сигнал.md
02 CONCEPTS/Distortions/Навязанное состояние.md
02 CONCEPTS/Distortions/Подмена намерения.md
02 CONCEPTS/Distortions/Потеря внутреннего центра.md
02 CONCEPTS/Distortions/Расщепление внимания.md
02 CONCEPTS/Distortions/Состояние толпы.md
02 CONCEPTS/Distortions/Фоновая тревога.md
02 CONCEPTS/Distortions/Цифровая гиперстимуляция.md
02 CONCEPTS/Distortions/Эмоциональный шум.md
02 CONCEPTS/Distortions/Эхо-среда.md
02 CONCEPTS/Dynamics/Канал.md
02 CONCEPTS/Dynamics/Маршрутизация.md
02 CONCEPTS/Dynamics/Ослабление.md
02 CONCEPTS/Dynamics/Передача.md
02 CONCEPTS/Dynamics/Поток.md
02 CONCEPTS/Dynamics/Ритм.md
02 CONCEPTS/Dynamics/Сигнал.md
02 CONCEPTS/Dynamics/Усиление.md
02 CONCEPTS/Dynamics/Фильтрация.md
02 CONCEPTS/Dynamics/Шум.md
02 CONCEPTS/Environment/Алгоритмическое усиление.md
02 CONCEPTS/Environment/Информационная среда.md
02 CONCEPTS/Environment/Информационная эпидемия.md
02 CONCEPTS/Environment/Информационное заражение.md
02 CONCEPTS/Environment/Мем.md
02 CONCEPTS/Mechanisms/Внутренний шум.md
02 CONCEPTS/Mechanisms/Закрепление паттерна.md
02 CONCEPTS/Mechanisms/Захват внимания.md
02 CONCEPTS/Mechanisms/Информационное истощение.md
02 CONCEPTS/Mechanisms/Информационный резонанс.md
02 CONCEPTS/Mechanisms/Кристаллизация личности.md
02 CONCEPTS/Mechanisms/Перегрузка канала.md
02 CONCEPTS/Mechanisms/Подавление сигнала.md
02 CONCEPTS/Mechanisms/Распад фокуса.md
02 CONCEPTS/Mechanisms/Ретрансляция состояния.md
02 CONCEPTS/Mechanisms/Сборка коллективного состояния.md
02 CONCEPTS/Mechanisms/Синхронизация состояний.md
02 CONCEPTS/Mechanisms/Формирование узла.md
02 CONCEPTS/Mechanisms/Цикл усиления.md
02 CONCEPTS/Mechanisms/Эмоциональная маршрутизация.md
02 CONCEPTS/Mind/Внимание.md
02 CONCEPTS/Mind/Внутренний центр.md
02 CONCEPTS/Mind/Интерпретация.md
02 CONCEPTS/Mind/Кристаллизация.md
02 CONCEPTS/Mind/Намерение.md
02 CONCEPTS/Mind/Память.md
02 CONCEPTS/Mind/Самонаблюдение.md
02 CONCEPTS/Mind/Фокус.md
02 CONCEPTS/Network/Волна.md
02 CONCEPTS/Network/Коллективное состояние.md
02 CONCEPTS/Network/Локальная сеть.md
02 CONCEPTS/Network/Резонанс.md
02 CONCEPTS/Network/Ретрансляция.md
02 CONCEPTS/Network/Синхронность.md
02 CONCEPTS/Network/Эмоциональное заражение.md
02 CONCEPTS/Practices/Возврат внимания.md
02 CONCEPTS/Practices/Информационный детокс.md
02 CONCEPTS/Practices/Практика наблюдения.md
02 CONCEPTS/Practices/Практика тишины.md
02 CONCEPTS/Practices/Стабилизация состояния.md
02 CONCEPTS/States/Роль тела.md
03 OBSERVATIONS/Patterns/VPN-взаимодействие.md
03 OBSERVATIONS/Phenomena/Изменение состояния после общения.md
03 OBSERVATIONS/Phenomena/Интернет-перегрузка.md
03 OBSERVATIONS/Phenomena/Синхронные мысли.md
03 OBSERVATIONS/Phenomena/Эффект толпы.md
04 EXPERIMENTS/EXPERIMENTS.md
05 REFERENCES/OSI.md
05 REFERENCES/Гурджиев.md
05 REFERENCES/Даосские практики.md
05 REFERENCES/ДЭИР.md
05 REFERENCES/Кибернетика.md
05 REFERENCES/Меметика.md
05 REFERENCES/Нейропсихология.md
05 REFERENCES/Сетевые модели.md
05 REFERENCES/Теория поля.md
05 REFERENCES/Теория систем.md
05 REFERENCES/Чакры.md
05 REFERENCES/Юнгианство.md
06 DRAFTS/DRAFTS.md
07 META/META.md
08 MEDIA/MEDIA.md
09 MODELS/Модель внутреннего центра.md
09 MODELS/Модель информационного заражения.md
09 MODELS/Модель коллективного резонанса.md
09 MODELS/Модель локальной сети.md
09 MODELS/Модель осознанности.md
09 MODELS/Модель потери внимания.md
09 MODELS/Модель распространения состояния.md
09 MODELS/Модель уровней сигнала.md
09 MODELS/Модель фильтрации восприятия.md
09 MODELS/Модель человеческого узла.md
10 STRUCTURES/Layers/Layer 1 — Physical/Layer 1 — Physical.md
10 STRUCTURES/Layers/Layer 1 — Physical/Биохимия.md
10 STRUCTURES/Layers/Layer 1 — Physical/Нервная система.md
10 STRUCTURES/Layers/Layer 1 — Physical/Ритм (Layer 1).md
10 STRUCTURES/Layers/Layer 1 — Physical/Сон.md
10 STRUCTURES/Layers/Layer 1 — Physical/Тело.md
10 STRUCTURES/Layers/Layer 1 — Physical/Усталость.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Layer 2 — Emotional.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Practices/Восстановление границ.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Practices/Восстановление через тишину.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Practices/Эмоциональная стабилизация.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Practices/Эмоциональное наблюдение.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Practices/Эмоциональное отсоединение.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Коллективное эмоциональное поле.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональная зависимость.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональная маршрутизация (Layer 2).md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональная память.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональная синхронизация.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональная утечка.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональное восстановление.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональное заражение (Layer 2).md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональное истощение.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональное подавление.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональное усиление.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональное эхо.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональные контракты.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональные якоря.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональный иммунитет.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональный резонанс.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональный сигнал.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональный уровень.md
10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональный шум (Layer 2).md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Components/Внутренний диалог.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Components/Когнитивная карта.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Components/Когнитивные фильтры.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Components/Логическая сборка.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Components/Ментальная модель.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Components/Нарратив.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Components/Рабочая память.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Components/Распознавание паттернов.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Components/Система убеждений.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Distortions/Информационный паралич.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Distortions/Когнитивное сужение.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Distortions/Ложная интерпретация.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Distortions/Нарративная ловушка.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Distortions/Подмена смысла.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Distortions/Подтверждающее искажение.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Distortions/Рекурсивное мышление.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Distortions/Смысловое застревание.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Layer 3 — Cognitive.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Practices/Деконструкция нарратива.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Practices/Когнитивная разгрузка.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Practices/Ментальная тишина.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Practices/Наблюдение мыслей.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Practices/Пересборка интерпретации.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Practices/Проверка реальности.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Practices/Разрыв мыслительного цикла.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Practices/Тренировка различения.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Processes/Выбор интерпретации.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Processes/Когнитивная обработка.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Processes/Обновление картины мира.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Processes/Предиктивное мышление.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Processes/Принятие решений.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Processes/Сборка объяснения.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Processes/Сравнение сигналов.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/Processes/Формирование смысла.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Внутренний конфликт.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Гиперфокус.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Когнитивная перегрузка.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Когнитивная тишина.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Ментальная усталость.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Ментальная фрагментация.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Смысловая неопределённость.md
10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Ясность.md
90 SYSTEM/AGENTS.md
90 SYSTEM/GLOSSARY.md
90 SYSTEM/HIPN_LAYER_MAP.md
90 SYSTEM/INDEX.md
90 SYSTEM/LINKING_RULES.md
90 SYSTEM/LOG.md
90 SYSTEM/Vault Tree.md
90 SYSTEM/VAULT_PATHS.md
_KIMI/AUDIT.md
_KIMI/CONTEXT.md
_KIMI/MAP.md
_KIMI/RULES.md
copilot/copilot-conversations/HIPN_Control_Audit_Instructions@20260511_162803.md
copilot/copilot-conversations/HIPN_Control_Audit_Protocol@20260511_150333.md
copilot/copilot-conversations/HIPN_Ontology_Graph_Analysis@20260511_010857.md
copilot/copilot-conversations/Онтологический_аудит_HIPN@20260511_081702.md
copilot/copilot-conversations/Онтология_HIPN_в_Obsidian@20260511_050442.md
copilot/copilot-conversations/Онтология_HIPN_в_Obsidian@20260511_074916.md
copilot/copilot-conversations/Ошибка_соединения_в_чате@20260509_085254.md
copilot/copilot-conversations/привет@20260509_084732.md
copilot/copilot-conversations/привет@20260511_004009.md
copilot/copilot-conversations/привет@20260511_004633.md
copilot/copilot-conversations/Приветствие_и_начало_общения@20260511_005312.md
copilot/copilot-conversations/Проверка_доступа_к_хранилищу@20260511_153238.md
copilot/copilot-conversations/Развитие_проекта_HIPN@20260511_160227.md
copilot/copilot-conversations/Структура_проекта_в_виде_дерева@20260511_114300.md
copilot/copilot-conversations/Ты_—_Ontology_Architect_для_проекта_HIPN_(Human_IP_Network)@20260511_001637.md
copilot/copilot-conversations/Финальный отчет архитектора.md
copilot/copilot-custom-prompts/Clip Web Page.md
copilot/copilot-custom-prompts/Clip YouTube Transcript.md
copilot/copilot-custom-prompts/Emojify.md
copilot/copilot-custom-prompts/Explain like I am 5.md
copilot/copilot-custom-prompts/Fix grammar and spelling.md
copilot/copilot-custom-prompts/Generate glossary.md
copilot/copilot-custom-prompts/Generate table of contents.md
copilot/copilot-custom-prompts/HIPN Control Auditor.md
copilot/copilot-custom-prompts/HIPN Creator.md
copilot/copilot-custom-prompts/HIPN Ontology Architect.md
copilot/copilot-custom-prompts/Make longer.md
copilot/copilot-custom-prompts/Make shorter.md
copilot/copilot-custom-prompts/Remove URLs.md
copilot/copilot-custom-prompts/Rewrite as tweet thread.md
copilot/copilot-custom-prompts/Rewrite as tweet.md
copilot/copilot-custom-prompts/Simplify.md
copilot/copilot-custom-prompts/Summarize.md
copilot/copilot-custom-prompts/Translate to Chinese.md
copilot/Copilot-Indexed-Files-11.05.2026.md
copilot/memory/Recent Conversations.md
README.md
Главная карта.md
```

---

## Non-markdown files

```text
.gitignore
```

---

## Notes

```text
Файл Linking Rules.md отсутствует в актуальной структуре.

Канонический файл правил ссылок:
90 SYSTEM/LINKING_RULES.md

Визуальное дерево:
90 SYSTEM/Vault Tree.md

Машинно-читаемый список путей:
90 SYSTEM/VAULT_PATHS.md

Рабочая зона Kimi-агента (не канон HIPN):
_KIMI/

История версий файла:
- до 04-12-2026 файл был устаревшим: содержал старые имена глав TOM 3/TOM 4,
  не включал README.md, 90 SYSTEM/HIPN_LAYER_MAP.md, 99 RAW SOURCES/, _KIMI/
  и часть файлов copilot/;
- 04-12-2026 перегенерирован из фактической файловой системы.
```
