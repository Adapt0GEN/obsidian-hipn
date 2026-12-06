from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
ACTIVE_DIRS = ["concepts", "tom1", "tom2", "tom3", "obs", "exp"]
ROOT_FILES = [
    "Manifest.md", "Ontology.md", "Terminology.md", "Taxonomy.md", "Methodology.md",
    "HIPN_LAYER_MAP.md", "Трилогия HIPN.md",
    "Трилогия HIPN — синопсис Тома 1 «Узел».md",
    "Трилогия HIPN — синопсис Тома 2 «Сеть».md",
    "Трилогия HIPN — синопсис Тома 3 «Практика».md",
]
SECTIONS = {
    "definition": r"(?im)^##\s+(?:Краткое определение|Определение)\s*$",
    "status": r"(?im)^##\s+Уровень достоверности\s*$",
    "trilogy": r"(?im)^##\s+В трилогии\s*$",
    "distinction": r"(?im)^##\s+Чем не является\s*$",
    "mistakes": r"(?im)^##\s+Ошибки понимания\s*$",
}


def words(text: str) -> int:
    return len(re.findall(r"[\wЁёА-Яа-я]+(?:[-–][\wЁёА-Яа-я]+)*", text, re.U))


def record(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    return {
        "path": path.relative_to(ROOT).as_posix(),
        "chars": len(text),
        "lines": len(text.splitlines()),
        "words": words(text),
        "headings": len(re.findall(r"(?m)^#{1,6}\s+", text)),
        "wiki_links": len(re.findall(r"\[\[([^\]]+)\]\]", text)),
        "web_links": len(re.findall(r"https?://", text)),
        "iso_dates": len(re.findall(r"\b20\d{2}-\d{2}-\d{2}\b", text)),
        "statuses": {status: text.count(status) for status in ["⚪", "🔵", "🟡", "🟢"]},
        "todo": bool(re.search(r"\b(?:TODO|TBD|FIXME|PLACEHOLDER)\b|заглушк", text, re.I)),
        "sections": {name: bool(re.search(pattern, text)) for name, pattern in SECTIONS.items()},
    }


files = [path for directory in ACTIVE_DIRS for path in (ROOT / directory).rglob("*.md")]
files += [ROOT / name for name in ROOT_FILES if (ROOT / name).exists()]
records = [record(path) for path in sorted(set(files))]
by_top = defaultdict(list)
for item in records:
    by_top[item["path"].split("/", 1)[0]].append(item)

summary = {
    directory: {
        "files": len(items),
        "words": sum(item["words"] for item in items),
        "median_words": sorted(item["words"] for item in items)[len(items) // 2],
        "under_300_words": [item["path"] for item in items if item["words"] < 300],
        "under_600_words": [item["path"] for item in items if item["words"] < 600],
        "todo": [item["path"] for item in items if item["todo"]],
        "web_links": sum(item["web_links"] for item in items),
        "iso_dates": sum(item["iso_dates"] for item in items),
    }
    for directory, items in sorted(by_top.items())
}

concepts = [item for item in records if item["path"].startswith("concepts/")]
section_coverage = {
    name: {
        "present": sum(item["sections"][name] for item in concepts),
        "missing": [item["path"] for item in concepts if not item["sections"][name]],
    }
    for name in SECTIONS
}

by_stem = defaultdict(list)
for item in records:
    by_stem[Path(item["path"]).stem.casefold()].append(item["path"])
duplicates = {stem: paths for stem, paths in by_stem.items() if len(paths) > 1}

report = {
    "total_active_files": len(records),
    "total_active_words": sum(item["words"] for item in records),
    "summary": summary,
    "concept_section_coverage": section_coverage,
    "duplicate_stems": duplicates,
    "shortest_concepts": sorted(
        ({"path": item["path"], "words": item["words"], "lines": item["lines"]} for item in concepts),
        key=lambda item: item["words"],
    )[:20],
    "shortest_chapters": sorted(
        ({"path": item["path"], "words": item["words"], "lines": item["lines"]} for item in records if item["path"].startswith(("tom1/", "tom2/", "tom3/"))),
        key=lambda item: item["words"],
    )[:15],
    "records": records,
}
output = ROOT / "audit" / "public-readiness-scan.json"
output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"Активных файлов: {report['total_active_files']}")
print(f"Слов: {report['total_active_words']}")
for directory, item in summary.items():
    print(f"{directory}: файлов={item['files']}, слов={item['words']}, медиана={item['median_words']}, <300={len(item['under_300_words'])}, <600={len(item['under_600_words'])}, TODO={len(item['todo'])}, URL={item['web_links']}, дат={item['iso_dates']}")
print("\nПокрытие разделов концептов:")
for name, item in section_coverage.items():
    print(f"{name}: {item['present']}/{len(concepts)}")
print(f"\nПовторяющиеся названия: {len(duplicates)}")
for paths in duplicates.values():
    print("- " + " | ".join(paths))
print("\nСамые короткие концепты:")
for item in report["shortest_concepts"]:
    print(f"- {item['path']}: {item['words']} слов")
print("\nСамые короткие главы:")
for item in report["shortest_chapters"]:
    print(f"- {item['path']}: {item['words']} слов")
print(f"\nОтчёт: {output.relative_to(ROOT).as_posix()}")
