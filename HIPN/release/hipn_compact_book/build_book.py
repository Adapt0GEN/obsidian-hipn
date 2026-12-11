from pathlib import Path
import html
import os
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A5
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    HRFlowable,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.platypus.tableofcontents import TableOfContents

BASE = Path(__file__).resolve().parent
SOURCE = BASE / "HIPN_compact_book.md"
OUTPUT = BASE / "HIPN_compact_book.pdf"

FONT_REGULAR_PATH = os.environ["DAIMON_CJK_FONT_REGULAR"]
FONT_BOLD_PATH = os.environ["DAIMON_CJK_FONT_BOLD"]
FONT_REGULAR = "HIPNSans"
FONT_BOLD = "HIPNSans-Bold"

pdfmetrics.registerFont(TTFont(FONT_REGULAR, FONT_REGULAR_PATH))
pdfmetrics.registerFont(TTFont(FONT_BOLD, FONT_BOLD_PATH))
pdfmetrics.registerFontFamily(
    FONT_REGULAR,
    normal=FONT_REGULAR,
    bold=FONT_BOLD,
    italic=FONT_REGULAR,
    boldItalic=FONT_BOLD,
)

PAGE_WIDTH, PAGE_HEIGHT = A5
LEFT = 18 * mm
RIGHT = 17 * mm
TOP = 20 * mm
BOTTOM = 18 * mm
CONTENT_WIDTH = PAGE_WIDTH - LEFT - RIGHT

NAVY = colors.HexColor("#172B3A")
NAVY_SOFT = colors.HexColor("#294657")
TEAL = colors.HexColor("#2E8C82")
TEAL_LIGHT = colors.HexColor("#DCECE7")
PAPER = colors.HexColor("#FCFBF8")
PAPER_ALT = colors.HexColor("#F3F0E9")
INK = colors.HexColor("#20272B")
MUTED = colors.HexColor("#657178")
RULE = colors.HexColor("#D8DDD9")
WHITE = colors.HexColor("#FFFFFF")


def style(name, **kwargs):
    defaults = dict(
        fontName=FONT_REGULAR,
        fontSize=9.35,
        leading=13.9,
        textColor=INK,
        alignment=TA_LEFT,
        spaceAfter=6.5,
        allowWidows=0,
        allowOrphans=0,
    )
    defaults.update(kwargs)
    return ParagraphStyle(name, **defaults)


STYLES = {
    "body": style("BookBody"),
    "front_heading": style(
        "FrontHeading",
        fontName=FONT_BOLD,
        fontSize=21,
        leading=25,
        textColor=NAVY,
        spaceBefore=3 * mm,
        spaceAfter=8 * mm,
        keepWithNext=True,
    ),
    "part": style(
        "PartHeading",
        fontName=FONT_BOLD,
        fontSize=21,
        leading=25,
        textColor=NAVY,
        spaceBefore=12 * mm,
        spaceAfter=5 * mm,
        keepWithNext=True,
    ),
    "chapter": style(
        "ChapterHeading",
        fontName=FONT_BOLD,
        fontSize=17,
        leading=21,
        textColor=NAVY,
        spaceBefore=2 * mm,
        spaceAfter=7 * mm,
        keepWithNext=True,
    ),
    "section": style(
        "SectionHeading",
        fontName=FONT_BOLD,
        fontSize=11.2,
        leading=14.2,
        textColor=NAVY_SOFT,
        spaceBefore=11,
        spaceAfter=5,
        keepWithNext=True,
    ),
    "bullet": style(
        "BookBullet",
        leftIndent=14,
        bulletIndent=1,
        spaceAfter=3.5,
    ),
    "number": style(
        "BookNumber",
        leftIndent=17,
        bulletIndent=1,
        spaceAfter=4,
    ),
    "quote": style(
        "BookQuote",
        fontSize=9.5,
        leading=14,
        textColor=NAVY_SOFT,
        spaceAfter=0,
    ),
    "code": style(
        "BookCode",
        fontSize=7.25,
        leading=10.3,
        textColor=NAVY_SOFT,
        spaceAfter=0,
        allowWidows=1,
        allowOrphans=1,
    ),
    "table": style(
        "BookTableCell",
        fontSize=7.2,
        leading=9.9,
        spaceAfter=0,
        allowWidows=1,
        allowOrphans=1,
    ),
    "table_header": style(
        "BookTableHeader",
        fontName=FONT_BOLD,
        fontSize=7.25,
        leading=10,
        textColor=WHITE,
        spaceAfter=0,
        allowWidows=1,
        allowOrphans=1,
    ),
    "cover_title": style(
        "CoverTitle",
        fontName=FONT_BOLD,
        fontSize=47,
        leading=49,
        textColor=WHITE,
        spaceAfter=4 * mm,
    ),
    "cover_subtitle": style(
        "CoverSubtitle",
        fontName=FONT_BOLD,
        fontSize=18,
        leading=23,
        textColor=colors.HexColor("#D9F0E9"),
        spaceAfter=7 * mm,
    ),
    "cover_description": style(
        "CoverDescription",
        fontSize=10.2,
        leading=15,
        textColor=colors.HexColor("#E8EEF0"),
        spaceAfter=0,
    ),
    "cover_author": style(
        "CoverAuthor",
        fontName=FONT_BOLD,
        fontSize=10.2,
        leading=14,
        textColor=WHITE,
        spaceAfter=1.5 * mm,
    ),
    "cover_edition": style(
        "CoverEdition",
        fontSize=8.7,
        leading=12,
        textColor=colors.HexColor("#BFD0D5"),
        spaceAfter=0,
    ),
}


