"""H/X06: real Inkscape SVG view/edit/re-export smoke test (no source overwrites).

Usage: python tools/h_svg_application_roundtrip.py --out-dir /tmp/lebon-h
Requires Inkscape 1.4 CLI, existing N32 .svg and .canvas from this repository.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

SVG = '{http://www.w3.org/2000/svg}'

def git_blob(path):
    raw = path.read_bytes()
    return hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()

def inspect_svg(path):
    tree = ET.parse(path)
    root = tree.getroot()
    groups = root.findall('.//' + SVG + 'g')
    nodes = [g for g in groups if g.get('class') == 'node']
    edges = [g for g in groups if g.get('class') == 'edge']
    titles = [g.findtext(SVG + 'title') for g in nodes]
    texts = [v.text or '' for g in nodes for v in g.findall(SVG + 'text')]
    return {'nodes': len(nodes), 'edges': len(edges),
            'node_titles': titles, 'node_ids_unique': len(set(titles)) == len(nodes),
            'chinese_text': any('自述科学方法' in t for t in texts),
            'svg_a_hyperlinks': len(root.findall('.//' + SVG + 'a')),
            'edited_node1_transform': next((g.get('transform') for g in nodes if g.get('id') == 'node1'), None)}

def run(command, path):
    proc = subprocess.run(command, text=True, capture_output=True, check=False)
    path.write_text('COMMAND: ' + ' '.join(command) + '\nRETURN: ' + str(proc.returncode) +
                    '\nSTDOUT:\n' + proc.stdout + '\nSTDERR:\n' + proc.stderr, encoding='utf-8')
    if proc.returncode:
        raise RuntimeError('Inkscape failed; see ' + str(path))

def main():
    parser = argparse.ArgumentParser()
    base = Path(__file__).resolve().parents[1] / '04-visuals'
    parser.add_argument('--source-svg', type=Path, default=base/'N32-argument-controls.svg')
    parser.add_argument('--source-canvas', type=Path, default=base/'N32-argument-controls.canvas')
    parser.add_argument('--out-dir', required=True, type=Path)
    args = parser.parse_args()
    if not shutil.which('inkscape'):
        parser.error('Inkscape executable absent; cannot claim third-party app test')
    source = args.source_svg.resolve()
    if not source.is_file() or not args.source_canvas.is_file():
        parser.error('Real repository .svg / .canvas are needed, not guessed fixtures')
    version = subprocess.run(['inkscape', '--version'], text=True, capture_output=True).stdout.strip()
    canvas = json.loads(args.source_canvas.read_text(encoding='utf-8'))
    before = inspect_svg(source)
    expected_titles = {n['id'] for n in canvas['nodes']}
    assert set(before['node_titles']) == expected_titles
    assert before['edges'] == len(canvas['edges'])
    out = args.out_dir.resolve()
    if out.exists() and any(out.iterdir()):
        parser.error('--out-dir must be absent or empty to preserve previous test artifacts')
    out.mkdir(parents=True, exist_ok=True)
    copy = out/'input-copy.svg'
    shutil.copy2(source, copy)
    run(['inkscape', str(source), '--export-filename=' + str(out/'before.png'), '-w', '1200'], out/'view.log')
    run(['inkscape', str(copy), '--select=node1', '--actions=' +
         'object-flip-horizontal;export-filename:' + str(out/'edited.svg') + ';export-do'], out/'edit.log')
    edited = out/'edited.svg'
    if not edited.exists():
        raise RuntimeError('Inkscape reported zero exit but no edited SVG appeared')
    run(['inkscape', str(edited), '--export-filename=' + str(out/'after.png'), '-w', '1200'], out/'reexport.log')
    after = inspect_svg(edited)
    report = {'app': version, 'input': str(source), 'input_git_blob': git_blob(source),
              'canvas_reference': str(args.source_canvas),
              'canvas_nodes': len(canvas['nodes']), 'canvas_edges': len(canvas['edges']),
              'view_png_present': (out/'before.png').is_file(),
              'edited_svg_present': edited.is_file(), 'reexport_png_present': (out/'after.png').is_file(),
              'before': before, 'after': after,
              'node_edge_text_ids_preserved': (before['node_titles'] == after['node_titles'] and
                before['nodes'] == after['nodes'] and before['edges'] == after['edges'] and after['chinese_text']),
              'edit_was_applied': before['edited_node1_transform'] != after['edited_node1_transform'],
              'note': ('A chosen shape was horizontally flipped, including its Chinese glyphs. The SVG has '
                       'drawn edges, not semantic graph edges; editable text remains but application cannot '
                       'preserve interactive graph-node/edge attachment. No hyperlink present to test. '
                       'Obsidian .canvas native import is not tested.')}
    assert all([report['view_png_present'], report['edited_svg_present'], report['reexport_png_present'],
                report['node_edge_text_ids_preserved'], report['edit_was_applied']])
    (out/'H-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k: v for k, v in report.items() if k not in ('before', 'after')},ensure_ascii=False,indent=2))

if __name__ == '__main__':
    main()
