from __future__ import annotations

from collections import Counter
from pathlib import Path, PurePosixPath
import json

ROOT = Path(__file__).resolve().parents[1]
PROPOSAL = ROOT / "audit" / "canonical-structure-proposal.md"
MAP_JSON = ROOT / "audit" / "canonical-path-map.json"

CORE = {"Manifest.md", "Methodology.md", "Terminology.md", "Taxonomy.md", "Ontology.md"}
VOLUMES = {
    "tom1": "01 TOMES/Трилогия/Том 1 — Узел",
    "tom2": "01 TOMES/Трилогия/Том 2 — Сеть",
    "tom3": "01 TOMES/Трилогия/Том 3 — Практика",
}
CONCEPT_DIRS = {
    "Core": "Core",
    "Mechanisms": "Mechanisms",
    "Mind": "Mind",
    "Network": "Network",
    "Environment": "Environment",
    "Distortions": "Distortions",
    "Dynamics": "Dynamics",
}
FOUNDATIONS = {
    "Сеть.md": "Core",
    "Сознание.md": "Core",
    "Роль тела.md": "Core",
    "Информация.md": "Dynamics",
    "Паттерн.md": "Dynamics",
}
PRACTICES = {
    "Возврат внимания.md",
    "Информационный детокс.md",
    "Практика наблюдения.md",
    "Практика тишины.md",
    "Стабилизация состояния.md",
}


def destination(relative: str) -> str:
    path = PurePosixPath(relative)
    name = path.name
    if relative == "README.md":
        return relative
    if relative in CORE:
        return f"00 CORE/{name}"
    if relative == "HIPN_LAYER_MAP.md":
        return f"10 STRUCTURES/{name}"
    if relative == "Трилогия HIPN.md":
        return "01 TOMES/Трилогия/Трилогия HIPN.md"
    if relative.startswith("Трилогия HIPN — синопсис Тома 1"):
        return f"{VOLUMES['tom1']}/{name}"
    if relative.startswith("Трилогия HIPN — синопсис Тома 2"):
        return f"{VOLUMES['tom2']}/{name}"
    if relative.startswith("Трилогия HIPN — синопсис Тома 3"):
        return f"{VOLUMES['tom3']}/{name}"
    if relative == "Дневник узла.md":
        return f"{VOLUMES['tom3']}/{name}"
    if relative.startswith("Трилогия HIPN — план "):
        return f"06 DRAFTS/{name}"
    for current, target in VOLUMES.items():
        if relative.startswith(current + "/"):
            return f"{target}/{name}"

    if relative == "concepts/key-terms/Patterns/VPN-взаимодействие.md":
        return "03 OBSERVATIONS/Patterns/VPN-взаимодействие.md"
    if relative.startswith("concepts/core12/"):
        _, _, category, filename = path.parts
        return f"02 CONCEPTS/{CONCEPT_DIRS[category]}/{filename}"
    if relative.startswith("concepts/key-terms/"):
        _, _, category, filename = path.parts
        return f"02 CONCEPTS/{CONCEPT_DIRS[category]}/{filename}"
    if relative.startswith("concepts/dynamics/"):
        _, _, category, filename = path.parts
        return f"02 CONCEPTS/{CONCEPT_DIRS[category]}/{filename}"
    if relative.startswith("concepts/foundations/"):
        return f"02 CONCEPTS/{FOUNDATIONS[name]}/{name}"
    if relative.startswith("concepts/states-practices/"):
        category = "Practices" if name in PRACTICES else "States"
        return f"02 CONCEPTS/{category}/{name}"
    for current, target in {
        "concepts/distortions/": "Distortions",
        "concepts/mechanisms/": "Mechanisms",
        "concepts/mind/": "Mind",
    }.items():
        if relative.startswith(current):
            return f"02 CONCEPTS/{target}/{name}"

    if relative == "obs/OBSERVATIONS.md":
        return "03 OBSERVATIONS/OBSERVATIONS.md"
    if relative.startswith("obs/"):
        return f"03 OBSERVATIONS/Phenomena/{name}"
    if relative.startswith("exp/"):
        return f"04 EXPERIMENTS/{name}"
    if relative.startswith("stageA/"):
        return f"06 DRAFTS/stageA/{path.relative_to('stageA').as_posix()}"
    if relative.startswith("design/"):
        return f"07 META/design/{path.relative_to('design').as_posix()}"
    if relative.startswith("system/"):
        return f"90 SYSTEM/logs/{path.relative_to('system').as_posix()}"
    if relative.startswith("audit/"):
        target_dir = "90 SYSTEM/tools" if path.suffix == ".py" else "90 SYSTEM/audit"
        return f"{target_dir}/{path.relative_to('audit').as_posix()}"
    if path.suffix == ".py" and len(path.parts) == 1:
        return f"90 SYSTEM/tools/{name}"
    raise ValueError(f"Нет правила для {relative}")