def set_metadata(canvas):
    canvas.setTitle("HIPN. Узел, сеть, практика")
    canvas.setAuthor("Проект HIPN")
    canvas.setSubject("Трилогия о внимании, состоянии и влиянии среды")


def draw_cover(canvas, doc):
    canvas.saveState()
    set_metadata(canvas)
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=1, stroke=0)
    canvas.setFillColor(TEAL)
    canvas.rect(0, PAGE_HEIGHT - 7 * mm, PAGE_WIDTH, 7 * mm, fill=1, stroke=0)

    nodes = [
        (0.68, 0.88, 2.5),
        (0.82, 0.91, 4.0),
        (0.91, 0.80, 2.7),
        (0.75, 0.76, 3.2),
        (0.88, 0.67, 2.0),
        (0.62, 0.68, 2.2),
    ]
    points = [(PAGE_WIDTH * x, PAGE_HEIGHT * y, r) for x, y, r in nodes]
    canvas.setStrokeColor(colors.HexColor("#4F7B83"))
    canvas.setLineWidth(0.65)
    for a, b in ((0, 1), (1, 2), (0, 3), (3, 2), (3, 4), (3, 5), (5, 4)):
        x1, y1, _ = points[a]
        x2, y2, _ = points[b]
        canvas.line(x1, y1, x2, y2)
    for index, (x, y, radius) in enumerate(points):
        canvas.setFillColor(TEAL if index in (1, 3) else colors.HexColor("#73989E"))
        canvas.circle(x, y, radius, fill=1, stroke=0)

    canvas.setStrokeColor(colors.HexColor("#52717D"))
    canvas.setLineWidth(0.5)
    canvas.line(20 * mm, 24 * mm, PAGE_WIDTH - 20 * mm, 24 * mm)
    canvas.restoreState()


