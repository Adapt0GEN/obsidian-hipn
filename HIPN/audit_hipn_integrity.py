from pathlib import Path
from collections import Counter, defaultdict
import hashlib
import json
import re

ROOT = Path(r"C:\HIPN\HIPN_Kimi")
MAIN_DIRS = [
    "00 CORE", "01 TOMES", "02 CONCEPTS", "03 OBSERVATIONS",
    "04 EXPERIMENTS", "05 REFERENCES", "07 META", "09 MODELS",
    "10 STRUCTURES", "90 SYSTEM",
]
EXCLUDED_PARTS = {".git", "_archive", "copilot", "HIPN"}

def excluded(path: Path) -> bool:
    return any(part in EXCLUDED_PARTS for part in path.relative_to(ROOT).parts)

def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()

all_files = [p for p in ROOT.rglob("*.md") if not excluded(p)]
main_files = [p for p in all_files if p.parts[len(ROOT.parts)] in MAIN_DIRS]
main_files += [ROOT / "README.md", ROOT / "Главная карта.md"]
main_files = sorted(set(main_files))

by_stem = defaultdict(list)
by_path = {}
for path in all_files:
    by_stem[path.stem.casefold()].append(path)
    by_path[relative(path)[:-3].casefold()] = path

broken = []
links = []
incoming = Counter()
outgoing = Counter()
for source in main_files:
    text = source.read_text(encoding="utf-8")
    for raw in re.findall(r"\[\[([^\]]+)\]\]", text):
        target = raw.split("|", 1)[0].split("#", 1)[0].strip()
        if not target or target in {"...", "…"}:
            continue
        normalized = target.replace("\\", "/").strip("/")
        stem = normalized.rsplit("/", 1)[-1].casefold()
        resolved = []
        if "/" in normalized:
            path_key = normalized[:-3] if normalized.casefold().endswith(".md") else normalized
            direct = by_path.get(path_key.casefold())
            if direct:
                resolved = [direct]
            else:
                resolved = [p for p in all_files if relative(p)[:-3].casefold().endswith("/" + path_key.casefold())]
        else:
            resolved = by_stem.get(stem, [])
        record = {"source": relative(source), "target": target, "resolved": [relative(p) for p in resolved]}
        links.append(record)
        outgoing[relative(source)] += 1
        if resolved:
            for path in resolved:
                incoming[relative(path)] += 1
        else:
            broken.append(record)

empty = [relative(p) for p in main_files if len(p.read_text(encoding="utf-8").strip()) < 20]
short = [relative(p) for p in main_files if len(p.read_text(encoding="utf-8").strip()) < 120 and relative(p) not in empty]
content_hashes = defaultdict(list)
for path in main_files:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    content_hashes[digest].append(relative(path))
exact_duplicates = [paths for paths in content_hashes.values() if len(paths) > 1]
duplicate_stems = {stem: [relative(p) for p in paths] for stem, paths in by_stem.items() if len(paths) > 1 and any(p in main_files for p in paths)}

todos = []
for path in main_files:
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"\b(?:TODO|TBD|FIXME|PLACEHOLDER)\b|заглушк", line, re.I):
            todos.append({"file": relative(path), "line": number, "text": line.strip()})

status_coverage = {}
for directory in ["02 CONCEPTS", "03 OBSERVATIONS", "09 MODELS", "10 STRUCTURES"]:
    paths = [p for p in main_files if relative(p).startswith(directory + "/")]
    with_status = []
    without_status = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        if re.search(r"уровень достоверности|🔵|🟢|🟡|⚪", text, re.I):
            with_status.append(relative(path))
        else:
            without_status.append(relative(path))
    status_coverage[directory] = {
        "total": len(paths), "with_status": len(with_status),
        "without_status": without_status,
    }

orphans = [
    relative(p) for p in main_files
    if incoming[relative(p)] == 0
    and p.name not in {"README.md", "INDEX.md", "Главная карта.md"}
]
no_outgoing = [relative(p) for p in main_files if outgoing[relative(p)] == 0]

trilogy = ROOT / "01 TOMES" / "Трилогия"
trilogy_counts = {}
trilogy_crosslinks = Counter()
for volume in sorted(p for p in trilogy.iterdir() if p.is_dir()):
    chapters = list(volume.glob("*.md"))
    trilogy_counts[volume.name] = len(chapters)
    for chapter in chapters:
        for link in links:
            if link["source"] == relative(chapter):
                for resolved in link["resolved"]:
                    if resolved.startswith(("02 CONCEPTS/", "09 MODELS/", "10 STRUCTURES/")):
                        trilogy_crosslinks[volume.name] += 1

report = {
    "main_files": len(main_files),
    "files_by_main_directory": {d: sum(relative(p).startswith(d + "/") for p in main_files) for d in MAIN_DIRS},
    "links": len(links),
    "broken_links": broken,
    "empty": empty,
    "short": short,
    "exact_duplicates": exact_duplicates,
    "duplicate_stems": duplicate_stems,
    "todos": todos,
    "status_coverage": status_coverage,
    "orphans": orphans,
    "no_outgoing": no_outgoing,
    "trilogy_counts": trilogy_counts,
    "trilogy_crosslinks": dict(trilogy_crosslinks),
}
output = ROOT / "HIPN" / "audit" / "integrity-report.json"
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"Основных файлов: {len(main_files)}")
print(f"Внутренних ссылок: {len(links)}")
print(f"Битые ссылки: {len(broken)}")
print(f"Пустые: {len(empty)}; очень короткие: {len(short)}")
print(f"Точные дубли содержимого: {len(exact_duplicates)}; повторяющиеся имена: {len(duplicate_stems)}")
print(f"TODO/TBD/FIXME/заглушки: {len(todos)}")
print(f"Без входящих ссылок: {len(orphans)}; без исходящих: {len(no_outgoing)}")
print(f"Главы трилогии: {trilogy_counts}")
print(f"Ссылки глав на концепты/модели/структуры: {dict(trilogy_crosslinks)}")
for directory, coverage in status_coverage.items():
    print(f"Статусы {directory}: {coverage['with_status']}/{coverage['total']}")
print("\nБИТЫЕ ССЫЛКИ:")
for item in broken:
    print(f"- {item['source']} -> {item['target']}")
print("\nTODO И ЗАГЛУШКИ:")
for item in todos:
    print(f"- {item['file']}:{item['line']}: {item['text']}")
print("\nПОВТОРЯЮЩИЕСЯ ИМЕНА:")
for stem, paths in duplicate_stems.items():
    print(f"- {stem}: {paths}")
print(f"\nПолный отчёт: {relative(output)}")
