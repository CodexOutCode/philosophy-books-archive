"""Manual local tests for G/T02 CJK paragraph line breaking. No CI."""
import unittest
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.lib.styles import ParagraphStyle
from g_kinsoku_paragraph import wrap_lines, safe_paragraph, CANNOT_START, CANNOT_END


class LayoutTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))

    def test_exact_source_reconstruction(self):
        samples = [
            '绪论：“字（）。此段”《观点》不是全部。',
            '甲 “ 乙 ”  重复空格，和 2026 年数字。',
            '长句，用于观察行尾（开放）与行首，闭合。' * 10,
            'Félix Alcan；Gustave Le Bon: Psychologie des foules',
        ]
        for sample in samples:
            with self.subTest(sample=sample[:20]):
                lines = wrap_lines(sample, font='STSong-Light', size=12,
                                   max_width=84)
                self.assertEqual(''.join(lines), sample)
                self.assertEqual([], [i for i, line in enumerate(lines[1:], 1)
                                      if line and line[0] in CANNOT_START])
                self.assertEqual([], [i for i, line in enumerate(lines[:-1])
                                      if line and line[-1] in CANNOT_END])

    def test_tricky_consecutive_punctuation(self):
        source = '段落（《［内部］》）、内容……测试！另一个句子。' * 4
        lines = wrap_lines(source, font='STSong-Light', size=12,
                           max_width=90)
        self.assertEqual(''.join(lines), source)
        for line in lines[1:]:
            self.assertNotIn(line[0], CANNOT_START)

    def test_impossible_source_preserved_not_rewritten(self):
        source = '）开始不合法，但不应篡改。'
        self.assertEqual(''.join(wrap_lines(
            source, font='STSong-Light', size=12, max_width=90)), source)

    def test_western_token_preserved(self):
        source = '版本 full30reader tests alpha_beta_123 A111'
        self.assertEqual(''.join(wrap_lines(
            source, font='STSong-Light', size=12, max_width=78)), source)

    def test_paragraph_generates_hard_breaks(self):
        p = safe_paragraph('观测值、论证、区别 这些内容。' * 9,
            ParagraphStyle('test', fontName='STSong-Light',
                           fontSize=12, leading=18, wordWrap='CJK'),
            max_width=125)
        width, height = p.wrap(140, 2000)
        self.assertGreater(height, 18)
        self.assertLessEqual(width, 140)


if __name__ == '__main__':
    unittest.main()
