"""X06 Inkscape SVG hyperlink-preservation experiment on a controlled copy of N32.

The repository N32 SVG has NO <a> links. This inserts one test hyperlink in a
copy, uses the *actual* Inkscape application, then checks the re-exported SVG.
It does not test Obsidian or claim an existing link was preserved.
"""
from pathlib import Path
import argparse
import json
import subprocess
import xml.etree.ElementTree as ET

SVG = 'http://www.w3.org/2000/svg'
XLINK = 'http://www.w3.org/1999/xlink'
ET.register_namespace('', SVG)
ET.register_namespace('xlink', XLINK)
LINK = ('https://github.com/Urizums/edit-Philosophy-book-adaptation/blob/main/'
        'books/le-bon-1895/READING-ROUTE.md')

def summarize(path):
    tree = ET.parse(path)
    anchors = [e for e in tree.iter() if e.tag == '{%s}a' % SVG]
    urls = [a.attrib.get('{%s}href' % XLINK) or a.attrib.get('href') for a in anchors]
    nodes = [e for e in tree.iter('{%s}g' % SVG) if e.get('class') == 'node']
    edges = [e for e in tree.iter('{%s}g' % SVG) if e.get('class') == 'edge']
    chinese = ''.join((e.text or '') for e in tree.iter('{%s}text' % SVG))
    return {'links': urls, 'nodes': len(nodes), 'edges': len(edges),
            'chinese_text_exists': '自述科学方法' in chinese}

def run(cmd, log_path):
    proc = subprocess.run(cmd, text=True, capture_output=True)
    log_path.write_text('COMMAND: ' + ' '.join(cmd) + '\nRETURN: ' +
                        str(proc.returncode) + '\n' + proc.stdout + '\n' +
                        proc.stderr, encoding='utf-8')
    if proc.returncode:
        raise RuntimeError('Inkscape failed: ' + str(log_path))

def main():
    ap = argparse.ArgumentParser()
    root = Path(__file__).resolve().parents[1] / '04-visuals'
    ap.add_argument('--source-svg', type=Path, default=root / 'N32-argument-controls.svg')
    ap.add_argument('--out-dir', required=True, type=Path)
    args = ap.parse_args()
    source = args.source_svg.resolve()
    if not source.is_file():
        ap.error('N32 SVG missing; no synthetic substitute')
    out = args.out_dir.resolve()
    if out.exists() and any(out.iterdir()):
        ap.error('Nonempty output directory; no overwrites')
    out.mkdir(parents=True, exist_ok=True)
    root = ET.parse(source).getroot()
    group = next((g for g in root.iter('{%s}g' % SVG)
                  if g.get('class') == 'node' and
                  g.findtext('{%s}title' % SVG) == 'N32-METHOD'), None)
    if group is None:
        ap.error('N32-METHOD group not found')
    a = ET.Element('{%s}a' % SVG, {'{%s}href' % XLINK: LINK})
    text_elements = [child for child in list(group) if child.tag == '{%s}text' % SVG]
    if not text_elements:
        ap.error('Expected label text in N32-METHOD node')
    for child in text_elements:
        group.remove(child)
        a.append(child)
    group.append(a)
    fixture = out / 'N32-link-fixture.svg'
    ET.ElementTree(root).write(fixture, encoding='utf-8', xml_declaration=True)
    run(['inkscape', str(fixture), '--export-filename=' + str(out / 'link-preview.png'),
         '-w', '1200'], out / 'inkscape-view.log')
    exported = out / 'N32-link-after-inkscape.svg'
    run(['inkscape', str(fixture),
         '--actions=export-filename:' + str(exported) + ';export-do'],
        out / 'inkscape-export.log')
    if not exported.is_file():
        raise RuntimeError('Inkscape zero-exit without SVG result')
    report = {'target': subprocess.run(['inkscape', '--version'], text=True,
                                      capture_output=True).stdout.strip(),
              'source_svg': str(source), 'original': summarize(source),
              'fixture': summarize(fixture), 'reexported': summarize(exported),
              'link_test_result': LINK in summarize(exported)['links'],
              'scope': ('Controlled inserted hyperlink in real N32 SVG copy; '
                        'not a test of repository-native links or JSON Canvas')}
    (out / 'H-link-probe.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n',
                                         encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if not report['link_test_result']:
        raise SystemExit('Controlled hyperlink dropped by Inkscape; see report')

if __name__ == '__main__':
    main()
