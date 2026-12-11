from pathlib import Path

BASE = Path(__file__).resolve().parent
WORK = BASE / "work"
OUTPUT = BASE / "source_snapshot.md"

parts = []
counts = {}
for folder, title in [("tom1", "Том 1 — Узел"), ("tom2", "Том 2 — Сеть"), ("tom3", "Том 3 — Практика")]:
    chapters = sorted((WORK / folder).glob("Глава *.md"), key=lambda p: p.name)
    counts[title] = len(chapters)
    for chapter in chapters:
        relative = chapter.relative_to(WORK).as_posix()
        parts.append(f"\n\n<!-- SOURCE: {relative} -->\n\n")
        parts.append(chapter.read_text(encoding="utf-8").strip())
        parts.append("\n")

assert counts == {"Том 1 — Узел": 12, "Том 2 — Сеть": 13, "Том 3 — Практика": 14}, counts
text = "".join(parts).lstrip()
OUTPUT.write_text(text, encoding="utf-8")
print(f"Снимок: {OUTPUT}")
print(f"Глав: {sum(counts.values())}; по томам: {counts}")
print(f"Символов: {len(text)}; слов: {len(text.split())}")
