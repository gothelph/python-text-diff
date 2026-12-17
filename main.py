"""Сравнить два текстовых файла построчно."""

import argparse
from difflib import unified_diff
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Сравнение двух текстовых файлов")
    parser.add_argument("before", type=Path, metavar="ДО")
    parser.add_argument("after", type=Path, metavar="ПОСЛЕ")
    parser.add_argument("--context", type=int, default=3, help="число соседних строк")
    args = parser.parse_args()
    if args.context < 0:
        parser.error("Число строк контекста не может быть отрицательным.")

    try:
        old_lines = args.before.read_text(encoding="utf-8-sig").splitlines()
        new_lines = args.after.read_text(encoding="utf-8-sig").splitlines()
    except (OSError, UnicodeError) as exc:
        parser.exit(1, f"Не удалось прочитать файл: {exc}\n")

    if old_lines == new_lines:
        print("Тексты совпадают.")
        return

    diff = unified_diff(
        old_lines,
        new_lines,
        fromfile=args.before.name,
        tofile=args.after.name,
        n=args.context,
        lineterm="",
    )
    for line in diff:
        print(line)


if __name__ == "__main__":
    main()
