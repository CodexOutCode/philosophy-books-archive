"""Manual subprocess integration of G/T02 PDF reader against TWO real cards.

Run from the repo checkout:
  python -m unittest -v books/le-bon-1895/tools/test_g_reader_integration.py
No GitHub Actions/CI. The fixture is generated in a temporary directory from
the current repository annotation source; it never writes into old project PDFs.
"""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from g_reader_pdf_preflight import inspect_pdf

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / '02-annotations' / 'annotations.json'
FONT = Path('/usr/share/fonts/truetype/arphic/uming.ttc')


class GReaderIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not FONT.exists():
            raise unittest.SkipTest('AR PL UMing absent: install licensed TrueType CJK or adapt font path')
        if not SOURCE.exists():
            raise unittest.SkipTest('repository annotations absent')
        cls.cards = json.loads(SOURCE.read_text(encoding='utf-8'))[:2]

    def execute(self, *, output, fixture, subset=True):
        cmd = [sys.executable, str(HERE / 'g_render_complete_reader_preview.py'),
               '--output', str(output), '--cjk-font', str(FONT),
               '--annotations', str(fixture)]
        if subset:
            cmd.append('--smoke-subset')
        return subprocess.run(cmd, capture_output=True, text=True)

    def fixture(self, temp):
        source = Path(temp) / 'two-real-cards.json'
        source.write_text(json.dumps(self.cards, ensure_ascii=False),
                          encoding='utf-8')
        return source

    def test_real_card_proof_and_text_fidelity(self):
        import fitz
        with tempfile.TemporaryDirectory(prefix='g-reader-integration-') as temp:
            target = Path(temp) / 'example.pdf'
            p = self.execute(output=target, fixture=self.fixture(temp))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertTrue(target.exists())
            checks = inspect_pdf(target, expected_claims=0)
            self.assertEqual(checks['status'], 'PASS', checks)
            with fitz.open(target) as doc:
                self.assertEqual(len(doc), 4)
                self.assertEqual(sum(len(page.get_links()) for page in doc), 11)
                for i, card in enumerate(self.cards):
                    flat = ''.join(doc[i+1].get_text().split())
                    for key in ('title','quote_fr','translation_zh',
                                'argument_reconstruction','critical_annotation',
                                'conditions_and_alternative','verdict',
                                'confidence','empirical_scope','revision_trigger'):
                        with self.subTest(card=card['id'], key=key):
                            self.assertIn(''.join(card[key].split()), flat)

    def test_subset_must_be_explicit(self):
        with tempfile.TemporaryDirectory(prefix='g-reader-integration-') as temp:
            target = Path(temp) / 'reject.pdf'
            p = self.execute(output=target, fixture=self.fixture(temp),
                             subset=False)
            self.assertNotEqual(p.returncode, 0)
            self.assertFalse(target.exists())

    def test_existing_destination_never_clobbered(self):
        with tempfile.TemporaryDirectory(prefix='g-reader-integration-') as temp:
            target = Path(temp) / 'existing.pdf'
            target.write_bytes(b'KEEP-SENTINEL')
            p = self.execute(output=target, fixture=self.fixture(temp))
            self.assertNotEqual(p.returncode, 0)
            self.assertEqual(target.read_bytes(), b'KEEP-SENTINEL')


if __name__ == '__main__':
    unittest.main()
