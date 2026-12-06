from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
LINK_RE = re.compile(r"\[\[([^\]]+)\]\]")


def without_suffix(path: str) -> str:
    return path[:-3] if path.casefold().endswith(".md") else path


def main() -> int:
    parser = argparse.ArgumentParser(description="Проверка внутренних wiki-ссылок Markdown")
    parser.add_argument("--roots", nargs="+", default=["."], help="Каталоги относительно корня проекта")
    args = parser.parse_args()

    all_files = sorted(
        path for path in ROOT.rglob("*.md")
        if ".git" not in path.parts and "_archive" not in path.parts
    )
    by_stem: dict[str, list[Path]] = defaultdict(list)
    by_relative: dict[str, Path] = {}
    for path in all_files:
        relative = path.relative_to(ROOT).as_posix()
        by_stem[path.stem.casefold()].append(path)
        by_relative[without_suffix(relative).casefold()] = path

    selected: set[Path] = set()
    for item in args.roots:
        candidate = (ROOT / item).resolve()
        if not candidate.is_relative_to(ROOT) or not candidate.exists():
            parser.error(f"Недоступный корень: {item}")
        if candidate.is_file() and candidate.suffix.casefold() == ".md":
            selected.add(candidate)
        elif candidate.is_dir():
            selected.update(path for path in all_files if path.is_relative_to(candidate))

    broken: list[tuple[str, int, str]] = []
    checked = 0
    for source in sorted(selected):
        text = source.read_text(encoding="utf-8")
        for line_number, line in enumerate(text.splitlines(), 1):
            for match in LINK_RE.finditer(line):
                raw = match.group(1)
                target = raw.split("|", 1)[0].split("#", 1)[0].strip()
                if not target or target in {"...", "…"}:
                    continue
                checked += 1
                normalized = target.replace("\\", "/").strip("/")
                if "/" in normalized:
                    key = without_suffix(normalized).casefold()
                    resolved = by_relative.get(key)
                    if resolved is None:
                        local = (source.parent / normalized).resolve()
                        if local.suffix.casefold() != ".md":
                            local = local.with_suffix(".md")
                        resolved = local if local in all_files else None
                    found = [resolved] if resolved is not None else []
                else:
                    found = by_stem.get(normalized.casefold(), [])
                if not found:
                    broken.append((source.relative_to(ROOT).as_posix(), line_number, target))

    print(f"Файлов проверено: {len(selected)}")
    print(f"Внутренних ссылок проверено: {checked}")
    print(f"Битых ссылок: {len(broken)}")
    for source, line_number, target in broken:
        print(f"{source}:{line_number} -> {target}")
    return 1 if broken else 0


if __name__ == "__main__":
    raise SystemExit(main())
