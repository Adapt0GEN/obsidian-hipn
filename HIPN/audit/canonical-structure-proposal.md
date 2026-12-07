# Предложение канонической структуры HIPN

Дата: 07.12.2026  
Статус: **только предложение; файлы не перемещены и не переименованы.**

## 1. Основание

За основу взята исходная нумерованная схема, восстановленная по `audit_hipn_integrity.py`: `00 CORE`, `01 TOMES`, `02 CONCEPTS`, `03 OBSERVATIONS`, `04 EXPERIMENTS`, `05 REFERENCES`, `07 META`, `09 MODELS`, `10 STRUCTURES`, `90 SYSTEM`. Для черновиков добавлен ранее упоминавшийся в текстах `06 DRAFTS`.

Схема приведена к действующей трилогии, а не к прежним TOM 0–8. Старые версии из `stageA` не объединяются с активными текстами и не перезаписывают их.

## 2. Предлагаемое дерево

```text
README.md                         — будущий единый публичный вход
00 CORE/                          — пять базовых документов модели
01 TOMES/Трилогия/
  Трилогия HIPN.md                — вход и композиция трилогии
  Том 1 — Узел/                   — 12 глав и синопсис
  Том 2 — Сеть/                   — 13 глав и синопсис
  Том 3 — Практика/               — 14 глав, синопсис и литературный дневник
02 CONCEPTS/                      — 87 карточек понятий
  Core/ Distortions/ Dynamics/ Environment/ Mechanisms/
  Mind/ Network/ Practices/ States/
03 OBSERVATIONS/
  OBSERVATIONS.md                 — вход в банк наблюдений
  Phenomena/                      — 13 наблюдаемых явлений
  Patterns/                       — VPN-взаимодействие
04 EXPERIMENTS/                   — семь протоколов, форма и журнал
05 REFERENCES/                    — будущие проверенные справочные материалы
06 DRAFTS/                        — план и исходные версии stageA; не публикуются
07 META/                          — метаданные проекта; сейчас рабочая айдентика
09 MODELS/                        — зарезервировано для отдельных интегративных моделей
10 STRUCTURES/                    — каноническая карта уровней
90 SYSTEM/
  audit/                          — отчёты и проверки
  logs/                           — журналы выполнения
  tools/                          — проверочные и миграционные скрипты
```

`05 REFERENCES` и `09 MODELS` сохранены как канонические категории, хотя в текущем активном наборе для них нет отдельных файлов. Старые материалы `stageA/05 REFERENCES` автоматически в публичные источники не переносятся: сначала им нужна отдельная проверка.

## 3. Правила канона

1. Один активный документ имеет один канонический путь; старые версии живут только в `06 DRAFTS` или архиве.
2. `00 CORE` содержит только манифест, методологию, терминологию, таксономию и онтологию.
3. `02 CONCEPTS` описывает понятия; наблюдаемые эпизоды и паттерны находятся в `03 OBSERVATIONS`.
4. `VPN-взаимодействие` возвращается в `03 OBSERVATIONS/Patterns`, поэтому в `02 CONCEPTS` остаётся 87 карточек вместо текущих 88 в объединённом скане.
5. `HIPN_LAYER_MAP` относится к `10 STRUCTURES`, а не дублирует базовые определения из `00 CORE`.
6. Синопсис хранится рядом с главами своего тома; план первого тома остаётся редакторским документом.
7. `Дневник узла` предлагается включить в Том 3 как литературное приложение, не изменяя нумерацию 14 глав.
8. Публичность определяется не только папкой: перед релизом будет отдельный список допущенных к публикации файлов.
9. После миграции запрещено создавать параллельные `concepts`, `tom1`, `obs`, `exp`, `stageA`, `design`, `system` и `audit` в корне.

## 4. Полнота карты

- Учтено существующих файлов: **225**.
- Файлов без назначения: **0**.
- Коллизий целевых путей: **0**.
- Кандидатов в публичный релиз: **161**.
- Редакторских и служебных файлов: **64**.

Машиночитаемая карта: `audit/canonical-path-map.json`. После утверждённой миграции она сама будет находиться в `90 SYSTEM/audit/canonical-path-map.json`.

## 5. Будущие файлы, которых пока нет

