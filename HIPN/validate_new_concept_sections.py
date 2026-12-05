from pathlib import Path
import re

vault = Path(r"C:\HIPN\HIPN_Kimi")
draft_roots = [vault / "HIPN" / "concepts" / "core12", vault / "HIPN" / "concepts" / "key-terms"]
stems = {p.stem.casefold() for p in vault.rglob("*.md") if "HIPN\\concepts\\" not in str(p)}
files = sorted(p for root in draft_roots for p in root.rglob("*.md"))
missing = []
section_errors = []
link_count = 0

for path in files:
    text = path.read_text(encoding="utf-8")
    if text.count("## В трилогии") != 1 or text.count("## Чем не является") != 1:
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
raise SystemExit(1 if section_errors or missing or len(files) != 23 else 0)
