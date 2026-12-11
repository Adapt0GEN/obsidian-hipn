from pathlib import Path
from PIL import Image, ImageDraw

base = Path(__file__).resolve().parent / "pdf-qa-final"
pages = sorted(base.glob("page-*.png"))
per_sheet = 42
columns = 6
thumb_width = 150
thumb_height = 212
label_height = 22
gap = 12
rows = 7
sheet_width = columns * thumb_width + (columns + 1) * gap
sheet_height = rows * (thumb_height + label_height) + (rows + 1) * gap

for sheet_number, start in enumerate(range(0, len(pages), per_sheet), 1):
    sheet = Image.new("RGB", (sheet_width, sheet_height), "#D6D9D8")
    draw = ImageDraw.Draw(sheet)
    for slot, path in enumerate(pages[start:start + per_sheet]):
        row, column = divmod(slot, columns)
        x = gap + column * (thumb_width + gap)
        y = gap + row * (thumb_height + label_height + gap)
        with Image.open(path) as image:
            image = image.convert("RGB")
            image.thumbnail((thumb_width, thumb_height), Image.Resampling.LANCZOS)
            sheet.paste(image, (x, y))
        page_number = start + slot + 1
        draw.text((x, y + thumb_height + 3), f"Page {page_number}", fill="#172B3A")
    target = base / f"contact-sheet-{sheet_number}.jpg"
    sheet.save(target, quality=84, optimize=True)
    print(target.name, target.stat().st_size, sheet.size)
    assert target.stat().st_size < 3_000_000
