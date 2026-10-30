import sys
import json
import shutil
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_repo import ROOT, normalize_markdown_target, validate


class ValidatorTests(unittest.TestCase):
    def test_repo_scaffold(self):
        self.assertEqual([], validate(ROOT))

    def test_external_url_is_ignored(self):
        self.assertIsNone(normalize_markdown_target(ROOT / "README.md", "https://example.org/a"))

    def test_local_link_resolves(self):
        path = normalize_markdown_target(ROOT / "README.md", "00-control/CHARTER.md#title")
        self.assertTrue(path.exists())

    def test_missing_scaffold_is_detected(self):
        with tempfile.TemporaryDirectory() as name:
            errors = validate(Path(name))
            self.assertTrue(any("Missing required file" in x for x in errors))

    def test_r01_duplicate_claims_detected(self):
        with tempfile.TemporaryDirectory() as name:
            target = Path(name) / "repo"
            shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            path = target / "02-annotations/R01-method-claims.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["claims"].append(dict(data["claims"][0]))
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("duplicate IDs" in x for x in validate(target)))

    def test_r01_verified_without_independent_audit_detected(self):
        with tempfile.TemporaryDirectory() as name:
            target = Path(name) / "repo"
            shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            path = target / "02-annotations/R01-method-claims.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["claims"][0]["status"] = "verified"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("requires independent" in x for x in validate(target)))


    def test_r02_duplicate_claims_detected(self):
        with tempfile.TemporaryDirectory() as name:
            target = Path(name) / "repo"
            shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            path = target / "02-annotations/R02-plato-claims.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["claims"].append(dict(data["claims"][0]))
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R02 claims missing or duplicate IDs" in x for x in validate(target)))

    def test_r02_verified_without_audit_detected(self):
        with tempfile.TemporaryDirectory() as name:
            target = Path(name) / "repo"
            shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            path = target / "02-annotations/R02-plato-claims.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["claims"][0]["status"] = "verified"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R02 verified claim requires independent" in x for x in validate(target)))

    def test_r02_missing_primary_anchor_detected(self):
        with tempfile.TemporaryDirectory() as name:
            target = Path(name) / "repo"
            shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            path = target / "02-annotations/R02-plato-claims.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["claims"][0]["primary_text_locator"] = ""
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R02 claim missing primary_text_locator" in x for x in validate(target)))


    def _copy_for_r03(self, base):
        target = Path(base) / "repo"
        shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        path = target / "02-annotations/R03-kant-claims.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        return target, path, data

    def test_r03_duplicate_ids_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r03(name)
            data["claims"].append(dict(data["claims"][0]))
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R03 claims missing or duplicate IDs" in x for x in validate(target)))

    def test_r03_unreviewed_promotion_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r03(name)
            data["claims"][0]["status"] = "verified"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R03 independent" in x for x in validate(target)))

    def test_r03_missing_primary_anchor_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r03(name)
            data["claims"][2]["primary_text_locator"] = ""
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R03 claim missing primary_text_locator" in x for x in validate(target)))

    def test_r03_unknown_evidence_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r03(name)
            data["claims"][0]["source_ids"].append("S999")
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R03 claim unknown sources" in x for x in validate(target)))

    def test_r03_work_and_reference_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r03(name)
            data["claims"][5]["citation_system"] = "AB"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R03 work and reference system mismatch" in x for x in validate(target)))

    def test_r03_missing_russell_witness_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r03(name)
            data["claims"][0]["source_ids"].remove("S24")
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R03 claim lacks Russell reading witness" in x for x in validate(target)))


    def test_r03_ledger_missing_claim_detected(self):
        with tempfile.TemporaryDirectory() as name:
            target, _, _ = self._copy_for_r03(name)
            path = target / "05-audit/R03-ASSERTION-LEDGER.json"
            ledger = json.loads(path.read_text(encoding="utf-8"))
            ledger["items"].pop()
            path.write_text(json.dumps(ledger, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("ledger must map 1:1" in x for x in validate(target)))

    def test_r03_ledger_cannot_claim_independent_review(self):
        with tempfile.TemporaryDirectory() as name:
            target, _, _ = self._copy_for_r03(name)
            path = target / "05-audit/R03-ASSERTION-LEDGER.json"
            ledger = json.loads(path.read_text(encoding="utf-8"))
            ledger["items"][0]["independent_content_review"] = True
            path.write_text(json.dumps(ledger, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("ledger unverified promotion" in x for x in validate(target)))

    def test_r03_ledger_invalid_visual_index_detected(self):
        with tempfile.TemporaryDirectory() as name:
            target, _, _ = self._copy_for_r03(name)
            path = target / "05-audit/R03-ASSERTION-LEDGER.json"
            ledger = json.loads(path.read_text(encoding="utf-8"))
            ledger["items"][0]["reformatted_pdf_visual_page_indices"] = [465, 465]
            path.write_text(json.dumps(ledger, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("ledger invalid PDF visual page indices" in x for x in validate(target)))

    def test_r03_additional_AA_work_not_misclassified_as_KrV(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r03(name)
            c = next(x for x in data["claims"] if x["id"] == "R03-C09")
            c["citation_system"] = "AB"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R03 work and reference system mismatch" in x for x in validate(target)))



    def _copy_for_r04(self, base):
        target = Path(base) / "repo"
        shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        path = target / "02-annotations/R04-nietzsche-claims.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        return target, path, data

    def test_r04_duplicate_ids_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r04(name)
            data["claims"].append(dict(data["claims"][0]))
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R04 claims missing or duplicate IDs" in x for x in validate(target)))

    def test_r04_missing_witness_or_primary_locator_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r04(name)
            data["claims"][0]["source_ids"].remove("S42")
            data["claims"][1]["primary_text_locator"] = ""
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            errors = validate(target)
            self.assertTrue(any("R04 claim missing Russell textual witness" in x for x in errors))
            self.assertTrue(any("R04 claim missing primary_text_locator" in x for x in errors))

    def test_r04_false_independent_review_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r04(name)
            data["claims"][0]["status"] = "verified"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R04 claim requires independent audit" in x for x in validate(target)))

    def test_r04_ledger_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, _, _ = self._copy_for_r04(name)
            path = target / "05-audit/R04-ASSERTION-LEDGER.json"
            ledger = json.loads(path.read_text(encoding="utf-8"))
            ledger["items"].pop()
            path.write_text(json.dumps(ledger, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R04 evidence ledger must map 1:1" in x for x in validate(target)))


    def _copy_for_r05(self, base):
        target = Path(base) / "repo"
        shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        path = target / "02-annotations/R05-logic-claims.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        return target, path, data

    def test_r05_duplicate_ids_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r05(name)
            data["claims"].append(dict(data["claims"][0]))
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R05 claims missing or duplicate IDs" in x for x in validate(target)))

    def test_r05_unreviewed_claim_cannot_be_promoted(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r05(name)
            data["claims"][0]["status"] = "verified"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R05 claim requires independent" in x for x in validate(target)))

    def test_r05_missing_russell_witness_detected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r05(name)
            data["claims"][0]["source_ids"].remove("S49")
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R05 claim missing Russell chapter witness" in x for x in validate(target)))

    def test_r05_ledger_missing_claim_detected(self):
        with tempfile.TemporaryDirectory() as name:
            target, _, _ = self._copy_for_r05(name)
            path = target / "05-audit/R05-ASSERTION-LEDGER.json"
            ledger = json.loads(path.read_text(encoding="utf-8"))
            ledger["items"].pop()
            path.write_text(json.dumps(ledger, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R05 evidence ledger must map 1:1" in x for x in validate(target)))



    def _copy_for_r05b(self, base):
        target = Path(base) / "repo"
        shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        path = target / "02-annotations/R05-aristotle-claims.json"
        return target, path, json.loads(path.read_text(encoding="utf-8"))

    def test_r05b_duplicate_ids_detected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r05b(name)
            data["claims"].append(dict(data["claims"][0]))
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R05B claims missing or duplicate IDs" in x for x in validate(target)))

    def test_r05b_fake_independent_audit_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._copy_for_r05b(name)
            data["claims"][0]["status"] = "verified"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R05B unreviewed promotion" in x for x in validate(target)))

    def test_r05b_broken_ledger_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, _, _ = self._copy_for_r05b(name)
            path = target / "05-audit/R05B-ASSERTION-LEDGER.json"
            obj = json.loads(path.read_text(encoding="utf-8"))
            obj["items"].pop()
            path.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R05B ledger must map 1:1" in x for x in validate(target)))



    def test_r05c_duplicate_claims_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            repo = Path(name) / "repo"
            shutil.copytree(ROOT, repo, ignore=shutil.ignore_patterns(".git","__pycache__"))
            p = repo / "02-annotations/R05-genealogy-claims.json"
            v = json.loads(p.read_text(encoding="utf-8"))
            v["claims"].append(dict(v["claims"][0]))
            p.write_text(json.dumps(v, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R05C duplicate or absent" in s for s in validate(repo)))

    def test_r05c_unreviewed_promotion_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            repo = Path(name) / "repo"
            shutil.copytree(ROOT, repo, ignore=shutil.ignore_patterns(".git","__pycache__"))
            p = repo / "02-annotations/R05-genealogy-claims.json"
            v = json.loads(p.read_text(encoding="utf-8"))
            v["claims"][0]["status"] = "verified"
            p.write_text(json.dumps(v, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R05C false verified" in s for s in validate(repo)))

    def test_r05c_ledger_missing_claim_detected(self):
        with tempfile.TemporaryDirectory() as name:
            repo = Path(name) / "repo"
            shutil.copytree(ROOT, repo, ignore=shutil.ignore_patterns(".git","__pycache__"))
            p = repo / "05-audit/R05C-ASSERTION-LEDGER.json"
            v = json.loads(p.read_text(encoding="utf-8"))
            v["items"].pop()
            p.write_text(json.dumps(v, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R05C claims and ledger mismatch" in s for s in validate(repo)))



    def _r06_copy(self, name):
        target = Path(name) / "repo"
        shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        path = target / "02-annotations/R06-medieval-claims.json"
        return target, path, json.loads(path.read_text(encoding="utf-8"))

    def test_r06_duplicate_claims_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._r06_copy(name)
            data["claims"].append(dict(data["claims"][0]))
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R06 claims missing or duplicate IDs" in x for x in validate(target)))

    def test_r06_false_independent_review_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._r06_copy(name)
            data["claims"][0]["status"] = "verified"
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R06 unreviewed promotion" in x for x in validate(target)))

    def test_r06_without_russell_chapter_anchor_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, path, data = self._r06_copy(name)
            data["claims"][0]["source_ids"].remove("S76")
            path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R06 missing Russell chapter witness" in x for x in validate(target)))

    def test_r06_ledger_missing_entry_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, _, _ = self._r06_copy(name)
            path = target / "05-audit/R06-ASSERTION-LEDGER.json"
            obj = json.loads(path.read_text(encoding="utf-8"))
            obj["items"].pop()
            path.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R06 ledger must map 1:1" in x for x in validate(target)))

    def test_r06_fake_original_language_claim_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            target, _, _ = self._r06_copy(name)
            path = target / "05-audit/R06-ASSERTION-LEDGER.json"
            obj = json.loads(path.read_text(encoding="utf-8"))
            obj["all_philosophers_original_language_collated"] = True
            path.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R06 fake high evidence level" in x for x in validate(target)))



    def test_r06b_missing_witness_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            repo = Path(name) / "repo"
            shutil.copytree(ROOT, repo, ignore=shutil.ignore_patterns(".git","__pycache__"))
            p = repo / "02-annotations/R06-ghazali-claims.json"
            x = json.loads(p.read_text(encoding="utf-8"))
            x["claims"][0]["source_ids"].remove("S88")
            p.write_text(json.dumps(x, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R06B missing original witness" in e for e in validate(repo)))

    def test_r06b_fake_arabic_collation_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            repo = Path(name) / "repo"
            shutil.copytree(ROOT, repo, ignore=shutil.ignore_patterns(".git","__pycache__"))
            p = repo / "05-audit/R06B-ASSERTION-LEDGER.json"
            x = json.loads(p.read_text(encoding="utf-8"))
            x["ghazali_original_arabic_collated"] = True
            p.write_text(json.dumps(x, ensure_ascii=False), encoding="utf-8")
            self.assertTrue(any("R06B forged evidence" in e for e in validate(repo)))



    def test_r06c_missing_witness(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)/"repo"
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p = root/"02-annotations/R06-avicenna-claims.json"
            x = json.loads(p.read_text(encoding="utf-8"))
            x["claims"][0]["source_ids"]=["S76","S97"]
            p.write_text(json.dumps(x,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R06C no Arabic text" in e for e in validate(root)))

    def test_r06c_fake_manuscript(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)/"repo"
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p = root/"05-audit/R06C-ASSERTION-LEDGER.json"
            x = json.loads(p.read_text(encoding="utf-8"))
            x["ancient_manuscript_collated"]=True
            p.write_text(json.dumps(x,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R06C forged manuscript flag" in e for e in validate(root)))

    def test_r06c_broken_ledger(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)/"repo"
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p = root/"05-audit/R06C-ASSERTION-LEDGER.json"
            x = json.loads(p.read_text(encoding="utf-8"))
            x["items"].pop()
            p.write_text(json.dumps(x,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R06C audit mapping failed" in e for e in validate(root)))



    def test_r07_forbids_unread_review_certification(self):
        with tempfile.TemporaryDirectory() as name:
            root=Path(name)/"repo"
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=root/"05-audit/R07-ASSERTION-LEDGER.json"
            data=json.loads(p.read_text(encoding="utf-8"))
            data["other_1946_48_reviews_fulltext_read"]=True
            p.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R07 fake review certification" in e for e in validate(root)))

    def test_r07_requires_berlin_original_witness(self):
        with tempfile.TemporaryDirectory() as name:
            root=Path(name)/"repo"
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=root/"02-annotations/R07-reception-claims.json"
            data=json.loads(p.read_text(encoding="utf-8"))
            data["claims"][0]["source_ids"].remove("S101")
            p.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R07 Berlin witness missing" in e for e in validate(root)))

    def test_r07_claim_ledger_drift_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            root=Path(name)/"repo"
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=root/"05-audit/R07-ASSERTION-LEDGER.json"
            data=json.loads(p.read_text(encoding="utf-8"))
            data["items"].pop()
            p.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R07 evidence ledger mismatch" in e for e in validate(root)))



    def test_r07b_misidentified_popper_text_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            dest=Path(folder)/"repo"
            shutil.copytree(ROOT,dest,ignore=shutil.ignore_patterns(".git","__pycache__"))
            path=dest/"02-annotations/R07-broad-popper-claims.json"
            data=json.loads(path.read_text(encoding="utf-8"))
            case=next(x for x in data["claims"] if x["layer"]=="indexed_contemporary_excerpt")
            case["sources"]=["S113"]
            path.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R07B Popper excerpt mislabeled" in s for s in validate(dest)))

    def test_r07b_rejects_fake_visual_collation(self):
        with tempfile.TemporaryDirectory() as folder:
            dest=Path(folder)/"repo"
            shutil.copytree(ROOT,dest,ignore=shutil.ignore_patterns(".git","__pycache__"))
            path=dest/"05-audit/R07B-ASSERTION-LEDGER.json"
            data=json.loads(path.read_text(encoding="utf-8"))
            data["broad_page_images_visually_collated"]=True
            path.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R07B forged provenance" in s for s in validate(dest)))

    def test_r07b_rejects_ledger_drift(self):
        with tempfile.TemporaryDirectory() as folder:
            dest=Path(folder)/"repo"
            shutil.copytree(ROOT,dest,ignore=shutil.ignore_patterns(".git","__pycache__"))
            path=dest/"05-audit/R07B-ASSERTION-LEDGER.json"
            data=json.loads(path.read_text(encoding="utf-8"))
            data["items"][0]["evidence_layer"]="metadata_only"
            path.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R07B evidence ledger drift" in s for s in validate(dest)))

    def test_r07b_kant_backlink_required(self):
        with tempfile.TemporaryDirectory() as folder:
            dest=Path(folder)/"repo"
            shutil.copytree(ROOT,dest,ignore=shutil.ignore_patterns(".git","__pycache__"))
            path=dest/"02-annotations/R03-kant-claims.json"
            data=json.loads(path.read_text(encoding="utf-8"))
            case=next(x for x in data["claims"] if x["id"]=="R03-C06")
            case["source_ids"].remove("S111")
            path.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R07B Kant 4:422 backlink missing" in s for s in validate(dest)))



    def test_r01b_denies_representative_sampling(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)/"repo"
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=root/"02-annotations/R01-bridge-claims.json"
            obj=json.loads(p.read_text(encoding="utf-8"))
            obj["sample_selection"]="random_full_book"
            p.write_text(json.dumps(obj,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01B sample falsely marked representative" in e for e in validate(root)))

    def test_r01b_requires_scoped_russell_text(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)/"repo"
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=root/"02-annotations/R01-bridge-claims.json"
            obj=json.loads(p.read_text(encoding="utf-8"))
            obj["claims"][0]["source_ids"]=["S11"]
            p.write_text(json.dumps(obj,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01B missing scoped Russell text" in e for e in validate(root)))

    def test_r01b_rejects_forged_historical_corroboration(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)/"repo"
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=root/"05-audit/R01B-ASSERTION-LEDGER.json"
            obj=json.loads(p.read_text(encoding="utf-8"))
            obj["independent_historical_corroboration_complete"]=True
            p.write_text(json.dumps(obj,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01B fake provenance" in e for e in validate(root)))

    def test_r01b_claim_ledger_drift(self):
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder)/"repo"
            shutil.copytree(ROOT,root,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=root/"05-audit/R01B-ASSERTION-LEDGER.json"
            obj=json.loads(p.read_text(encoding="utf-8"))
            obj["items"][0]["bridge_type"]="wrong"
            p.write_text(json.dumps(obj,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01B evidence drift" in e for e in validate(root)))



    def test_r01c_treats_modern_transcripts_same_witness(self):
        with tempfile.TemporaryDirectory() as name:
            repo=Path(name)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=repo/"02-annotations/R01-modern-claims.json"
            x=json.loads(p.read_text(encoding="utf-8"))
            x["russell_witness_same_source_family"]=["S123"]
            p.write_text(json.dumps(x,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01C fabricated independence/sample" in e for e in validate(repo)))

    def test_r01c_requires_correct_chapter_witness(self):
        with tempfile.TemporaryDirectory() as name:
            repo=Path(name)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=repo/"02-annotations/R01-modern-claims.json"
            x=json.loads(p.read_text(encoding="utf-8"))
            x["claims"][0]["source_ids"].remove("S123")
            p.write_text(json.dumps(x,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01C missing Russell chapter source" in e for e in validate(repo)))

    def test_r01c_rejects_forged_first_print(self):
        with tempfile.TemporaryDirectory() as name:
            repo=Path(name)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=repo/"05-audit/R01C-ASSERTION-LEDGER.json"
            x=json.loads(p.read_text(encoding="utf-8"))
            x["primary_original_first_print_collated"]=True
            p.write_text(json.dumps(x,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01C fake first-print" in e for e in validate(repo)))

    def test_r01c_ledger_drift_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            repo=Path(name)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=repo/"05-audit/R01C-ASSERTION-LEDGER.json"
            x=json.loads(p.read_text(encoding="utf-8"))
            x["items"][0]["bridge_type"]="wrong"
            p.write_text(json.dumps(x,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01C evidence ledger drift" in e for e in validate(repo)))


    def test_r01d_rejects_autograph_claim(self):
        with tempfile.TemporaryDirectory() as name:
            repo=Path(name)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=repo/"05-audit/R01D-ASSERTION-LEDGER.json"
            data=json.loads(p.read_text(encoding="utf-8"))
            data["autograph_collated"]=True
            p.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01D forged first print" in e for e in validate(repo)))

    def test_r01d_missing_edited_text_witness(self):
        with tempfile.TemporaryDirectory() as name:
            repo=Path(name)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=repo/"02-annotations/R01-original-language-claims.json"
            data=json.loads(p.read_text(encoding="utf-8"))
            data["claims"][0]["source_ids"]=["S123"]
            p.write_text(json.dumps(data,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01D no original language witness" in e for e in validate(repo)))



    def test_r01e_denies_full_paid_goldie(self):
        with tempfile.TemporaryDirectory() as folder:
            repo=Path(folder)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=repo/"05-audit/R01E-ASSERTION-LEDGER.json"
            doc=json.loads(p.read_text(encoding="utf-8"))
            doc["goldie_2026_full_chapter_read"]=True
            p.write_text(json.dumps(doc,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01E unsupported source promotion" in e for e in validate(repo)))

    def test_r01e_rejects_missing_russell_witness(self):
        with tempfile.TemporaryDirectory() as folder:
            repo=Path(folder)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=repo/"02-annotations/R01-locke-chronology-claims.json"
            doc=json.loads(p.read_text(encoding="utf-8"))
            doc["claims"][0]["source_ids"].remove("S136")
            p.write_text(json.dumps(doc,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01E missing Russell/new source" in e for e in validate(repo)))

    def test_r01e_ledger_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            repo=Path(folder)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=repo/"05-audit/R01E-ASSERTION-LEDGER.json"
            doc=json.loads(p.read_text(encoding="utf-8"))
            doc["items"].pop()
            p.write_text(json.dumps(doc,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01E 1:1 ledger mismatch" in e for e in validate(repo)))


    def test_r01f_no_first_print_promotion(self):
        with tempfile.TemporaryDirectory() as folder:
            repo=Path(folder)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            path=repo/"05-audit/R01F-ASSERTION-LEDGER.json"
            doc=json.loads(path.read_text(encoding="utf-8"))
            doc["primary_first_print_collated"]=True
            path.write_text(json.dumps(doc,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01F fake audit" in e for e in validate(repo)))

    def test_r01f_first_treatise_source_required(self):
        with tempfile.TemporaryDirectory() as folder:
            repo=Path(folder)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            path=repo/"02-annotations/R01-tyrrell-claims.json"
            doc=json.loads(path.read_text(encoding="utf-8"))
            doc["claims"][0]["source_ids"].remove("S145")
            path.write_text(json.dumps(doc,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01F missing First Treatise witness" in e for e in validate(repo)))


    def test_r01g_forged_manuscript_inspection(self):
        with tempfile.TemporaryDirectory() as folder:
            r=Path(folder)/"repo"
            shutil.copytree(ROOT,r,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=r/"05-audit/R01G-ASSERTION-LEDGER.json"
            j=json.loads(p.read_text(encoding="utf-8"))
            j["original_Tyrrell_1681_facsimile_checked"]=True
            p.write_text(json.dumps(j,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01G fake inspection" in e for e in validate(r)))

    def test_r01g_missing_waldmann_source(self):
        with tempfile.TemporaryDirectory() as folder:
            r=Path(folder)/"repo"
            shutil.copytree(ROOT,r,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=r/"02-annotations/R01-waldmann-claims.json"
            j=json.loads(p.read_text(encoding="utf-8"))
            j["claims"][0]["source_ids"].remove("S149")
            p.write_text(json.dumps(j,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01G missing scholarly PDF source" in e for e in validate(r)))

    def test_r01g_ledger_drift(self):
        with tempfile.TemporaryDirectory() as folder:
            r=Path(folder)/"repo"
            shutil.copytree(ROOT,r,ignore=shutil.ignore_patterns(".git","__pycache__"))
            p=r/"05-audit/R01G-ASSERTION-LEDGER.json"
            j=json.loads(p.read_text(encoding="utf-8"))
            j["items"][0]["source_ids"]=["S149"]
            p.write_text(json.dumps(j,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01G provenance mismatch" in e for e in validate(r)))


    def test_r01h_rejects_fake_images(self):
        with tempfile.TemporaryDirectory() as name:
            repo=Path(name)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            path=repo/"05-audit/R01H-ASSERTION-LEDGER.json"
            x=json.loads(path.read_text(encoding="utf-8"))
            x["tyrrell_1681_original_images_checked"]=True
            path.write_text(json.dumps(x,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01H fake audit flag" in e for e in validate(repo)))

    def test_r01h_source_family_must_be_preserved(self):
        with tempfile.TemporaryDirectory() as name:
            repo=Path(name)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            path=repo/"02-annotations/R01-first-print-claims.json"
            x=json.loads(path.read_text(encoding="utf-8"))
            x["locke_same_transcription_family"]=["S156"]
            path.write_text(json.dumps(x,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01H false independence" in e for e in validate(repo)))

    def test_r01h_catches_pagination_miscalculation(self):
        with tempfile.TemporaryDirectory() as name:
            repo=Path(name)/"repo"
            shutil.copytree(ROOT,repo,ignore=shutil.ignore_patterns(".git","__pycache__"))
            path=repo/"03-comparisons/R01H-PAGINATION-LEDGER.json"
            x=json.loads(path.read_text(encoding="utf-8"))
            x["counts"]["numbered_physical_page_positions"]=260
            path.write_text(json.dumps(x,ensure_ascii=False),encoding="utf-8")
            self.assertTrue(any("R01H pagination arithmetic inconsistent" in e for e in validate(repo)))



if __name__ == "__main__":
    unittest.main()
