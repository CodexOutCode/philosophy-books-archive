#!/usr/bin/env python3
"""Probe original scans through Internet Archive IIIF v2/v3 (no OCR, no D3 automation).

Examples:
  python ia_iiif_print_probe.py --self-test
  python ia_iiif_print_probe.py --item grundlegungzurm01kantgoog --inspect
  python ia_iiif_print_probe.py --item grundlegungzurm00vorlgoog --indices 90 91 92 --download
  python ia_iiif_print_probe.py --item grundlegungzurm01kantgoog --anchor-index 30 --anchor-print-page 25 --printed-pages 80 83 84 --download
The --indices are ZERO-BASED CANVAS SEQUENCE INDICES, NOT PRINTED PAGE NUMBERS.
The example anchor is illustrative only; verify any anchor against original print pixels.
"""
import argparse
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen

LIMIT_JSON = 12_000_000
LIMIT_IMAGE = 24_000_000
KNOWN_ITEMS = {"grundlegungzurm01kantgoog": 1786,
               "grundlegungzurm00vorlgoog": 1785}


def get(url, limit):
    u = urlparse(url)
    if u.scheme != "https" or not u.hostname:
        raise ValueError("HTTPS required")
    with urlopen(Request(url, headers={"User-Agent": "Scholarly-Facsimile-Verification/1.0"}),
                 timeout=24) as response:
        blob = response.read(limit + 1)
    if len(blob) > limit:
        raise ValueError("Resource exceeds size limit")
    return blob


def read_manifest(item, preferred="auto"):
    """Fetch v3 first, then v2 if needed. Exact attempted URLs appear in failures.

    A successful manifest must contain Canvas objects. Merely returning HTTP 200
    or a JSON error document does not qualify as obtaining book images.
    """
    if item not in KNOWN_ITEMS:
        raise ValueError("Unknown item; review physical source identity first")
    versions = ("3", "2") if preferred == "auto" else (preferred,)
    failures = []
    for version in versions:
        url = (f"https://iiif.archive.org/iiif/3/{item}/manifest.json"
               if version == "3" else
               f"https://iiif.archive.org/iiif/{item}/manifest.json")
        try:
            manifest = json.loads(get(url, LIMIT_JSON))
            if not isinstance(manifest, dict) or not all_canvases(manifest):
                raise ValueError("Valid JSON but no IIIF Canvas objects")
            return url, manifest
        except (OSError, ValueError, KeyError, TypeError) as exc:
            failures.append(f"{url}: {type(exc).__name__}: {exc}")
    raise RuntimeError("IIIF manifest attempts failed: " + " | ".join(failures))


def all_canvases(m):
    # Presentation v3: full canvases in manifest.items; v2 in sequences[].canvases.
    if "items" in m:
        return [c for c in m["items"] if c.get("type") == "Canvas"]
    return [c for seq in m.get("sequences", []) for c in seq.get("canvases", [])]


def images_for(canvas):
    """Only images declared in annotation bodies, no speculative image IDs."""
    refs = []
    if "images" in canvas:  # IIIF Presentation v2
        bodies = [im.get("resource", {}) for im in canvas["images"]]
    else:  # IIIF Presentation v3
        bodies = [a.get("body", {}) for page in canvas.get("items", [])
                  for a in page.get("items", []) if a.get("type") in ("Annotation", None)]
    for body in bodies:
        if isinstance(body, list):
            body = body[0] if body else {}
        if not isinstance(body, dict):
            continue
        direct = body.get("id", body.get("@id"))
        if direct and urlparse(direct).scheme == "https":
            refs.append((direct, "declared-annotation-image"))
        svc = body.get("service", [])
        if isinstance(svc, dict):
            svc = [svc]
        for s in svc:
            if not isinstance(s, dict):
                continue
            root = s.get("id", s.get("@id"))
            if root and urlparse(root).scheme == "https":
                if "ImageService3" in s.get("type", "") or "image/3" in str(s.get("@context", "")):
                    suffix = "/full/max/0/default.jpg"
                else:
                    suffix = "/full/!2400,2400/0/default.jpg"
                refs.append((root.rstrip("/") + suffix, "declared-IIIF-service"))
    return list(dict.fromkeys(refs))


def check_image(blob):
    if len(blob) < 64:
        raise ValueError("Image too short")
    if blob[:3] == b"\xff\xd8\xff":
        return ".jpg"
    if blob[:8] == b"\x89PNG\r\n\x1a\n":
        return ".png"
    raise ValueError("Not JPEG or PNG")


