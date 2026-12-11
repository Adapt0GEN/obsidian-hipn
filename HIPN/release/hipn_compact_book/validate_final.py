from pathlib import Path
import re

from pypdf import PdfReader

base = Path(__file__).resolve().parent
md_path = base / "HIPN_compact_book.md"
pdf_path = base / "HIPN_compact_book.pdf"
markdown = md_path.read_text(encoding="utf-8")
reader = PdfReader(pdf_path)
pages = [page.extract_text() or "" for page in reader.pages]
text = "\n".join(pages)
normalized = re.sub(r"\s+", " ", text)
headings = re.findall(r"^## (Глава \d+\..+)$", markdown, flags=re.MULTILINE)


def flatten_outline(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten_outline(item))
        else:
            result.append(item)
    return result


outline = flatten_outline(reader.outline)
empty_pages = [index for index, value in enumerate(pages, 1) if not value.strip()]
short_pages = [(index, len(value.strip())) for index, value in enumerate(pages, 1) if len(value.strip()) < 120]
missing_headings = [heading for heading in headings if heading not in normalized]
markers = [
    "Дата: 05.12",
    "Пн. Утро: ровно.",
    "Э1, вторник",
    "Э2, четверг",
    "Э3, суббота",
    "Э4, пятница",
    "Э5, созвон",
    "Э6, четверг",
    "Э7, среда",
]
marker_pages = {
    marker: [index for index, value in enumerate(pages, 1) if marker in value]
    for marker in markers
}
table_pages = [index for index, value in enumerate(pages, 1) if "Типовой сбой" in value]

assert len(reader.pages) == 160
assert reader.metadata.title == "HIPN. Узел, сеть, практика"
assert reader.metadata.author == "Проект HIPN"
assert len(headings) == 39 and len(set(headings)) == 39
assert not missing_headings, missing_headings
assert len(outline) == 46
assert not empty_pages, empty_pages
assert "�" not in text and "�" not in markdown
assert len(re.findall(r"[А-Яа-яЁё]", text)) > 150_000
assert pdf_path.read_bytes().count(b"/FontFile2") > 0
assert all(len(locations) == 1 for locations in marker_pages.values()), marker_pages
assert 42 in table_pages, table_pages
assert "Содержание" in pages[3] and "ЧАСТЬ ПЕРВАЯ" in pages[5]

print("Markdown:", md_path.stat().st_size, "байт;", len(markdown), "символов")
print("PDF:", pdf_path.stat().st_size, "байт;", len(reader.pages), "страниц")
print("Метаданные:", reader.metadata.title, "/", reader.metadata.author)
print("Извлечено текста:", len(text), "символов")
print("Кириллица:", len(re.findall(r"[А-Яа-яЁё]", text)))
print("Глав:", len(headings), "; пропущено:", len(missing_headings))
print("Навигация:", len(outline), "пунктов")
print("Пустые страницы:", empty_pages)
print("Короткие страницы:", short_pages)
print("Встроенные TrueType-шрифты:", pdf_path.read_bytes().count(b"/FontFile2"))
print("Страница таблицы уровней:", table_pages)
print("Страницы примеров:")
for marker, locations in marker_pages.items():
    print(f"  {marker} -> {locations[0]}")
print("ПРОВЕРКА ПРОЙДЕНА")
