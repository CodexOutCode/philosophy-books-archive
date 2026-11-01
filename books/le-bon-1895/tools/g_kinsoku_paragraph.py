"""Exact-order CJK-aware paragraph line breaking for isolated reader proofs.

This module preserves every input codepoint and inserts ONLY explicit line
break tags. It must be paired with the PDF-level preflight in the reader
preview; an impossible invalid source boundary is not silently rewritten.
"""
import html
from reportlab.pdfbase import pdfmetrics
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

CANNOT_START = frozenset('，。！？；：、）》」』】〉”’％%…')
CANNOT_END = frozenset('（《「『【〈“‘')


def wrap_lines(source, *, font, size, max_width):
    """Greedy wrapping; prefer legal CJK boundaries; never edit source text."""
    if not isinstance(source, str):
        raise TypeError('source must be string')
    if max_width <= 0:
        raise ValueError('bad max_width')
    if not source:
        return ['']
    lines = []
    start, n = 0, len(source)
    while start < n:
        width, last_legal, pos = 0, None, start
        while pos < n:
            char_width = pdfmetrics.stringWidth(source[pos], font, size)
            if width + char_width > max_width and pos > start:
                break
            width += char_width
            pos += 1
            if (pos < n and source[pos] not in CANNOT_START
                    and source[pos - 1] not in CANNOT_END):
                prev, nxt = source[pos - 1], source[pos]
                # Prefer to keep ordinary Latin alphanumeric runs together.
                if not (prev.isascii() and prev.isalnum() and
                        nxt.isascii() and nxt.isalnum()):
                    last_legal = pos
        if pos == n:
            lines.append(source[start:pos])
            break
        chosen = last_legal if last_legal is not None and last_legal > start else pos
        if chosen <= start:
            chosen = min(start + 1, n)
        lines.append(source[start:chosen])
        start = chosen
    assert ''.join(lines) == source, 'CJK wrapping must not edit/reorder characters'
    return lines


def safe_paragraph(source, style, *, max_width):
    """Build ReportLab paragraph with hard breaks at previously checked slots."""
    lines = wrap_lines(source, font=style.fontName,
                       size=style.fontSize, max_width=max_width)
    cloned = ParagraphStyle('kinsoku_' + style.name, parent=style,
                            wordWrap='LTR', splitLongWords=0)
    markup = '<br/>'.join(html.escape(line) for line in lines)
    return Paragraph(markup, cloned)
