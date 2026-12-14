"""Write a CSV copy of every sheet in every Excel workbook in the repo.

GitHub can't show .xlsx files, but it shows .csv files as tables. For a
workbook "04 Methods/Book.xlsx" each sheet is written to
"04 Methods/Book (CSV)/<sheet name>.csv". Values are copied as Excel last
saved them (formulas give their saved result). Copies of sheets that no
longer exist are removed.
"""
import csv
import datetime
import pathlib
import re

import openpyxl

ROOT = pathlib.Path(__file__).resolve().parents[2]
SKIP_DIRS = {".git", ".github", ".obsidian", ".copilot", ".claude", ".pandoc", ".opencode", ".trash"}


def cell_text(value):
    if value is None:
        return ""
    if isinstance(value, datetime.datetime):
        return value.date().isoformat() if value.time() == datetime.time() else value.isoformat(sep=" ")
    if isinstance(value, datetime.date):
        return value.isoformat()
    return str(value)


def safe_name(name):
    return re.sub(r'[<>:"/\\|?*]', "_", name).strip() or "Sheet"


def convert(book):
    out_dir = book.with_name(f"{book.stem} (CSV)")
    out_dir.mkdir(exist_ok=True)
    wb = openpyxl.load_workbook(book, data_only=True, read_only=True)
    written = set()
    for ws in wb.worksheets:
        rows = [[cell_text(v) for v in row] for row in ws.iter_rows(values_only=True)]
        while rows and not any(rows[-1]):
            rows.pop()
        width = max((max((i + 1 for i, v in enumerate(r) if v), default=0) for r in rows), default=0)
        target = out_dir / f"{safe_name(ws.title)}.csv"
        with target.open("w", newline="", encoding="utf-8") as fh:
            csv.writer(fh).writerows(r[:width] for r in rows)
        written.add(target.name)
    wb.close()
    for old in out_dir.glob("*.csv"):
        if old.name not in written:
            old.unlink()
    print(f"{book.relative_to(ROOT)} -> {out_dir.relative_to(ROOT)}/ ({len(written)} sheets)")


def main():
    for book in sorted(ROOT.rglob("*.xlsx")):
        rel = book.relative_to(ROOT)
        if book.name.startswith("~$") or any(part in SKIP_DIRS for part in rel.parts):
            continue
        convert(book)


if __name__ == "__main__":
    main()