def release_scope(target: str) -> str:
    if target == "README.md" or target.startswith(("00 CORE/", "01 TOMES/", "02 CONCEPTS/", "03 OBSERVATIONS/", "04 EXPERIMENTS/", "10 STRUCTURES/")):
        return "кандидат в публичный релиз"
    if target.startswith(("06 DRAFTS/", "07 META/design/", "90 SYSTEM/")):
        return "редакторский / служебный"
    return "вспомогательный, публиковать по отдельному решению"


files = sorted(
    (path for path in ROOT.rglob("*") if path.is_file() and ".git" not in path.parts),
    key=lambda path: path.relative_to(ROOT).as_posix().casefold(),
)
rows = []
for path in files:
    source = path.relative_to(ROOT).as_posix()
    target = destination(source)
    rows.append({"source": source, "target": target, "scope": release_scope(target)})

sources = [row["source"] for row in rows]
targets = [row["target"] for row in rows]
source_duplicates = sorted(item for item, count in Counter(sources).items() if count > 1)
target_duplicates = sorted(item for item, count in Counter(targets).items() if count > 1)
missing = sorted(path.relative_to(ROOT).as_posix() for path in files if path.relative_to(ROOT).as_posix() not in sources)
nonexistent_sources = sorted(source for source in sources if not (ROOT / source).is_file())
unsafe_targets = sorted(target for target in targets if target.startswith("/") or ".." in PurePosixPath(target).parts)
assert not source_duplicates, source_duplicates
assert not target_duplicates, target_duplicates
assert not missing, missing
assert not nonexistent_sources, nonexistent_sources
assert not unsafe_targets, unsafe_targets
assert len(set(targets)) == len(files)

counts = Counter(target.split("/", 1)[0] if "/" in target else "Корень" for target in targets)
scopes = Counter(row["scope"] for row in rows)

payload = {
    "status": "proposal_only_no_files_moved",
    "root": str(ROOT),
    "files_total": len(rows),
    "destination_collisions": target_duplicates,
    "unmapped_files": missing,
    "counts_by_destination": dict(sorted(counts.items())),
    "counts_by_scope": dict(sorted(scopes.items())),
    "mappings": sorted(rows, key=lambda row: (row["target"].casefold(), row["source"].casefold())),
}
MAP_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

