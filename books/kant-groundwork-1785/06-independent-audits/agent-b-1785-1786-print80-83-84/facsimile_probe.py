#!/usr/bin/env python3
"""IIIF original-print image probe for Agent B.

Never labels an image D3 automatically: human visual transcription is mandatory.
Uses only image URLs actually declared by the fetched IIIF manifest/canvas.
Offline fixture test: python facsimile_probe.py --self-test
"""
import argparse
import hashlib
import json
import sys
import unittest
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen

USER_AGENT = "Kant-Facsimile-Research/1.0 (manual scholarly check)"
MAX_JSON = 30 * 1024 * 1024
MAX_IMAGE = 25 * 1024 * 1024


def fetch_bytes(url, limit=MAX_JSON):
    if urlparse(url).scheme != "https":
        raise ValueError("Only HTTPS institutional source URLs allowed")
    with urlopen(Request(url, headers={"User-Agent": USER_AGENT}), timeout=25) as stream:
        data = stream.read(limit + 1)
        if len(data) > limit:
            raise ValueError(f"Source exceeds {limit} bytes")
        return data


def fetch_json(url):
    return json.loads(fetch_bytes(url).decode("utf-8"))


def label_text(value):
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        return " ".join(str(item) for seq in value.values() for item in (seq if isinstance(seq, list) else [seq]))
    return str(value or "")


def select_range(manifest, label_hint):
    for structure in manifest.get("structures", []):
        if label_hint.casefold() in label_text(structure.get("label")).casefold():
            if structure.get("canvases"):
                return structure
    raise ValueError("Specified range not found; inspect manifest structure manually")


def indexed_targets(manifest, range_label, range_first_page, printed_pages):
    """Canvas IDs from documented range order; labels remain unconfirmed."""
    r = select_range(manifest, range_label)
    seq = r.get("canvases", [])
    result = []
    for page in printed_pages:
        index = page - range_first_page
        if index < 0 or index >= len(seq):
            raise ValueError(f"Page {page} out of range, first={range_first_page}, count={len(seq)}")
        result.append({
            "requested_print_page": page,
            "canvas_url": seq[index],
            "range_order_index_zero_based": index,
            "page_number_verified_by_visible_print": False,
            "provenance_status": "MANIFEST_RANGE_INDEX_ONLY",
        })
    return result


def locate_canvas(manifest, canvas_url):
    for seq in manifest.get("sequences", []):
        for obj in seq.get("canvases", []):
            if obj.get("@id", obj.get("id")) == canvas_url:
                return obj
    for obj in manifest.get("items", []):
        if obj.get("id", obj.get("@id")) == canvas_url:
            return obj
    return None


def image_refs(canvas):
    """Ordered, source-grounded candidates: first the declared direct image,
    then derived paths from the declared IIIF image service. Never invent IDs.
    """
    if not isinstance(canvas, dict):
        return []
    if canvas.get("images"):
        resource = canvas["images"][0].get("resource", {})
    else:
        annotations = canvas.get("items", [])
        inner = annotations[0].get("items", []) if annotations else []
        resource = inner[0].get("body", {}) if inner else {}
    if isinstance(resource, list):
        resource = resource[0] if resource else {}
    if not isinstance(resource, dict):
        return []
    choices = []
    raw = resource.get("@id", resource.get("id"))
    if raw and urlparse(raw).scheme == "https":
        choices.append((raw, "ANNOTATION_IMAGE_URL_ADVERTISED"))
    service = resource.get("service", [])
    if isinstance(service, dict):
        service = [service]
    for entry in service:
        if not isinstance(entry, dict):
            continue
        root = entry.get("@id", entry.get("id"))
        if root and urlparse(root).scheme == "https":
            context = str(entry.get("@context", ""))
            kind = str(entry.get("type", entry.get("@type", "")))
            suffix = ("/full/max/0/default.jpg" if "ImageService3" in kind
                      or "image/3" in context else "/full/!2400,2400/0/default.jpg")
            choices.append((root.rstrip("/") + suffix,
                            "IIIF_IMAGE_SERVICE_DERIVED_FROM_ADVERTISED_URL"))
    return list(dict.fromkeys(choices))


def image_ref(canvas):
    """Backward-compatible first candidate helper, used by older tests."""
    choices = image_refs(canvas)
    return choices[0] if choices else None