def probe(item, indices, target, download=False, api="auto",
          anchor_index=None, anchor_print_page=None, printed_pages=None):
    """Always persist a result, including if DNS/manifest fails."""
    target.mkdir(parents=True, exist_ok=True)
    if printed_pages is not None and (anchor_index is None or anchor_print_page is None):
        raise ValueError("Printed page requests require a manually inspected anchor")
    if printed_pages is not None and indices is not None:
        raise ValueError("Use either --indices or --printed-pages with an anchor")
    report = {"item": item, "edition_catalog_year": KNOWN_ITEMS[item],
              "requested_canvas_indices_zero_based": indices,
              "requested_print_pages_UNVERIFIED": printed_pages,
              "manual_anchor_UNVERIFIED_BY_TOOL": (
                  {"canvas_index_zero_based": anchor_index,
                   "printed_page_number": anchor_print_page,
                   "must_be_verified_from_original_pixels": True}
                  if printed_pages is not None else None),
              "item_physical_identity_confirmed_from_page_pixels": False,
              "D3_verified": False, "human_page_and_glyph_check": False,
              "pages": [], "status": "BLOCKED"}
    try:
        manifest_url, manifest = read_manifest(item, api)
        report["manifest_url"] = manifest_url
        canvases = all_canvases(manifest)
        report["total_canvases"] = len(canvases)
        if printed_pages is not None:
            selected = [anchor_index + page - anchor_print_page for page in printed_pages]
        else:
            selected = range(len(canvases)) if indices is None else indices
        for position, index in enumerate(selected):
            if index < 0 or index >= len(canvases):
                report["pages"].append({"index": index, "status": "BLOCKED_INDEX_OUT_OF_RANGE"})
                continue
            canvas = canvases[index]
            entry = {"index": index,
                     "inferred_print_page_UNVERIFIED": (
                         printed_pages[position] if printed_pages is not None else None),
                     "mapping_status": (
                         "ANCHOR_OFFSET_ASSUMPTION_NOT_IMAGE_VERIFIED"
                         if printed_pages is not None else "CANVAS_INDEX_ONLY"),
                     "canvas_id": canvas.get("id", canvas.get("@id")),
                     "canvas_label": canvas.get("label"),
                     "printed_page_number_visually_confirmed": False,
                     "D3_verified": False, "status": "IMAGE_URL_NOT_FOUND"}
            candidates = images_for(canvas)
            entry["declared_images"] = [{"url": u, "type": typ} for u, typ in candidates]
            if candidates:
                entry["status"] = "URL_FOUND_NOT_VISUALLY_VERIFIED"
            if download:
                errors = []
                for link, kind in candidates:
                    try:
                        raw = get(link, LIMIT_IMAGE)
                        ext = check_image(raw)
                        fname = f"canvas_{index:04d}{ext}"
                        (target / fname).write_bytes(raw)
                        entry.update(status="IMAGE_DOWNLOADED_NOT_D3", local_file=fname,
                                     downloaded_from=link, sha256=hashlib.sha256(raw).hexdigest())
                        break
                    except Exception as exc:
                        errors.append(f"{kind}: {type(exc).__name__}: {exc}")
                if errors:
                    entry["attempt_errors"] = errors
                if entry["status"] != "IMAGE_DOWNLOADED_NOT_D3":
                    entry["status"] = "BLOCKED_IMAGE_DOWNLOAD"
            report["pages"].append(entry)
        report["status"] = "MANIFEST_PARSED_NO_D3"
    except Exception as exc:
        report["error"] = f"{type(exc).__name__}: {exc}"
    (target / "evidence.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    return report


class Tests(unittest.TestCase):
    def test_v3_canvas(self):
        m = {"items": [{"id": "a", "type": "Canvas"}, {"id": "b", "type": "Range"}]}
        self.assertEqual(len(all_canvases(m)), 1)
    def test_v2_canvas(self):
        self.assertEqual(len(all_canvases({"sequences": [{"canvases": [{"@id": "x"}]}]})), 1)
    def test_v3_annotation(self):
        c = {"items": [{"items": [{"type": "Annotation", "body": {"id": "https://example.org/p.jpg"}}]}]}
        self.assertEqual(images_for(c)[0][0], "https://example.org/p.jpg")
    def test_v2_annotation(self):
        c = {"images": [{"resource": {"@id": "https://example.org/p.jpg"}}]}
        self.assertEqual(images_for(c)[0][0], "https://example.org/p.jpg")
    def test_service_and_fallback(self):
        c = {"items": [{"items": [{"body": {"id": "https://example.org/direct.jpg", "service": [{"id": "https://example.org/iiif", "type": "ImageService3"}]}}]}]}
        self.assertEqual(len(images_for(c)), 2)
        self.assertTrue(images_for(c)[1][0].endswith("/full/max/0/default.jpg"))
    def test_magic(self):
        self.assertEqual(check_image(b"\xff\xd8\xff" + bytes(70)), ".jpg")
        with self.assertRaises(ValueError):
            check_image(b"<html>this is not the requested image</html>")
    def test_bad_item(self):
        with self.assertRaises(ValueError):
            read_manifest("NOT_REAL")
    def test_automatic_v3_to_v2_fallback(self):
        from unittest.mock import patch
        sample = {"sequences": [{"canvases": [{"@id": "https://example.org/c/1"}]}]}
        with patch(__name__ + ".get", side_effect=[OSError("v3 blocked"),
                                                   json.dumps(sample).encode()]) as mock:
            url, record = read_manifest("grundlegungzurm01kantgoog", "auto")
        self.assertIn("/iiif/grundlegungzurm01kantgoog/manifest.json", url)
        self.assertEqual(len(all_canvases(record)), 1)
        self.assertEqual(mock.call_count, 2)

    def test_reject_empty_manifest_then_v2(self):
        from unittest.mock import patch
        sample = {"sequences": [{"canvases": [{"@id": "https://example.org/c/1"}]}]}
        with patch(__name__ + ".get", side_effect=[b"{}", json.dumps(sample).encode()]):
            url, _ = read_manifest("grundlegungzurm01kantgoog", "auto")
        self.assertNotIn("/iiif/3/", url)

    def test_both_manifest_protocol_failures_reported(self):
        from unittest.mock import patch
        with patch(__name__ + ".get", side_effect=OSError("network blocked")):
            with self.assertRaisesRegex(RuntimeError, "iiif/3/.*iiif/grundlegung"):
                read_manifest("grundlegungzurm01kantgoog", "auto")

    def test_anchor_page_mapping_remains_unverified(self):
        from unittest.mock import patch
        canvases = [{"@id": f"https://example.org/c/{n}",
                     "images": [{"resource": {"@id": f"https://example.org/i/{n}.jpg"}}]}
                    for n in range(85)]
        with tempfile.TemporaryDirectory() as td:
            with patch(__name__ + ".read_manifest", return_value=("https://example.org/manifest", {"sequences": [{"canvases": canvases}]})):
                result = probe("grundlegungzurm01kantgoog", None, Path(td),
                               anchor_index=10, anchor_print_page=25,
                               printed_pages=[80, 83, 84])
        self.assertEqual([x["index"] for x in result["pages"]], [65, 68, 69])
        self.assertTrue(all(x["D3_verified"] is False for x in result["pages"]))
        self.assertTrue(all(x["mapping_status"].startswith("ANCHOR_OFFSET") for x in result["pages"]))

    def test_printed_page_without_anchor_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaisesRegex(ValueError, "manually inspected anchor"):
                probe("grundlegungzurm01kantgoog", None, Path(td), printed_pages=[80])

    def test_offline_manifest_failure_creates_json(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as td:
            with patch(__name__ + ".read_manifest", side_effect=OSError("dns fail")):
                out = probe("grundlegungzurm01kantgoog", [90], Path(td))
            self.assertFalse(out["D3_verified"])
            self.assertTrue((Path(td) / "evidence.json").exists())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test", action="store_true")
    p.add_argument("--item", choices=list(KNOWN_ITEMS), default="grundlegungzurm01kantgoog")
    p.add_argument("--indices", type=int, nargs="*", default=None,
                   help="zero-based Canvas indices; not original print page numbers")
    p.add_argument("--anchor-index", type=int, default=None,
                   help="visually verified zero-based canvas index on an anchor print page")
    p.add_argument("--anchor-print-page", type=int, default=None,
                   help="printed page number visibly read on the anchor image")
    p.add_argument("--printed-pages", type=int, nargs="+", default=None,
                   help="candidate printed pages; NEEDS both manually inspected anchor flags")
    p.add_argument("--inspect", action="store_true", help="Manifest only, no image download")
    p.add_argument("--download", action="store_true")
    p.add_argument("--api", choices=["auto", "2", "3"], default="auto")
    p.add_argument("--out", type=Path, default=Path("./ia-facsimile"))
    a = p.parse_args()
    if a.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(Tests)
        return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1
    if a.download and a.indices is None and a.printed_pages is None:
        p.error("Use --indices or anchored --printed-pages with --download; never download whole book")
    if a.printed_pages is not None and (a.anchor_index is None or a.anchor_print_page is None):
        p.error("--printed-pages requires BOTH --anchor-index and --anchor-print-page")
    if a.indices is not None and a.printed_pages is not None:
        p.error("Cannot combine --indices and --printed-pages")
    out = probe(a.item, a.indices, a.out, a.download, a.api,
                a.anchor_index, a.anchor_print_page, a.printed_pages)
    print(json.dumps({k: v for k, v in out.items() if k != "pages"}, ensure_ascii=False, indent=2))
    print("Image URLs/canvas indices are not human verification of printed pages. D3: NO")
    return 0 if out["status"] == "MANIFEST_PARSED_NO_D3" else 2


if __name__ == "__main__":
    raise SystemExit(main())