| Будущий путь | Назначение |
|---|---|
| `README.md` | Единый публичный вход и маршруты чтения |
| `07 META/PUBLIC_SCOPE.md` | Явный список файлов публичного релиза |
| `07 META/CHANGELOG.md` | Версии и изменения публичной редакции |
| `05 REFERENCES/` | Проверенные внешние источники и справочные карточки |

Эти записи не входят в число существующих файлов и не являются операциями перемещения.

## 6. Полная таблица перемещений

Ниже перечислен каждый существующий файл. Порядок строк определяет будущее дерево; выполнять перемещение можно только после утверждения всей карты.


### 00 CORE

| Текущий путь | Канонический путь |
|---|---|
| `Manifest.md` | `00 CORE/Manifest.md` |
| `Methodology.md` | `00 CORE/Methodology.md` |
| `Ontology.md` | `00 CORE/Ontology.md` |
| `Taxonomy.md` | `00 CORE/Taxonomy.md` |
| `Terminology.md` | `00 CORE/Terminology.md` |

### 01 TOMES

| Текущий путь | Канонический путь |
|---|---|
| `tom1/Глава 01. Уже в сети.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 01. Уже в сети.md` |
| `tom1/Глава 02. Ты это замечал.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 02. Ты это замечал.md` |
| `tom1/Глава 03. Узел.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 03. Узел.md` |
| `tom1/Глава 04. Внимание.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 04. Внимание.md` |
| `tom1/Глава 05. Состояние.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 05. Состояние.md` |
| `tom1/Глава 06. Механичность.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 06. Механичность.md` |
| `tom1/Глава 07. Намерение и внутренний центр.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 07. Намерение и внутренний центр.md` |
| `tom1/Глава 08. Уровни I. Тело и инстинкт.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 08. Уровни I. Тело и инстинкт.md` |
| `tom1/Глава 09. Уровни II. Эмоция и мысль.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 09. Уровни II. Эмоция и мысль.md` |
| `tom1/Глава 10. Уровни III. Группа и миф.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 10. Уровни III. Группа и миф.md` |
| `tom1/Глава 11. Уровень 7. Приложение, ради которого стек.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 11. Уровень 7. Приложение, ради которого стек.md` |
| `tom1/Глава 12. Сборка и выход в эфир.md` | `01 TOMES/Трилогия/Том 1 — Узел/Глава 12. Сборка и выход в эфир.md` |
| `Трилогия HIPN — синопсис Тома 1 «Узел».md` | `01 TOMES/Трилогия/Том 1 — Узел/Трилогия HIPN — синопсис Тома 1 «Узел».md` |
| `tom2/Глава 01. Не только ты.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 01. Не только ты.md` |
| `tom2/Глава 02. Канал.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 02. Канал.md` |
| `tom2/Глава 03. Локальная сеть.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 03. Локальная сеть.md` |
| `tom2/Глава 04. Эмоциональная маршрутизация.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 04. Эмоциональная маршрутизация.md` |
| `tom2/Глава 05. Волна.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 05. Волна.md` |
| `tom2/Глава 06. Резонанс.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 06. Резонанс.md` |
| `tom2/Глава 07. Синхронность.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 07. Синхронность.md` |
| `tom2/Глава 08. Коллективное состояние.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 08. Коллективное состояние.md` |
| `tom2/Глава 09. Среда.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 09. Среда.md` |
| `tom2/Глава 10. Мем.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 10. Мем.md` |
| `tom2/Глава 11. Алгоритмическое усиление.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 11. Алгоритмическое усиление.md` |
| `tom2/Глава 12. Искажения сети.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 12. Искажения сети.md` |
| `tom2/Глава 13. Приёмник, ретранслятор, источник.md` | `01 TOMES/Трилогия/Том 2 — Сеть/Глава 13. Приёмник, ретранслятор, источник.md` |
| `Трилогия HIPN — синопсис Тома 2 «Сеть».md` | `01 TOMES/Трилогия/Том 2 — Сеть/Трилогия HIPN — синопсис Тома 2 «Сеть».md` |
| `tom3/Глава 01. Узел, который увидел трафик.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 01. Узел, который увидел трафик.md` |
| `tom3/Глава 02. Наблюдение без самокопания.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 02. Наблюдение без самокопания.md` |
| `tom3/Глава 03. Ошибки наблюдателя.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 03. Ошибки наблюдателя.md` |
| `tom3/Глава 04. Дневник узла.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 04. Дневник узла.md` |
| `tom3/Глава 05. Э1. Вход в чат.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 05. Э1. Вход в чат.md` |
| `tom3/Глава 06. Э2. Сутки без ретрансляции.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 06. Э2. Сутки без ретрансляции.md` |
| `tom3/Глава 07. Э3. Десять минут тишины.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 07. Э3. Десять минут тишины.md` |
| `tom3/Глава 08. Э4. Лента под наблюдением.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 08. Э4. Лента под наблюдением.md` |
| `tom3/Глава 09. Э5. Эхо в разговоре.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 09. Э5. Эхо в разговоре.md` |
| `tom3/Глава 10. Э6. Источник волны.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 10. Э6. Источник волны.md` |
| `tom3/Глава 11. Э7. Пауза перед отправкой.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 11. Э7. Пауза перед отправкой.md` |
| `tom3/Глава 12. Ловушки пути.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 12. Ловушки пути.md` |
| `tom3/Глава 13. Как практика ломается.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 13. Как практика ломается.md` |
| `tom3/Глава 14. Горизонт. Кристаллизация.md` | `01 TOMES/Трилогия/Том 3 — Практика/Глава 14. Горизонт. Кристаллизация.md` |
| `Дневник узла.md` | `01 TOMES/Трилогия/Том 3 — Практика/Дневник узла.md` |
| `Трилогия HIPN — синопсис Тома 3 «Практика».md` | `01 TOMES/Трилогия/Том 3 — Практика/Трилогия HIPN — синопсис Тома 3 «Практика».md` |
| `Трилогия HIPN.md` | `01 TOMES/Трилогия/Трилогия HIPN.md` |