def ensure_image(raw):
    if len(raw) < 16:
        raise ValueError("Too short to be a readable image response")
    if raw.startswith(b"\xff\xd8\xff"):
        return ".jpg"
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return ".png"
    raise ValueError("Response does not start with JPEG/PNG signature; refuse to call this an image")


def run(manifest_url, range_label, first_page, pages, outdir, download=False):
    outdir.mkdir(parents=True, exist_ok=True)
    try:
        manifest = fetch_json(manifest_url)
        selected = indexed_targets(manifest, range_label, first_page, pages)
    except Exception as exc:
        # Fail closed but write the failure report, even if DNS or Manifest fails.
        evidence = {
            "manifest_url": manifest_url,
            "range_label": range_label,
            "requested_pages": pages,
            "items": [],
            "status": "BLOCKED_MANIFEST_OR_PAGE_MAPPING",
            "error": f"{type(exc).__name__}: {exc}",
            "global_grade": "NOT_D3_UNTIL_HUMAN_VISUAL_VERIFICATION",
            "human_visual_checked": False,
            "D3_verified": False,
        }
        (outdir / "probe.json").write_text(
            json.dumps(evidence, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return evidence
    rows = []
    for item in selected:
        canvas = locate_canvas(manifest, item["canvas_url"])
        state = "NOT_REQUESTED"
        try:
            if canvas is None:
                canvas = fetch_json(item["canvas_url"])
            choices = image_refs(canvas)
            if not choices:
                raise ValueError("Canvas has no declared Image URL / Image Service")
            item["declared_image_url"] = choices[0][0]
            item["image_ref_type"] = choices[0][1]
            item["image_candidates"] = [{"url": u, "type": kind} for u, kind in choices]
            state = "IMAGE_URL_DECLARED_NOT_VIEWED"
            if download:
                errors = []
                for url, kind in choices:
                    try:
                        raw = fetch_bytes(url, MAX_IMAGE)
                        ext = ensure_image(raw)
                        filename = f"candidate_print_{item['requested_print_page']}{ext}"
                        (outdir / filename).write_bytes(raw)
                        item["local_image_file"] = filename
                        item["downloaded_image_url"] = url
                        item["sha256"] = hashlib.sha256(raw).hexdigest()
                        item["size_bytes"] = len(raw)
                        state = "IMAGE_DOWNLOADED_AWAITING_HUMAN_PRINT_PAGE_AND_GLYPH_CHECK"
                        break
                    except Exception as failure:
                        errors.append(f"{kind}: {type(failure).__name__}: {failure}")
                if state != "IMAGE_DOWNLOADED_AWAITING_HUMAN_PRINT_PAGE_AND_GLYPH_CHECK":
                    raise ValueError("All declared image candidates failed: " + "; ".join(errors))
        except Exception as exc:
            item["error"] = f"{type(exc).__name__}: {exc}"
            state = "BLOCKED_FETCH_OR_IMAGE_SERVICE"
        item["status"] = state
        item["human_visual_checked"] = False
        item["D3_verified"] = False
        rows.append(item)
    evidence = {
        "manifest_url": manifest_url,
        "range_label": range_label,
        "range_first_print_page_unverified_assumption": first_page,
        "items": rows,
        "global_grade": "NOT_D3_UNTIL_HUMAN_VISUAL_VERIFICATION",
        "no_OCR": True,
    }
    (outdir / "probe.json").write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return evidence


class OfflineTests(unittest.TestCase):
    def setUp(self):
        self.manifest = {
            "structures": [{"label": "Zweyter Abschnitt", "canvases": [
                "https://example.edu/c/25", "https://example.edu/c/26", "https://example.edu/c/27"]}],
            "sequences": [{"canvases": [
                {"@id": "https://example.edu/c/26", "images": [{"resource": {
                    "service": {"@id": "https://example.edu/iiif/26"}}}]}]}]
        }
    def test_range_index(self):
        records = indexed_targets(self.manifest, "Zweyter", 25, [26])
        self.assertEqual(records[0]["canvas_url"], "https://example.edu/c/26")
        self.assertFalse(records[0]["page_number_verified_by_visible_print"])
    def test_service_from_annotation(self):
        c = locate_canvas(self.manifest, "https://example.edu/c/26")
        self.assertEqual(image_ref(c)[0], "https://example.edu/iiif/26/full/!2400,2400/0/default.jpg")
    def test_missing_service_fails_closed(self):
        self.assertIsNone(image_ref({"@id": "https://example.edu/c/25"}))
    def test_png_and_jpeg_magic(self):
        self.assertEqual(ensure_image(b"\xff\xd8\xff" + bytes(20)), ".jpg")
        self.assertEqual(ensure_image(b"\x89PNG\r\n\x1a\n" + bytes(20)), ".png")
        with self.assertRaises(ValueError):
            ensure_image(b"\xff\xd8\xff")
        with self.assertRaises(ValueError):
            ensure_image(b"<html>not image</html>")
    def test_no_fake_out_of_bounds(self):
        with self.assertRaises(ValueError):
            indexed_targets(self.manifest, "Zweyter", 25, [80])
    def test_non_https_rejected(self):
        with self.assertRaises(ValueError):
            fetch_bytes("file:///etc/passwd")

    def test_direct_resource_preferred(self):
        c = {"images": [{"resource": {
            "@id": "https://example.edu/direct/26.jpg",
            "service": {"@id": "https://example.edu/iiif/26"}}}]}
        self.assertEqual(image_ref(c), (
            "https://example.edu/direct/26.jpg", "ANNOTATION_IMAGE_URL_ADVERTISED"))

    def test_image_service3_supported(self):
        c = {"items": [{"items": [{"body": {
            "service": [{"id": "https://example.edu/iiif/26", "type": "ImageService3"}]
        }}]}]}
        self.assertEqual(image_ref(c)[0], "https://example.edu/iiif/26/full/max/0/default.jpg")

    def test_image_service_fallback_if_direct_url_fails(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch
        fixture = {"@id": "https://example.edu/c/26", "images": [{"resource": {
            "@id": "https://example.edu/direct.jpg",
            "service": {"@id": "https://example.edu/iiif/26"}}}]}
        self.manifest["sequences"][0]["canvases"] = [fixture]
        valid_jpeg = bytes([0xff, 0xd8, 0xff]) + bytes(20)
        # Mock only the network layer: first direct link refuses, next IIIF succeeds.
        with tempfile.TemporaryDirectory() as tmp:
            with patch(__name__ + ".fetch_json", return_value=self.manifest):
                with patch(__name__ + ".fetch_bytes",
                           side_effect=[OSError("direct unavailable"), valid_jpeg]):
                    result = run("https://example.edu/manifest", "Zweyter", 25,
                                 [26], Path(tmp), download=True)
            self.assertEqual(result["items"][0]["status"],
                             "IMAGE_DOWNLOADED_AWAITING_HUMAN_PRINT_PAGE_AND_GLYPH_CHECK")
            self.assertIn("/iiif/26/full/", result["items"][0]["downloaded_image_url"])
            self.assertFalse(result["items"][0]["D3_verified"])

    def test_manifest_network_failure_is_recorded(self):
        import tempfile
        from pathlib import Path
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            with patch(__name__ + ".fetch_json", side_effect=OSError("DNS failure")):
                result = run("https://example.edu/manifest", "Zweyter", 25,
                             [80], Path(tmp))
            self.assertEqual(result["status"], "BLOCKED_MANIFEST_OR_PAGE_MAPPING")
            self.assertFalse(json.loads((Path(tmp) / "probe.json").read_text())["D3_verified"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--manifest-url", default="https://digital.ub.uni-paderborn.de/i3f/v20/8074371/manifest")
    parser.add_argument("--range-label", default="Zweyter Abschnitt")
    parser.add_argument("--range-first-page", type=int, default=25)
    parser.add_argument("--pages", nargs="+", type=int, default=[80, 83, 84])
    parser.add_argument("--outdir", type=Path, default=Path("./facsimile-probe"))
    parser.add_argument("--download", action="store_true", help="Download only declared JPEG/PNG resources")
    args = parser.parse_args()
    if args.self_test:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(OfflineTests)
        sys.exit(0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1)
    try:
        report = run(args.manifest_url, args.range_label, args.range_first_page, args.pages, args.outdir, args.download)
        for item in report["items"]:
            print(f"print p{item['requested_print_page']}: {item['status']} {item.get('declared_image_url', item.get('error', ''))}")
        print("D3 verified: NO (human verification always required)")
    except Exception as exc:
        sys.exit(f"BLOCKED: {type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main()