def draw_body(canvas, doc):
    canvas.saveState()
    set_metadata(canvas)
    canvas.setFillColor(PAPER)
    canvas.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=1, stroke=0)
    canvas.setFont(FONT_BOLD, 6.8)
    canvas.setFillColor(NAVY_SOFT)
    canvas.drawString(LEFT, PAGE_HEIGHT - 10.5 * mm, "HIPN")
    canvas.setFont(FONT_REGULAR, 6.6)
    canvas.setFillColor(MUTED)
    canvas.drawRightString(PAGE_WIDTH - RIGHT, PAGE_HEIGHT - 10.5 * mm, "УЗЕЛ  ·  СЕТЬ  ·  ПРАКТИКА")
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.45)
    canvas.line(LEFT, PAGE_HEIGHT - 13 * mm, PAGE_WIDTH - RIGHT, PAGE_HEIGHT - 13 * mm)
    canvas.line(LEFT, 12.5 * mm, PAGE_WIDTH - RIGHT, 12.5 * mm)
    canvas.setFont(FONT_REGULAR, 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawCentredString(PAGE_WIDTH / 2, 8.2 * mm, str(doc.page))
    canvas.restoreState()


class BookDocTemplate(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if not isinstance(flowable, Paragraph) or not hasattr(flowable, "_toc_level"):
            return
        level = flowable._toc_level
        text = flowable._toc_text
        key = flowable._bookmark_name
        self.canv.bookmarkPage(key)
        self.canv.addOutlineEntry(text, key, level=level, closed=False)
        self.notify("TOCEntry", (level, text, self.page, key))


def inline_markdown(text):
    value = html.escape(text.strip(), quote=False)
    value = re.sub(
        r"`([^`]+)`",
        rf'<font name="{FONT_REGULAR}" color="#2E6F69">\1</font>',
        value,
    )
    value = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", value)
    value = re.sub(r"(?<!\*)\*([^*\n]+?)\*(?!\*)", r"<i>\1</i>", value)
    return value


def paragraph_text(lines):
    return "<br/>".join(inline_markdown(line.rstrip().rstrip("  ")) for line in lines)


def is_special(line):
    stripped = line.strip()
    return bool(
        not stripped
        or stripped.startswith("#")
        or stripped.startswith("```")
        or stripped.startswith("|")
        or stripped.startswith(">")
        or stripped == "---"
        or re.match(r"^\s*-\s+", line)
        or re.match(r"^\s*\d+\.\s+", line)
    )


def split_table_row(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def is_delimiter_row(cells):
    return all(bool(re.fullmatch(r":?-{3,}:?", cell.replace(" ", ""))) for cell in cells)


def table_widths(rows):
    if rows[0] == ["Этаж", "Уровень", "Что делает", "Типовой сбой"]:
        return [12 * mm, 24 * mm, 39 * mm, CONTENT_WIDTH - 75 * mm]
    count = len(rows[0])
    lengths = []
    for column in range(count):
        maximum = max(len(re.sub(r"[*_`]", "", row[column])) for row in rows)
        lengths.append(max(7, min(maximum, 34)))
    total = sum(lengths)
    widths = [CONTENT_WIDTH * value / total for value in lengths]
    minimum = 12 * mm
    for index, width in enumerate(widths):
        if width >= minimum:
            continue
        deficit = minimum - width
        widths[index] = minimum
        donors = [i for i, value in enumerate(widths) if i != index and value > minimum]
        available = sum(widths[i] - minimum for i in donors)
        if available > 0:
            for donor in donors:
                widths[donor] -= deficit * (widths[donor] - minimum) / available
    return widths


def make_table(raw_lines):
    rows = [split_table_row(line) for line in raw_lines]
    rows = [row for row in rows if not is_delimiter_row(row)]
    assert rows and all(len(row) == len(rows[0]) for row in rows), raw_lines
    data = []
    for row_index, row in enumerate(rows):
        cell_style = STYLES["table_header"] if row_index == 0 else STYLES["table"]
        data.append([Paragraph(inline_markdown(cell), cell_style) for cell in row])
    table = Table(data, colWidths=table_widths(rows), repeatRows=1, hAlign="LEFT", splitByRow=1)
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY_SOFT),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [PAPER, PAPER_ALT]),
                ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("GRID", (0, 0), (-1, -1), 0.35, RULE),
                ("LINEBELOW", (0, 0), (-1, 0), 1.1, TEAL),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    return table


def make_quote(lines):
    content = [re.sub(r"^\s*>\s?", "", line) for line in lines]
    paragraph = Paragraph(paragraph_text(content), STYLES["quote"])
    table = Table([[paragraph]], colWidths=[CONTENT_WIDTH], hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), TEAL_LIGHT),
                ("LINEBEFORE", (0, 0), (0, -1), 2.2, TEAL),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return table