### 02 CONCEPTS

| Текущий путь | Канонический путь |
|---|---|
| `concepts/key-terms/Core/HIPN.md` | `02 CONCEPTS/Core/HIPN.md` |
| `concepts/core12/Core/Механичность.md` | `02 CONCEPTS/Core/Механичность.md` |
| `concepts/key-terms/Core/Осознанность.md` | `02 CONCEPTS/Core/Осознанность.md` |
| `concepts/foundations/Роль тела.md` | `02 CONCEPTS/Core/Роль тела.md` |
| `concepts/foundations/Сеть.md` | `02 CONCEPTS/Core/Сеть.md` |
| `concepts/foundations/Сознание.md` | `02 CONCEPTS/Core/Сознание.md` |
| `concepts/core12/Core/Состояние.md` | `02 CONCEPTS/Core/Состояние.md` |
| `concepts/core12/Core/Узел.md` | `02 CONCEPTS/Core/Узел.md` |
| `concepts/distortions/Автоматическое ретранслирование.md` | `02 CONCEPTS/Distortions/Автоматическое ретранслирование.md` |
| `concepts/distortions/Зацикливание.md` | `02 CONCEPTS/Distortions/Зацикливание.md` |
| `concepts/distortions/Иллюзия автономности.md` | `02 CONCEPTS/Distortions/Иллюзия автономности.md` |
| `concepts/distortions/Инерция мышления.md` | `02 CONCEPTS/Distortions/Инерция мышления.md` |
| `concepts/distortions/Информационная зависимость.md` | `02 CONCEPTS/Distortions/Информационная зависимость.md` |
| `concepts/distortions/Информационное заражение.md` | `02 CONCEPTS/Distortions/Информационное заражение.md` |
| `concepts/distortions/Искажение.md` | `02 CONCEPTS/Distortions/Искажение.md` |
| `concepts/distortions/Когнитивные искажения.md` | `02 CONCEPTS/Distortions/Когнитивные искажения.md` |
| `concepts/distortions/Ложный сигнал.md` | `02 CONCEPTS/Distortions/Ложный сигнал.md` |
| `concepts/distortions/Навязанное состояние.md` | `02 CONCEPTS/Distortions/Навязанное состояние.md` |
| `concepts/distortions/Подмена намерения.md` | `02 CONCEPTS/Distortions/Подмена намерения.md` |
| `concepts/distortions/Потеря внутреннего центра.md` | `02 CONCEPTS/Distortions/Потеря внутреннего центра.md` |
| `concepts/distortions/Расщепление внимания.md` | `02 CONCEPTS/Distortions/Расщепление внимания.md` |
| `concepts/distortions/Состояние толпы.md` | `02 CONCEPTS/Distortions/Состояние толпы.md` |
| `concepts/distortions/Фоновая тревога.md` | `02 CONCEPTS/Distortions/Фоновая тревога.md` |
| `concepts/distortions/Цифровая гиперстимуляция.md` | `02 CONCEPTS/Distortions/Цифровая гиперстимуляция.md` |
| `concepts/distortions/Эмоциональный шум.md` | `02 CONCEPTS/Distortions/Эмоциональный шум.md` |
| `concepts/distortions/Эхо-среда.md` | `02 CONCEPTS/Distortions/Эхо-среда.md` |
| `concepts/foundations/Информация.md` | `02 CONCEPTS/Dynamics/Информация.md` |
| `concepts/dynamics/Dynamics/Канал.md` | `02 CONCEPTS/Dynamics/Канал.md` |
| `concepts/dynamics/Dynamics/Маршрутизация.md` | `02 CONCEPTS/Dynamics/Маршрутизация.md` |
| `concepts/dynamics/Dynamics/Ослабление.md` | `02 CONCEPTS/Dynamics/Ослабление.md` |
| `concepts/foundations/Паттерн.md` | `02 CONCEPTS/Dynamics/Паттерн.md` |
| `concepts/dynamics/Dynamics/Передача.md` | `02 CONCEPTS/Dynamics/Передача.md` |
| `concepts/dynamics/Dynamics/Поток.md` | `02 CONCEPTS/Dynamics/Поток.md` |
| `concepts/dynamics/Dynamics/Ритм.md` | `02 CONCEPTS/Dynamics/Ритм.md` |
| `concepts/dynamics/Dynamics/Сигнал.md` | `02 CONCEPTS/Dynamics/Сигнал.md` |
| `concepts/dynamics/Dynamics/Усиление.md` | `02 CONCEPTS/Dynamics/Усиление.md` |
| `concepts/dynamics/Dynamics/Фильтрация.md` | `02 CONCEPTS/Dynamics/Фильтрация.md` |
| `concepts/dynamics/Dynamics/Шум.md` | `02 CONCEPTS/Dynamics/Шум.md` |
| `concepts/key-terms/Environment/Алгоритмическое усиление.md` | `02 CONCEPTS/Environment/Алгоритмическое усиление.md` |
| `concepts/key-terms/Environment/Информационная среда.md` | `02 CONCEPTS/Environment/Информационная среда.md` |
| `concepts/key-terms/Environment/Информационная эпидемия.md` | `02 CONCEPTS/Environment/Информационная эпидемия.md` |
| `concepts/key-terms/Environment/Мем.md` | `02 CONCEPTS/Environment/Мем.md` |
| `concepts/mechanisms/Внутренний шум.md` | `02 CONCEPTS/Mechanisms/Внутренний шум.md` |
| `concepts/mechanisms/Закрепление паттерна.md` | `02 CONCEPTS/Mechanisms/Закрепление паттерна.md` |
| `concepts/core12/Mechanisms/Захват внимания.md` | `02 CONCEPTS/Mechanisms/Захват внимания.md` |
| `concepts/mechanisms/Информационное истощение.md` | `02 CONCEPTS/Mechanisms/Информационное истощение.md` |
| `concepts/mechanisms/Информационный резонанс.md` | `02 CONCEPTS/Mechanisms/Информационный резонанс.md` |
| `concepts/mechanisms/Кристаллизация личности.md` | `02 CONCEPTS/Mechanisms/Кристаллизация личности.md` |
| `concepts/mechanisms/Перегрузка канала.md` | `02 CONCEPTS/Mechanisms/Перегрузка канала.md` |
| `concepts/mechanisms/Подавление сигнала.md` | `02 CONCEPTS/Mechanisms/Подавление сигнала.md` |
| `concepts/mechanisms/Распад фокуса.md` | `02 CONCEPTS/Mechanisms/Распад фокуса.md` |
| `concepts/mechanisms/Ретрансляция состояния.md` | `02 CONCEPTS/Mechanisms/Ретрансляция состояния.md` |
| `concepts/mechanisms/Сборка коллективного состояния.md` | `02 CONCEPTS/Mechanisms/Сборка коллективного состояния.md` |
| `concepts/mechanisms/Синхронизация состояний.md` | `02 CONCEPTS/Mechanisms/Синхронизация состояний.md` |
| `concepts/mechanisms/Формирование узла.md` | `02 CONCEPTS/Mechanisms/Формирование узла.md` |
| `concepts/mechanisms/Цикл усиления.md` | `02 CONCEPTS/Mechanisms/Цикл усиления.md` |
| `concepts/core12/Mechanisms/Эмоциональная маршрутизация.md` | `02 CONCEPTS/Mechanisms/Эмоциональная маршрутизация.md` |
| `concepts/mind/Автоматизм.md` | `02 CONCEPTS/Mind/Автоматизм.md` |
| `concepts/core12/Mind/Внимание.md` | `02 CONCEPTS/Mind/Внимание.md` |
| `concepts/core12/Mind/Внутренний центр.md` | `02 CONCEPTS/Mind/Внутренний центр.md` |
| `concepts/mind/Интерпретация.md` | `02 CONCEPTS/Mind/Интерпретация.md` |
| `concepts/mind/Интуиция.md` | `02 CONCEPTS/Mind/Интуиция.md` |
| `concepts/mind/Картина мира.md` | `02 CONCEPTS/Mind/Картина мира.md` |
| `concepts/key-terms/Mind/Кристаллизация.md` | `02 CONCEPTS/Mind/Кристаллизация.md` |
| `concepts/mind/Мышление.md` | `02 CONCEPTS/Mind/Мышление.md` |
| `concepts/core12/Mind/Намерение.md` | `02 CONCEPTS/Mind/Намерение.md` |
| `concepts/mind/Память.md` | `02 CONCEPTS/Mind/Память.md` |
| `concepts/mind/Речь.md` | `02 CONCEPTS/Mind/Речь.md` |
| `concepts/key-terms/Mind/Самонаблюдение.md` | `02 CONCEPTS/Mind/Самонаблюдение.md` |
| `concepts/mind/Субъективное восприятие.md` | `02 CONCEPTS/Mind/Субъективное восприятие.md` |
| `concepts/mind/Фокус.md` | `02 CONCEPTS/Mind/Фокус.md` |
| `concepts/mind/Эмоция.md` | `02 CONCEPTS/Mind/Эмоция.md` |
| `concepts/mind/Эмпатия.md` | `02 CONCEPTS/Mind/Эмпатия.md` |
| `concepts/core12/Network/Волна.md` | `02 CONCEPTS/Network/Волна.md` |
| `concepts/key-terms/Network/Коллективное состояние.md` | `02 CONCEPTS/Network/Коллективное состояние.md` |
| `concepts/core12/Network/Локальная сеть.md` | `02 CONCEPTS/Network/Локальная сеть.md` |
| `concepts/core12/Network/Резонанс.md` | `02 CONCEPTS/Network/Резонанс.md` |
| `concepts/dynamics/Network/Ретрансляция.md` | `02 CONCEPTS/Network/Ретрансляция.md` |
| `concepts/core12/Network/Синхронность.md` | `02 CONCEPTS/Network/Синхронность.md` |
| `concepts/key-terms/Network/Эмоциональное заражение.md` | `02 CONCEPTS/Network/Эмоциональное заражение.md` |
| `concepts/states-practices/Возврат внимания.md` | `02 CONCEPTS/Practices/Возврат внимания.md` |
| `concepts/states-practices/Информационный детокс.md` | `02 CONCEPTS/Practices/Информационный детокс.md` |
| `concepts/states-practices/Практика наблюдения.md` | `02 CONCEPTS/Practices/Практика наблюдения.md` |
| `concepts/states-practices/Практика тишины.md` | `02 CONCEPTS/Practices/Практика тишины.md` |
| `concepts/states-practices/Стабилизация состояния.md` | `02 CONCEPTS/Practices/Стабилизация состояния.md` |
| `concepts/states-practices/Страх.md` | `02 CONCEPTS/States/Страх.md` |
| `concepts/states-practices/Тишина.md` | `02 CONCEPTS/States/Тишина.md` |

