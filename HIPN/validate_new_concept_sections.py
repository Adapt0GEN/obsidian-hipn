from pathlib import Path
import re
import sys

vault = Path(r"C:\HIPN\HIPN_Kimi")
if len(sys.argv) < 3:
    raise SystemExit("Использование: python validate_new_concept_sections.py <ожидаемое_число_файлов> <папка_серии> [...]")
expected = int(sys.argv[1])
draft_roots = [Path(arg).resolve() for arg in sys.argv[2:]]
stems = {p.stem.casefold() for p in vault.rglob("*.md") if "HIPN\\concepts\\" not in str(p)}
files = sorted(p for root in draft_roots for p in root.rglob("*.md"))
missing = []
section_errors = []
link_count = 0

for path in files:
    text = path.read_text(encoding="utf-8")
    trilogy_sections = len(re.findall(r"(?m)^## В трилогии\s*$", text))
    distinction_sections = len(re.findall(r"(?m)^## Чем не является\s*$", text))
    if trilogy_sections != 1 or distinction_sections != 1:
        section_errors.append(str(path.relative_to(vault)))
    marker = text.find("## В трилогии")
    if marker < 0:
        continue
    for raw in re.findall(r"\[\[([^\]]+)\]\]", text[marker:]):
        target = raw.split("|", 1)[0].split("#", 1)[0].replace("\\", "/").rsplit("/", 1)[-1].strip()
        link_count += 1
        if target.casefold() not in stems:
            missing.append((str(path.relative_to(vault)), target))

print(f"Файлов проверено: {len(files)}")
print(f"Ссылок в новых разделах: {link_count}")
print(f"Ошибки разделов: {len(section_errors)}")
print(f"Битые ссылки: {len(missing)}")
for item in section_errors:
    print("РАЗДЕЛ:", item)
for path, target in missing:
    print("ССЫЛКА:", path, "->", target)
raise SystemExit(1 if section_errors or missing or len(files) != expected else 0)