def make_code(lines):
    paragraphs = []
    for line in lines:
        leading = len(line) - len(line.lstrip(" "))
        content = "&nbsp;" * leading + html.escape(line.lstrip(" "))
        paragraphs.append(Paragraph(content or "&nbsp;", STYLES["code"]))
    table = Table([[paragraphs]], colWidths=[CONTENT_WIDTH], hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), PAPER_ALT),
                ("LINEBEFORE", (0, 0), (0, -1), 1.4, colors.HexColor("#9BAFAF")),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return table


def build_story(markdown):
    story = [
        Spacer(1, 34 * mm),
        Paragraph("HIPN", STYLES["cover_title"]),
        Paragraph("Узел, сеть, практика", STYLES["cover_subtitle"]),
        HRFlowable(width=32 * mm, thickness=1.4, color=TEAL, spaceAfter=6 * mm, hAlign="LEFT"),
        Paragraph("Трилогия о внимании,<br/>состоянии и влиянии среды", STYLES["cover_description"]),
        Spacer(1, 50 * mm),
        Paragraph("Проект HIPN", STYLES["cover_author"]),
        Paragraph("Читательская редакция", STYLES["cover_edition"]),
        NextPageTemplate("body"),
        PageBreak(),
    ]
    lines = markdown.splitlines()
    i = lines.index("# О чём эта книга")
    heading_number = 0

    def add_page_break():
        if story and not isinstance(story[-1], PageBreak):
            story.append(PageBreak())

    def heading(text, level, paragraph_style):
        nonlocal heading_number
        heading_number += 1
        paragraph = Paragraph(inline_markdown(text), paragraph_style)
        paragraph._toc_level = level
        paragraph._toc_text = re.sub(r"[*_`]", "", text)
        paragraph._bookmark_name = f"heading-{heading_number:02d}"
        return paragraph

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue

        if stripped == "# СОДЕРЖАНИЕ":
            add_page_break()
            story.append(Paragraph("Содержание", STYLES["front_heading"]))
            toc = TableOfContents()
            toc.levelStyles = [
                style(
                    "TOCPart",
                    fontName=FONT_BOLD,
                    fontSize=8.8,
                    leading=12.8,
                    textColor=NAVY,
                    leftIndent=0,
                    firstLineIndent=0,
                    rightIndent=18,
                    spaceBefore=4,
                    spaceAfter=1,
                ),
                style(
                    "TOCChapter",
                    fontSize=8.0,
                    leading=11.2,
                    textColor=INK,
                    leftIndent=12,
                    firstLineIndent=0,
                    rightIndent=18,
                    spaceBefore=0,
                    spaceAfter=0,
                ),
            ]
            toc.dotsMinLevel = 0
            story.append(toc)
            i += 1
            while i < len(lines) and not lines[i].startswith("# ЧАСТЬ "):
                i += 1
            continue

        if stripped.startswith("# "):
            title = stripped[2:].strip()
            add_page_break()
            if title.startswith("ЧАСТЬ "):
                story.append(heading(title, 0, STYLES["part"]))
                story.append(HRFlowable(width=28 * mm, thickness=1.6, color=TEAL, spaceAfter=6 * mm, hAlign="LEFT"))
            elif title.startswith("ПРИЛОЖЕНИЕ") or title.startswith("ПЯТЬ ВОПРОСОВ"):
                story.append(heading(title, 0, STYLES["part"]))
                story.append(HRFlowable(width=28 * mm, thickness=1.6, color=TEAL, spaceAfter=6 * mm, hAlign="LEFT"))
            else:
                story.append(heading(title, 0, STYLES["front_heading"]))
            i += 1
            continue

        if stripped.startswith("## "):
            title = stripped[3:].strip()
            if title.startswith("Глава "):
                add_page_break()
                story.append(heading(title, 1, STYLES["chapter"]))
                story.append(HRFlowable(width=18 * mm, thickness=1.2, color=TEAL, spaceAfter=5 * mm, hAlign="LEFT"))
            else:
                story.append(Paragraph(inline_markdown(title), STYLES["section"]))
            i += 1
            continue

        if stripped.startswith("### "):
            title = stripped[4:].strip()
            story.append(Paragraph(inline_markdown(title), STYLES["section"]))
            i += 1
            continue

        if stripped.startswith("```"):
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            assert i < len(lines), "Незакрытый блок кода"
            i += 1
            story.append(make_code(code_lines))
            story.append(Spacer(1, 2.2 * mm))
            continue

        if stripped.startswith("|"):
            table_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                table_lines.append(lines[i])
                i += 1
            story.append(make_table(table_lines))
            story.append(Spacer(1, 2.2 * mm))
            continue

        if stripped.startswith(">"):
            quote_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i])
                i += 1
            story.append(make_quote(quote_lines))
            story.append(Spacer(1, 2 * mm))
            continue

        bullet_match = re.match(r"^(\s*)-\s+(.+)$", line)
        if bullet_match:
            depth = min(len(bullet_match.group(1)) // 3, 2)
            bullet_style = ParagraphStyle(
                f"BulletDepth{depth}",
                parent=STYLES["bullet"],
                leftIndent=14 + depth * 13,
                bulletIndent=1 + depth * 13,
            )
            story.append(Paragraph(inline_markdown(bullet_match.group(2)), bullet_style, bulletText="•"))
            i += 1
            continue

        number_match = re.match(r"^(\s*)(\d+)\.\s+(.+)$", line)
        if number_match:
            depth = min(len(number_match.group(1)) // 3, 2)
            number_style = ParagraphStyle(
                f"NumberDepth{depth}",
                parent=STYLES["number"],
                leftIndent=17 + depth * 13,
                bulletIndent=1 + depth * 13,
            )
            story.append(
                Paragraph(
                    inline_markdown(number_match.group(3)),
                    number_style,
                    bulletText=number_match.group(2) + ".",
                )
            )
            i += 1
            continue

        if stripped == "---":
            story.append(HRFlowable(width="100%", thickness=0.55, color=RULE, spaceBefore=7, spaceAfter=9))
            i += 1
            continue

        paragraph_lines = [line]
        i += 1
        while i < len(lines) and not is_special(lines[i]):
            paragraph_lines.append(lines[i])
            i += 1
        story.append(Paragraph(paragraph_text(paragraph_lines), STYLES["body"]))

    return story


def main():
    markdown = SOURCE.read_text(encoding="utf-8")
    assert markdown.count("```") % 2 == 0
    assert len(re.findall(r"(?m)^## Глава \d+\.", markdown)) == 39
    story = build_story(markdown)

    doc = BookDocTemplate(
        str(OUTPUT),
        pagesize=A5,
        leftMargin=LEFT,
        rightMargin=RIGHT,
        topMargin=TOP,
        bottomMargin=BOTTOM,
        pageCompression=1,
        allowSplitting=1,
    )
    cover_frame = Frame(20 * mm, 18 * mm, PAGE_WIDTH - 40 * mm, PAGE_HEIGHT - 36 * mm, id="cover", showBoundary=0)
    body_frame = Frame(LEFT, BOTTOM, CONTENT_WIDTH, PAGE_HEIGHT - TOP - BOTTOM, id="body", showBoundary=0)
    doc.addPageTemplates(
        [
            PageTemplate(id="cover", frames=[cover_frame], onPage=draw_cover, pagesize=A5),
            PageTemplate(id="body", frames=[body_frame], onPage=draw_body, pagesize=A5),
        ]
    )
    doc.multiBuild(story, maxPasses=12)
    assert OUTPUT.is_file() and OUTPUT.stat().st_size > 50_000
    print(f"Создан файл: {OUTPUT.name}")
    print(f"Размер: {OUTPUT.stat().st_size} байт")
    print(f"Страниц: {doc.page}")
    print(f"Точек оглавления: {sum(1 for item in story if isinstance(item, Paragraph) and hasattr(item, '_toc_level'))}")


if __name__ == "__main__":
    main()