### 03 OBSERVATIONS

| Текущий путь | Канонический путь |
|---|---|
| `obs/OBSERVATIONS.md` | `03 OBSERVATIONS/OBSERVATIONS.md` |
| `concepts/key-terms/Patterns/VPN-взаимодействие.md` | `03 OBSERVATIONS/Patterns/VPN-взаимодействие.md` |
| `obs/Автоматическая тяга к телефону.md` | `03 OBSERVATIONS/Phenomena/Автоматическая тяга к телефону.md` |
| `obs/Атмосфера коллектива.md` | `03 OBSERVATIONS/Phenomena/Атмосфера коллектива.md` |
| `obs/Волна повестки без источника.md` | `03 OBSERVATIONS/Phenomena/Волна повестки без источника.md` |
| `obs/Заражение злостью в комментариях.md` | `03 OBSERVATIONS/Phenomena/Заражение злостью в комментариях.md` |
| `obs/Значимые совпадения.md` | `03 OBSERVATIONS/Phenomena/Значимые совпадения.md` |
| `obs/Мем как упаковка состояния.md` | `03 OBSERVATIONS/Phenomena/Мем как упаковка состояния.md` |
| `obs/Непривычность тишины.md` | `03 OBSERVATIONS/Phenomena/Непривычность тишины.md` |
| `obs/Огрубление мыслей после ленты.md` | `03 OBSERVATIONS/Phenomena/Огрубление мыслей после ленты.md` |
| `obs/Пересылка без проверки.md` | `03 OBSERVATIONS/Phenomena/Пересылка без проверки.md` |
| `obs/Потеря времени в ленте.md` | `03 OBSERVATIONS/Phenomena/Потеря времени в ленте.md` |
| `obs/Сдвиг состояния при входе в чат.md` | `03 OBSERVATIONS/Phenomena/Сдвиг состояния при входе в чат.md` |
| `obs/Фоновая тревога после новости.md` | `03 OBSERVATIONS/Phenomena/Фоновая тревога после новости.md` |
| `obs/Чужая мысль как своя.md` | `03 OBSERVATIONS/Phenomena/Чужая мысль как своя.md` |

