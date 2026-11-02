#!/usr/bin/env python3
"""Fetch candidate historical page images directly from Digilib Scaler.

BBAW's confirmed servlet context is /digitallibrary/servlet/Scaler.\nDigilib's `cont` means contrast, NOT content type. Use `mo=fit,jpg,errcode`.\nThis does NOT confirm historical edition or printed page. `pn` is a sorted
image-index, not Kant's B pagination. No OCR or Actions/CI.

Example:
 python fetch_digilib.py --base https://digilib.bbaw.de/digitallibrary \
    --fn /silo10/KANT/CrvB_1787/ --start 1 --end 12 --out ./kantB
"""
from __future__ import annotations
import argparse
import hashlib
import json
import urllib.error
import urllib.parse
import urllib.request
from io import BytesIO
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="https://digilib.bbaw.de/digitallibrary")
    parser.add_argument("--fn", required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--width", type=int, default=1200)
    parser.add_argument("--height", type=int, default=1800)
    parser.add_argument("--timeout", type=int, default=15)\n    parser.add_argument("--dry-run", action="store_true", help="print generated URLs, no network")
    args = parser.parse_args()
    if (not args.base.startswith("https://") or args.start < 1 or
            args.end < args.start or args.end - args.start > 39 or
            args.width < 300 or args.height < 300):
        parser.error("Require HTTPS, pn range <=40, size >=300")
    try:
        from PIL import Image
    except ImportError as exc:
        raise SystemExit("Install Pillow: python -m pip install pillow") from exc
    args.out.mkdir(parents=True, exist_ok=True)
    records = []
    for pn in range(args.start, args.end + 1):
        query = urllib.parse.urlencode({
            "fn": args.fn, "pn": pn, "dw": args.width,
            "dh": args.height, "mo": "fit,jpg,errcode"})
        url = args.base.rstrip("/") + "/servlet/Scaler?" + query
        if args.dry_run:\n            print(url)\n            continue\n        rec = {"pn": pn, "url": url, "edition_verified": False,
               "printed_page_verified": False, "status": "BLOCKED"}
        try:
            request = urllib.request.Request(
                url, headers={"User-Agent": "Academic facsimile verification/1.0"})
            with urllib.request.urlopen(request, timeout=args.timeout) as response:
                mime = response.headers.get_content_type()
                data = response.read(12_000_001)
            if len(data) > 12_000_000 or not mime.startswith("image/"):
                raise ValueError("Not a bounded image response")
            candidate = Image.open(BytesIO(data))
            candidate.verify()
            candidate = Image.open(BytesIO(data))
            if candidate.width < 300 or candidate.height < 300:
                raise ValueError("Possibly an error-image response")
            filename = f"digilib_pn_{pn:04d}_UNVERIFIED_PRINT_PAGE.{candidate.format.lower()}"
            (args.out / filename).write_bytes(data)
            rec.update({"status": "RETRIEVED_IMAGE_UNVERIFIED",
                        "filename": filename, "mime": mime,
                        "sha256": hashlib.sha256(data).hexdigest(),
                        "width": candidate.width, "height": candidate.height})
        except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
            rec["error"] = str(exc)[:220]
        records.append(rec)
        print(pn, rec["status"])
    if args.dry_run:\n        print("DRY RUN ONLY; no images retrieved; target status BLOCKED")\n        return\n    report = args.out / f"manifest_pn_{args.start:04d}_{args.end:04d}.json"
    report.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n",
                      encoding="utf-8")
    print("Access log:", report)
    print("Verify title leaf, original edition, holding and printed number by EYE.")


if __name__ == "__main__":
    main()
