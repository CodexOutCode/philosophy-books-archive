"""Manual-only G/T02 regression tests; no GitHub Actions or CI required.

python -m unittest -v books/le-bon-1895/tools/test_g_linebreak.py
"""
import sys
import unittest
from pathlib import Path
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from g_layout_regression import make_lines, safe_tokens, inspect


class LinebreakTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
        font = Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
        if not font.exists():
            raise unittest.SkipTest('DejaVuSans.ttf unavailable; no guessed font fallback')
        pdfmetrics.registerFont(TTFont('DejaVuSans-G', str(font)))

    def test_exact_conservation_punctuation_edge_cases(self):
        samples = ['字（）。', '（），甲', '《》测试。', '甲 “ 乙 ”',
                   '甲 乙', '“【字】”', '边界 LB-29 A111',
                   '开头）异常', '异常结尾（']
        for sample in samples:
            with self.subTest(sample=sample):
                self.assertEqual(''.join(safe_tokens(sample)), sample)
                self.assertEqual(''.join(make_lines(sample, 208, True)), sample)

    def test_whitespace_loss_regression(self):
        source = '甲 乙'
        self.assertEqual(''.join(make_lines(source, 20, True)), source)

    def test_oversized_latin_is_diagnosed_not_silently_clipped(self):
        lines = make_lines('Verylongwordwithnosplittingabcdefghijklmnop', 20, True)
        self.assertTrue(any(v['type'] == 'right_margin_overflow'
                            for v in inspect(lines, 20)))

    def test_common_chinese_punctuation(self):
        source = '我们认为“观点”和《证言》应分别比较，不能混淆。' * 3
        self.assertEqual(inspect(make_lines(source, 208, True), 208), [])


if __name__ == '__main__':
    unittest.main()