### 04 EXPERIMENTS

| Текущий путь | Канонический путь |
|---|---|
| `exp/Дневник узла — форма.md` | `04 EXPERIMENTS/Дневник узла — форма.md` |
| `exp/Журнал результатов экспериментов.md` | `04 EXPERIMENTS/Журнал результатов экспериментов.md` |
| `exp/Э1. Вход в чат — рабочая карточка.md` | `04 EXPERIMENTS/Э1. Вход в чат — рабочая карточка.md` |
| `exp/Э2. Сутки без ретрансляции — рабочая карточка.md` | `04 EXPERIMENTS/Э2. Сутки без ретрансляции — рабочая карточка.md` |
| `exp/Э3. Десять минут тишины — рабочая карточка.md` | `04 EXPERIMENTS/Э3. Десять минут тишины — рабочая карточка.md` |
| `exp/Э4. Лента под наблюдением — рабочая карточка.md` | `04 EXPERIMENTS/Э4. Лента под наблюдением — рабочая карточка.md` |
| `exp/Э5. Эхо в разговоре — рабочая карточка.md` | `04 EXPERIMENTS/Э5. Эхо в разговоре — рабочая карточка.md` |
| `exp/Э6. Источник волны — рабочая карточка.md` | `04 EXPERIMENTS/Э6. Источник волны — рабочая карточка.md` |
| `exp/Э7. Пауза перед отправкой — рабочая карточка.md` | `04 EXPERIMENTS/Э7. Пауза перед отправкой — рабочая карточка.md` |