lines = [
    "# Предложение канонической структуры HIPN",
    "",
    "Дата: 07.12.2026  ",
    "Статус: **только предложение; файлы не перемещены и не переименованы.**",
    "",
    "## 1. Основание",
    "",
    "За основу взята исходная нумерованная схема, восстановленная по `audit_hipn_integrity.py`: `00 CORE`, `01 TOMES`, `02 CONCEPTS`, `03 OBSERVATIONS`, `04 EXPERIMENTS`, `05 REFERENCES`, `07 META`, `09 MODELS`, `10 STRUCTURES`, `90 SYSTEM`. Для черновиков добавлен ранее упоминавшийся в текстах `06 DRAFTS`.",
    "",
    "Схема приведена к действующей трилогии, а не к прежним TOM 0–8. Старые версии из `stageA` не объединяются с активными текстами и не перезаписывают их.",
    "",
    "## 2. Предлагаемое дерево",
    "",
    "```text",
    "README.md                         — будущий единый публичный вход",
    "00 CORE/                          — пять базовых документов модели",
    "01 TOMES/Трилогия/",
    "  Трилогия HIPN.md                — вход и композиция трилогии",
    "  Том 1 — Узел/                   — 12 глав и синопсис",
    "  Том 2 — Сеть/                   — 13 глав и синопсис",
    "  Том 3 — Практика/               — 14 глав, синопсис и литературный дневник",
    "02 CONCEPTS/                      — 87 карточек понятий",
    "  Core/ Distortions/ Dynamics/ Environment/ Mechanisms/",
    "  Mind/ Network/ Practices/ States/",
    "03 OBSERVATIONS/",
    "  OBSERVATIONS.md                 — вход в банк наблюдений",
    "  Phenomena/                      — 13 наблюдаемых явлений",
    "  Patterns/                       — VPN-взаимодействие",
    "04 EXPERIMENTS/                   — семь протоколов, форма и журнал",
    "05 REFERENCES/                    — будущие проверенные справочные материалы",
    "06 DRAFTS/                        — план и исходные версии stageA; не публикуются",
    "07 META/                          — метаданные проекта; сейчас рабочая айдентика",
    "09 MODELS/                        — зарезервировано для отдельных интегративных моделей",
    "10 STRUCTURES/                    — каноническая карта уровней",
    "90 SYSTEM/",
    "  audit/                          — отчёты и проверки",
    "  logs/                           — журналы выполнения",
    "  tools/                          — проверочные и миграционные скрипты",
    "```",
    "",
    "`05 REFERENCES` и `09 MODELS` сохранены как канонические категории, хотя в текущем активном наборе для них нет отдельных файлов. Старые материалы `stageA/05 REFERENCES` автоматически в публичные источники не переносятся: сначала им нужна отдельная проверка.",
    "",
    "## 3. Правила канона",
    "",
    "1. Один активный документ имеет один канонический путь; старые версии живут только в `06 DRAFTS` или архиве.",
    "2. `00 CORE` содержит только манифест, методологию, терминологию, таксономию и онтологию.",
    "3. `02 CONCEPTS` описывает понятия; наблюдаемые эпизоды и паттерны находятся в `03 OBSERVATIONS`.",
    "4. `VPN-взаимодействие` возвращается в `03 OBSERVATIONS/Patterns`, поэтому в `02 CONCEPTS` остаётся 87 карточек вместо текущих 88 в объединённом скане.",
    "5. `HIPN_LAYER_MAP` относится к `10 STRUCTURES`, а не дублирует базовые определения из `00 CORE`.",
    "6. Синопсис хранится рядом с главами своего тома; план первого тома остаётся редакторским документом.",
    "7. `Дневник узла` предлагается включить в Том 3 как литературное приложение, не изменяя нумерацию 14 глав.",
    "8. Публичность определяется не только папкой: перед релизом будет отдельный список допущенных к публикации файлов.",
    "9. После миграции запрещено создавать параллельные `concepts`, `tom1`, `obs`, `exp`, `stageA`, `design`, `system` и `audit` в корне.",
    "",
    "## 4. Полнота карты",
    "",
    f"- Учтено существующих файлов: **{len(rows)}**.",
    f"- Файлов без назначения: **{len(missing)}**.",
    f"- Коллизий целевых путей: **{len(target_duplicates)}**.",
    f"- Кандидатов в публичный релиз: **{scopes['кандидат в публичный релиз']}**.",
    f"- Редакторских и служебных файлов: **{scopes['редакторский / служебный']}**.",
    "",
    "Машиночитаемая карта: `audit/canonical-path-map.json`. После утверждённой миграции она сама будет находиться в `90 SYSTEM/audit/canonical-path-map.json`.",
    "",
    "## 5. Будущие файлы, которых пока нет",
    "",
    "| Будущий путь | Назначение |",
    "|---|---|",
    "| `README.md` | Единый публичный вход и маршруты чтения |",
    "| `07 META/PUBLIC_SCOPE.md` | Явный список файлов публичного релиза |",
    "| `07 META/CHANGELOG.md` | Версии и изменения публичной редакции |",
    "| `05 REFERENCES/` | Проверенные внешние источники и справочные карточки |",
    "",
    "Эти записи не входят в число существующих файлов и не являются операциями перемещения.",
    "",
    "## 6. Полная таблица перемещений",
    "",
    "Ниже перечислен каждый существующий файл. Порядок строк определяет будущее дерево; выполнять перемещение можно только после утверждения всей карты.",
    "",
]

current_group = None
for row in payload["mappings"]:
    group = row["target"].split("/", 1)[0] if "/" in row["target"] else "Корень"
    if group != current_group:
        current_group = group
        lines.extend(["", f"### {group}", "", "| Текущий путь | Канонический путь |", "|---|---|"])
    lines.append(f"| `{row['source']}` | `{row['target']}` |")

lines.extend([
    "",
    "## 7. Проверка после будущей миграции",
    "",
    "1. Сверить количество и хеши файлов до и после: содержимое на этом этапе не должно меняться.",
    "2. Убедиться, что каждый источник перемещён ровно один раз и целевой файл не существовал заранее.",
    "3. Обновить явные пути в Markdown и скриптах отдельным этапом; wiki-ссылки по имени файла сохранить.",
    "4. Запустить проверку ссылок на публичном наборе и получить ноль разрывов.",
    "5. Проверить, что в корне остались только `README.md` и канонические нумерованные каталоги.",
    "6. Зафиксировать карту как обязательную для всех последующих этапов.",
    "",
])
PROPOSAL.write_text("\n".join(lines), encoding="utf-8")

print(f"Файлов учтено: {len(rows)}")
print(f"Без назначения: {len(missing)}")
print(f"Коллизий: {len(target_duplicates)}")
print("По назначениям:")
for key, value in sorted(counts.items()):
    print(f"- {key}: {value}")
print("По контурам:")
for key, value in sorted(scopes.items()):
    print(f"- {key}: {value}")
print(f"Предложение: {PROPOSAL.relative_to(ROOT).as_posix()}")
print(f"Карта JSON: {MAP_JSON.relative_to(ROOT).as_posix()}")
