# LOG.md

## Назначение

Этот файл фиксирует важные изменения проекта HIPN.

LOG нужен для того, чтобы видеть историю развития базы знаний, крупных решений, переработок структуры и агентских проходов.

## Формат записи

```md
## DD-MM-YYYY — Название изменения

### Тип

- структура
- текст
- индекс
- источник
- проверка
- агентский проход
- исправление
- решение

### Что изменилось

Краткое описание изменения.

### Затронутые разделы

- `путь/к/файлу.md`

### Причина

Почему изменение было сделано.

### Следующие шаги

- [ ] Что нужно сделать дальше.

---

## 04-12-2026 — Перегенерация карт хранилища

### Тип

- структура
- исправление
- агентский проход

### Что изменилось

`90 SYSTEM/VAULT_PATHS.md` и `90 SYSTEM/Vault Tree.md` перегенерированы из фактической файловой системы. Устранены расхождения: старые имена глав TOM 3/TOM 4 заменены фактическими; добавлены отсутствовавшие `README.md`, `90 SYSTEM/HIPN_LAYER_MAP.md`, `99 RAW SOURCES/`, `_KIMI/`, новые файлы `copilot/`. В шапку VAULT_PATHS добавлено правило перегенерации при любом структурном изменении.

### Затронутые разделы

- `90 SYSTEM/VAULT_PATHS.md`
- `90 SYSTEM/Vault Tree.md`

### Причина

Карты устарели и не соответствовали фактической структуре (выявлено аудитом `_KIMI/AUDIT.md`, п. 5). Промпт HIPN Control Auditor предписывает агентам начинать работу с VAULT_PATHS — устаревшая карта гарантировала ошибки.

### Следующие шаги

- [ ] Решить 4 пары дублей понятий (аудит, п. 1).
- [ ] Исправить топ битых ссылок (аудит, п. 2).
- [ ] Перегенерировать карты после любого следующего структурного изменения.

---

## 04-12-2026 — Устранение дублей понятий (4 пары)

### Тип

- структура
- исправление
- агентский проход

### Что изменилось

Устранены 4 пары дублей «одна сущность — два документа» (`_KIMI/AUDIT.md`, п. 1). Канонические версии в `02 CONCEPTS/` не изменялись. Файлы-дубли в `10 STRUCTURES/` переименованы и заменены страницами-указателями, описывающими роль явления в своём слое:

- `10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональное заражение.md` → `Эмоциональное заражение (Layer 2).md`, канон: `02 CONCEPTS/Network/Эмоциональное заражение.md`;
- `10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональная маршрутизация.md` → `Эмоциональная маршрутизация (Layer 2).md`, канон: `02 CONCEPTS/Mechanisms/Эмоциональная маршрутизация.md`;
- `10 STRUCTURES/Layers/Layer 2 — Emotional/Эмоциональный шум.md` → `Эмоциональный шум (Layer 2).md`, канон: `02 CONCEPTS/Distortions/Эмоциональный шум.md`;
- `10 STRUCTURES/Layers/Layer 1 — Physical/Ритм.md` → `Ритм (Layer 1).md`, канон: `02 CONCEPTS/Dynamics/Ритм.md`.

Уникальный слоевой материал сохранён в страницах-указателях в сжатом виде; полные старые тексты доступны в git-истории (папка `10 STRUCTURES/` версионируется). Ссылки вида `[[Эмоциональное заражение]]`, `[[Эмоциональная маршрутизация]]`, `[[Эмоциональный шум]]`, `[[Ритм]]` теперь однозначно ведут на канонические концепты. Карты `VAULT_PATHS.md` и `Vault Tree.md` перегенерированы.

### Затронутые разделы

- `10 STRUCTURES/Layers/Layer 2 — Emotional/` (3 файла)
- `10 STRUCTURES/Layers/Layer 1 — Physical/` (1 файл)
- `90 SYSTEM/VAULT_PATHS.md`
- `90 SYSTEM/Vault Tree.md`

### Причина

Дубли нарушали принцип онтологии «одна сущность = один документ» и делали ссылки `[[...]]` неоднозначными (Obsidian выбирал одну из двух версий произвольно).

### Следующие шаги

- [ ] Исправить топ битых ссылок (аудит, п. 2).
- [ ] При желании связать страницы-указатели с `!README` своих слоёв.

---

## 04-12-2026 — Массовое исправление битых ссылок

### Тип

- исправление
- индекс
- агентский проход

### Что изменилось

Выполнен п. 2 аудита `_KIMI/AUDIT.md`. Битых ссылок в контентных заметках: было ~700+, стало 90 (11 525 ссылок всего). Исправлено ~410 ссылок в ~120 файлах.

1. Ссылки на главы без номера (`[[2.1 Человек как узел|Человек как узел]]`, `[[2.13 Психическая гигиена|Психическая гигиена]]`, `[[3.4 Когнитивный уровень|Когнитивный уровень]]` и др.) перенаправлены на фактические файлы глав (`[[2.1 Человек как узел|…]]` и т.п.) — отображаемый текст сохранён через алиасы. В томах — на главы, в базе знаний часть — на концепты (`[[Узел]]`, `[[Внутренний центр]]`, `[[Состояние толпы]]`, `[[Внимание]]`).
2. Ссылки-«папки» `[[Layer 1 — Physical]]`, `[[Layer 2 — Emotional]]`, `[[Layer 3 — Cognitive]]` (~150 шт.) заработали через переименование `!README.md` слоёв в заметки-папки (`Layer 2 — Emotional.md`, `Layer 3 — Cognitive.md`) и создание обзорной заметки `Layer 1 — Physical.md`.
3. Созданы два недостающих концепта по шаблону LINKING_RULES (на них в сумме ~85 битых ссылок): `02 CONCEPTS/Mind/Память.md`, `02 CONCEPTS/Core/Паттерн.md`.
4. Исправлены навигационные ссылки в `INDEX.md` ([[Главная карта]], глава 0.7) и ссылка с дефисом `Layer 1 - Physical` → `Layer 1 — Physical`.
5. Карты `VAULT_PATHS.md` / `Vault Tree.md` перегенерированы.

Оставшиеся 90 битых ссылок (48 целей) — осознанные решения владельца: термины из раздела «Термины на проверку» GLOSSARY ([[Эмоция]], [[Страх]], [[Речь]], [[Сознание]], [[Тишина]], [[Мышление]]), плейсхолдеры `[[...]]` в шаблонах LINKING_RULES, ссылки на папку `90 SYSTEM`.

### Затронутые разделы

- `01 TOMES/`, `02 CONCEPTS/`, `09 MODELS/`, `10 STRUCTURES/`, `00 CORE/`, `90 SYSTEM/INDEX.md`
- `10 STRUCTURES/Layers/` (переименование !README, новая заметка Layer 1)
- `02 CONCEPTS/Mind/Память.md`, `02 CONCEPTS/Core/Паттерн.md` (новые)

### Причина

Битые ссылки разрушали граф знаний и навигацию (аудит, п. 2).

### Следующие шаги

- [ ] Решить судьбу терминов «на проверку» ([[Эмоция]], [[Страх]], [[Речь]] и др.) — создать заметки или разлинковать.
- [ ] Рассмотреть добавление `Память` и `Паттерн` в `90 SYSTEM/GLOSSARY.md` как канонические термины.
- [ ] Наполнение пустых заметок (аудит, п. 3).2026-12-04 | Manifest -> v2 (scene opening, 15 phenomena, disclaimers folded into one block) | original -> _archive/Manifest_v1_2026-12-04.md
2026-12-04 | Taxonomy -> v2 (entity classes, relation types, metaphor families; garbage tail removed; note types kept) | original -> _archive/Taxonomy_v1_2026-12-04.md
2026-12-04 | Terminology -> v2 (HIPN/WTF section with TODO, "Znakomo?" per term, compact entries) | original -> _archive/Terminology_v1_2026-12-04.md
2026-12-04 | Ontology -> v2 (Core-12 section added at top, tagged #core, def + example each) | original -> _archive/Ontology_v1_2026-12-04.md
2026-12-04 | Methodology -> v2 (7 field experiments E1-E7; truth categories renamed to short labels) | original -> _archive/Methodology_v1_2026-12-04.md
2026-12-04 | HIPN_LAYER_MAP -> table form (7 levels x OSI/chakra/Gurdjieff/failure/practice), analogies marked metaphor | original -> _archive/HIPN_LAYER_MAP_v1_2026-12-04.md
2026-12-04 | Trilogy package added to 07 META: hub + synopses Tomes 1-3 + Tome 1 chapter plan (12 chapters)
2026-12-04 | Dnevnik uzla: 12 mini-stories for core-12 added to 06 DRAFTS, linked from trilogy hub
2026-12-04 | Stage A1: filled 36 empty stubs (concept, 12 REFERENCES, 8 Layer3 States + beliefs system, 14 terms); fixed 60 broken links in 30 files; broken targets 60 -> 2 (template placeholders only)
2026-12-04 | Stage A2: 10 STRUCTURES naming unified, INDEX + service files list updated, Glavnaya karta tasks refreshed, Rol tela moved to Core, Bez nazvaniya deleted
2026-12-04 | Stage A3: 29 chapters TOM 0-4 got Svyazannye ponyatiya blocks; INDEX got full chapter index; layer/reference orphans linked; orphans 125 -> 32 (TOM 5-8 stubs only)
2026-12-04 | Stage A4: truth-status migration to new 4 labels (29 files, 26 manual fixes), AGENTS/RULES/CONTEXT updated; 90 SYSTEM removed from .gitignore
2026-12-04 | Tome 1 writing started: chapters 1-3 (act 1) drafted and linked from plan
2026-12-04 | Tome 1: chapters 4-7 (act 2) drafted
2026-12-04 | Tome 1: chapters 8-11 (act 3) drafted
2026-12-04 | Tome 1: chapter 12 (act 4) drafted - Tome 1 complete (12/12)
2026-12-04 | Tome 2: plan created; chapters 1-7 (acts 1-2) drafted
2026-12-05 | Tome 2: chapters 8-11 (act 3) drafted
2026-12-05 | Tome 2: chapters 12-13 (act 4) drafted - Tome 2 complete (13/13)
2026-12-05 | Tome 3: plan created; chapters 1-4 (act 1) drafted
2026-12-05 | Tome 3: chapters 5-7 (act 2, experiments E1-E3) drafted
2026-12-05 | Tome 3: chapters 8-11 (act 3, experiments E4-E7) drafted
2026-12-05 | Tome 3: chapters 12-14 (act 4) drafted - Tome 3 complete (14/14) - TRILOGY COMPLETE (39 chapters)
2026-12-05 | INDEX: full trilogy chapter index added (39 chapters)
2026-12-05 | Stage D: pitch packet created (one-pager, sponsor letter, demo pack); Stage E: roadmap created
2026-12-05 | Tome 1 editorial pass: 12 chapters reviewed, 9 fixes (dangling callbacks, chapter refs, broken links, E2 practice mismatch)
2026-12-05 | Tome 2 editorial pass: 13 chapters reviewed, 4 fixes (experiment refs removed from ch3/5/9/13 practices), plan updated
2026-12-05 | Tome 3 editorial pass: 14 chapters reviewed, all 7 experiments match Methodology, 2 fixes - editorial pass complete for all tomes
2026-12-05 | Observations bank: 12 new cards (15 phenomena mapped) + OBSERVATIONS.md index
2026-12-05 | Experiments layer: 7 working cards E1-E7 + diary form + results journal

2026-12-05 | Knowledge deepening block 3, series 1: core-12 + 11 key terms received "V trilogii" and "Chem ne yavlyaetsya" sections; 87 new chapter links validated; emotional routing clarified for intra-node vs inter-node levels

2026-12-05 | Knowledge deepening block 3, series 2: 11 network-dynamics notes received "V trilogii" and "Chem ne yavlyaetsya" sections; 45 links validated; clarified signal/wave, transfer/relay, attenuation/exhaustion boundaries

2026-12-05 | Knowledge deepening block 3, series 3: 13 node/network mechanism notes received "V trilogii" and "Chem ne yavlyaetsya" sections; 65 links validated; clarified overload/exhaustion, relay/copying, synchronization/synchronicity, crystallization/rigidity boundaries

2026-12-06 | Knowledge deepening block 3, series 4: 18 distortion notes received "V trilogii" and "Chem ne yavlyaetsya" sections; 99 links validated; completed distortion contour and clarified signal/noise, emotional/informational contagion, dependence/hyperstimulation boundaries

2026-12-06 | Knowledge deepening block 3, series 5: 5 foundational notes received "V trilogii" and "Chem ne yavlyaetsya" sections; 27 links validated; clarified pattern/repetition, information/signal, consciousness/awareness, network/physical-field boundaries

2026-12-06 | Knowledge deepening block 3, series 6: 11 mind-process notes received "V trilogii" and "Chem ne yavlyaetsya" sections; 60 links validated; clarified attention/focus, thinking/interpretation, emotion/state, intuition/false-signal, empathy/contagion boundaries

2026-12-06 | Knowledge deepening block 3, series 7: final 7 state/practice notes received "V trilogii" and "Chem ne yavlyaetsya" sections; 38 links validated; concept dictionary coverage completed at 87/87; practices framed as observation tools without medical or guaranteed-result claims