### 06 DRAFTS

| Текущий путь | Канонический путь |
|---|---|
| `stageA/02 CONCEPTS/Core/Сознание.md` | `06 DRAFTS/stageA/02 CONCEPTS/Core/Сознание.md` |
| `stageA/02 CONCEPTS/Distortions/Искажение.md` | `06 DRAFTS/stageA/02 CONCEPTS/Distortions/Искажение.md` |
| `stageA/02 CONCEPTS/Distortions/Когнитивные искажения.md` | `06 DRAFTS/stageA/02 CONCEPTS/Distortions/Когнитивные искажения.md` |
| `stageA/02 CONCEPTS/Dynamics/Информация.md` | `06 DRAFTS/stageA/02 CONCEPTS/Dynamics/Информация.md` |
| `stageA/02 CONCEPTS/Environment/Информационное заражение.md` | `06 DRAFTS/stageA/02 CONCEPTS/Environment/Информационное заражение.md` |
| `stageA/02 CONCEPTS/Mind/Автоматизм.md` | `06 DRAFTS/stageA/02 CONCEPTS/Mind/Автоматизм.md` |
| `stageA/02 CONCEPTS/Mind/Интуиция.md` | `06 DRAFTS/stageA/02 CONCEPTS/Mind/Интуиция.md` |
| `stageA/02 CONCEPTS/Mind/Картина мира.md` | `06 DRAFTS/stageA/02 CONCEPTS/Mind/Картина мира.md` |
| `stageA/02 CONCEPTS/Mind/Мышление.md` | `06 DRAFTS/stageA/02 CONCEPTS/Mind/Мышление.md` |
| `stageA/02 CONCEPTS/Mind/Речь.md` | `06 DRAFTS/stageA/02 CONCEPTS/Mind/Речь.md` |
| `stageA/02 CONCEPTS/Mind/Субъективное восприятие.md` | `06 DRAFTS/stageA/02 CONCEPTS/Mind/Субъективное восприятие.md` |
| `stageA/02 CONCEPTS/Mind/Эмоция.md` | `06 DRAFTS/stageA/02 CONCEPTS/Mind/Эмоция.md` |
| `stageA/02 CONCEPTS/Mind/Эмпатия.md` | `06 DRAFTS/stageA/02 CONCEPTS/Mind/Эмпатия.md` |
| `stageA/02 CONCEPTS/States/Страх.md` | `06 DRAFTS/stageA/02 CONCEPTS/States/Страх.md` |
| `stageA/02 CONCEPTS/States/Тишина.md` | `06 DRAFTS/stageA/02 CONCEPTS/States/Тишина.md` |
| `stageA/05 REFERENCES/OSI.md` | `06 DRAFTS/stageA/05 REFERENCES/OSI.md` |
| `stageA/05 REFERENCES/Гурджиев.md` | `06 DRAFTS/stageA/05 REFERENCES/Гурджиев.md` |
| `stageA/05 REFERENCES/Даосские практики.md` | `06 DRAFTS/stageA/05 REFERENCES/Даосские практики.md` |
| `stageA/05 REFERENCES/ДЭИР.md` | `06 DRAFTS/stageA/05 REFERENCES/ДЭИР.md` |
| `stageA/05 REFERENCES/Кибернетика.md` | `06 DRAFTS/stageA/05 REFERENCES/Кибернетика.md` |
| `stageA/05 REFERENCES/Меметика.md` | `06 DRAFTS/stageA/05 REFERENCES/Меметика.md` |
| `stageA/05 REFERENCES/Нейропсихология.md` | `06 DRAFTS/stageA/05 REFERENCES/Нейропсихология.md` |
| `stageA/05 REFERENCES/Сетевые модели.md` | `06 DRAFTS/stageA/05 REFERENCES/Сетевые модели.md` |
| `stageA/05 REFERENCES/Теория поля.md` | `06 DRAFTS/stageA/05 REFERENCES/Теория поля.md` |
| `stageA/05 REFERENCES/Теория систем.md` | `06 DRAFTS/stageA/05 REFERENCES/Теория систем.md` |
| `stageA/05 REFERENCES/Чакры.md` | `06 DRAFTS/stageA/05 REFERENCES/Чакры.md` |
| `stageA/05 REFERENCES/Юнгианство.md` | `06 DRAFTS/stageA/05 REFERENCES/Юнгианство.md` |
| `stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/Components/Система убеждений.md` | `06 DRAFTS/stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/Components/Система убеждений.md` |
| `stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Внутренний конфликт.md` | `06 DRAFTS/stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Внутренний конфликт.md` |
| `stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Гиперфокус.md` | `06 DRAFTS/stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Гиперфокус.md` |
| `stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Когнитивная перегрузка.md` | `06 DRAFTS/stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Когнитивная перегрузка.md` |
| `stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Когнитивная тишина.md` | `06 DRAFTS/stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Когнитивная тишина.md` |
| `stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Ментальная усталость.md` | `06 DRAFTS/stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Ментальная усталость.md` |
| `stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Ментальная фрагментация.md` | `06 DRAFTS/stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Ментальная фрагментация.md` |
| `stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Смысловая неопределённость.md` | `06 DRAFTS/stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Смысловая неопределённость.md` |
| `stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Ясность.md` | `06 DRAFTS/stageA/10 STRUCTURES/Layers/Layer 3 — Cognitive/States/Ясность.md` |
| `Трилогия HIPN — план Тома 1 «Узел».md` | `06 DRAFTS/Трилогия HIPN — план Тома 1 «Узел».md` |

