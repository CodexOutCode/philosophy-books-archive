#!/usr/bin/env python3
"""Make a visual contact sheet of PDF scan pages. Not OCR or edition verification.

Example:
 python scan_contact_sheet.py --pdf ./AAIII-1904.pdf --output ./pages \
     --start 185 --end 225 --label AAIII1904_CANDIDATE
 python scan_contact_sheet.py --pdf ./AAIII-1904.pdf --output ./pages \
     --start 185 --end 225 --select 200 --label AAIII1904_CANDIDATE

Never assume PDF scan #200 equals printed page 200.
Requires: pip install pymupdf pillow. Run locally; no GitHub Actions.
"""
from __future__ import annotations

import argparse
from pathlib import Path


def arguments() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--pdf", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--start", type=int, default=1, help="PDF scan page (1-based)")
    p.add_argument("--end", type=int, help="inclusive PDF scan page (1-based)")
    p.add_argument("--select", type=int, help="export this PDF scan at 220dpi")
    p.add_argument("--label", default="UNVERIFIED_EDITION")
    p.add_argument("--columns", type=int, default=4)
    return p.parse_args()


def main() -> None:
    try:
        import fitz
        from PIL import Image, ImageDraw
    except ImportError as exc:
        raise SystemExit("Install with: python -m pip install pymupdf pillow") from exc

    a = arguments()
    if not a.pdf.is_file():
        raise SystemExit(f"PDF not found: {a.pdf}")
    if a.columns < 1 or a.columns > 8:
        raise SystemExit("--columns must be 1..8")
    with fitz.open(a.pdf) as doc:
        if not doc.is_pdf or doc.needs_pass:
            raise SystemExit("Input must be an unlocked PDF")
        end = a.end if a.end is not None else min(doc.page_count, a.start + 39)
        if a.start < 1 or end < a.start or end > doc.page_count:
            raise SystemExit(f"Invalid PDF page range 1..{doc.page_count}: {a.start}..{end}")
        if end - a.start + 1 > 120:
            raise SystemExit("At most 120 PDF scan pages per contact sheet")
        if a.select is not None and not (1 <= a.select <= doc.page_count):
            raise SystemExit(f"--select must be in 1..{doc.page_count}")
        a.output.mkdir(parents=True, exist_ok=True)
        tile_w, tile_h, banner_h = 205, 325, 40
        pages = list(range(a.start, end + 1))
        rows = (len(pages) + a.columns - 1) // a.columns
        sheet = Image.new("RGB", (tile_w * a.columns, tile_h * rows), "white")
        draw = ImageDraw.Draw(sheet)
        for n, pdf_no in enumerate(pages):
            page = doc.load_page(pdf_no - 1)
            pix = page.get_pixmap(
                matrix=fitz.Matrix(0.43, 0.43), colorspace=fitz.csRGB, alpha=False
            )
            thumb = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            thumb.thumbnail(
                (tile_w - 12, tile_h - banner_h - 12), Image.Resampling.LANCZOS
            )
            x, y = (n % a.columns) * tile_w, (n // a.columns) * tile_h
            sheet.paste(thumb, (x + (tile_w - thumb.width) // 2, y + banner_h + 3))
            draw.text((x + 6, y + 7), f"PDF scan #{pdf_no}", fill="black")
            draw.text((x + 6, y + 23), "PRINTED PAGE: verify by eye", fill="black")
        contact = a.output / f"contact_pdf_{a.start:04d}_{end:04d}.jpg"
        sheet.save(contact, quality=86)
        print(f"Contact sheet: {contact} ({len(pages)} scans; label={a.label})")
        if a.select is not None:
            page = doc.load_page(a.select - 1)
            pix = page.get_pixmap(
                matrix=fitz.Matrix(220 / 72, 220 / 72),
                colorspace=fitz.csRGB,
                alpha=False,
            )
            output = a.output / f"pdf_scan_{a.select:04d}_UNVERIFIED_PRINT_PAGE.png"
            pix.save(output)
            print(f"Selected: {output} (printed page and edition NOT verified)")
        print("STOP: manually verify title-page edition/year, print page, and copy ID.")


if __name__ == "__main__":
    main()