### 07 META

| Текущий путь | Канонический путь |
|---|---|
| `design/hipn-identity-previews/page-1.png` | `07 META/design/hipn-identity-previews/page-1.png` |
| `design/hipn-identity-previews/page-2.png` | `07 META/design/hipn-identity-previews/page-2.png` |
| `design/hipn-identity-previews/page-3.png` | `07 META/design/hipn-identity-previews/page-3.png` |
| `design/hipn-identity-previews/page-4.png` | `07 META/design/hipn-identity-previews/page-4.png` |
| `design/hipn-identity/generate_identity.py` | `07 META/design/hipn-identity/generate_identity.py` |
| `design/hipn-identity/HIPN_identity.kanva.pptd` | `07 META/design/hipn-identity/HIPN_identity.kanva.pptd` |
| `design/hipn-identity/pages/00-overview.page` | `07 META/design/hipn-identity/pages/00-overview.page` |
| `design/hipn-identity/pages/01-direction-1.page` | `07 META/design/hipn-identity/pages/01-direction-1.page` |
| `design/hipn-identity/pages/02-direction-2.page` | `07 META/design/hipn-identity/pages/02-direction-2.page` |
| `design/hipn-identity/pages/03-direction-3.page` | `07 META/design/hipn-identity/pages/03-direction-3.page` |

### 10 STRUCTURES

| Текущий путь | Канонический путь |
|---|---|
| `HIPN_LAYER_MAP.md` | `10 STRUCTURES/HIPN_LAYER_MAP.md` |

### 90 SYSTEM

| Текущий путь | Канонический путь |
|---|---|
| `audit/canonical-path-map.json` | `90 SYSTEM/audit/canonical-path-map.json` |
| `audit/canonical-structure-proposal.md` | `90 SYSTEM/audit/canonical-structure-proposal.md` |
| `audit/integrity-report.json` | `90 SYSTEM/audit/integrity-report.json` |
| `audit/public-readiness-scan.json` | `90 SYSTEM/audit/public-readiness-scan.json` |
| `audit/public-readiness.md` | `90 SYSTEM/audit/public-readiness.md` |
| `system/LOG.block3-series1.md` | `90 SYSTEM/logs/LOG.block3-series1.md` |
| `system/LOG.block3-series2.md` | `90 SYSTEM/logs/LOG.block3-series2.md` |
| `system/LOG.block3-series3.md` | `90 SYSTEM/logs/LOG.block3-series3.md` |
| `system/LOG.block3-series4.md` | `90 SYSTEM/logs/LOG.block3-series4.md` |
| `system/LOG.block3-series5.md` | `90 SYSTEM/logs/LOG.block3-series5.md` |
| `system/LOG.block3-series6.md` | `90 SYSTEM/logs/LOG.block3-series6.md` |
| `system/LOG.block3-series7.md` | `90 SYSTEM/logs/LOG.block3-series7.md` |
| `audit_hipn_integrity.py` | `90 SYSTEM/tools/audit_hipn_integrity.py` |
| `audit/build_canonical_map.py` | `90 SYSTEM/tools/build_canonical_map.py` |
| `check_links.py` | `90 SYSTEM/tools/check_links.py` |
| `audit/public_readiness_scan.py` | `90 SYSTEM/tools/public_readiness_scan.py` |
| `validate_new_concept_sections.py` | `90 SYSTEM/tools/validate_new_concept_sections.py` |

## 7. Проверка после будущей миграции

1. Сверить количество и хеши файлов до и после: содержимое на этом этапе не должно меняться.
2. Убедиться, что каждый источник перемещён ровно один раз и целевой файл не существовал заранее.
3. Обновить явные пути в Markdown и скриптах отдельным этапом; wiki-ссылки по имени файла сохранить.
4. Запустить проверку ссылок на публичном наборе и получить ноль разрывов.
5. Проверить, что в корне остались только `README.md` и канонические нумерованные каталоги.
6. Зафиксировать карту как обязательную для всех последующих этапов.
