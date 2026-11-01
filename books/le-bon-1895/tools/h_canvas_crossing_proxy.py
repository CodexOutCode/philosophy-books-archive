"""Read-only straight-line Canvas edge-crossing proxy.

This is a geometric heuristic, NOT Obsidian routing, graph semantics or
application import. Use it only to compare two layouts with the same edges.

python tools/h_canvas_crossing_proxy.py --original path/to/claim-workbench.canvas \
    --candidate path/to/H-X06-LAYOUT-CANDIDATE.canvas
"""
import argparse
import json
from pathlib import Path

def port(node, side):
    x, y, w, h = (node[key] for key in ('x', 'y', 'width', 'height'))
    return {
        'left': (x, y + h / 2), 'right': (x + w, y + h / 2),
        'top': (x + w / 2, y), 'bottom': (x + w / 2, y + h)
    }.get(side, (x + w / 2, y + h / 2))

def orientation(a, b, c):
    return (b[0]-a[0]) * (c[1]-a[1]) - (b[1]-a[1]) * (c[0]-a[0])

def crosses(a, b, c, d):
    return orientation(a, b, c) * orientation(a, b, d) < 0 and orientation(c, d, a) * orientation(c, d, b) < 0

def count_crossings(doc):
    nodes = {n['id']: n for n in doc['nodes']}
    segments = []
    for e in doc['edges']:
        if e['fromNode'] not in nodes or e['toNode'] not in nodes:
            raise ValueError('Missing edge endpoint: ' + e['id'])
        segments.append((e['id'], e['fromNode'], e['toNode'],
                         port(nodes[e['fromNode']], e.get('fromSide')),
                         port(nodes[e['toNode']], e.get('toSide'))))
    count = 0
    for i, a in enumerate(segments):
        for b in segments[i+1:]:
            if a[1] in (b[1], b[2]) or a[2] in (b[1], b[2]):
                continue
            if crosses(a[3], a[4], b[3], b[4]):
                count += 1
    return count

def overlaps(doc):
    found = []
    for i, a in enumerate(doc['nodes']):
        for b in doc['nodes'][i+1:]:
            w = min(a['x']+a['width'], b['x']+b['width'])-max(a['x'], b['x'])
            h = min(a['y']+a['height'], b['y']+b['height'])-max(a['y'], b['y'])
            if w > 0 and h > 0:
                found.append([a['id'], b['id']])
    return found

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--original', type=Path, required=True)
    parser.add_argument('--candidate', type=Path, required=True)
    args = parser.parse_args()
    original = json.loads(args.original.read_text(encoding='utf-8'))
    candidate = json.loads(args.candidate.read_text(encoding='utf-8'))
    if original['edges'] != candidate['edges']:
        parser.error('Cannot compare layouts with unequal edge sets')
    outcome = {
        'edge_count': len(original['edges']),
        'nodes': len(original['nodes']),
        'original_overlapping_pairs': overlaps(original),
        'candidate_overlapping_pairs': overlaps(candidate),
        'original_approx_straight_line_crossings': count_crossings(original),
        'candidate_approx_straight_line_crossings': count_crossings(candidate),
        'scope': ('Center-of-side straight-line proxy. Actual Obsidian Canvas can '
                  'use a different edge geometry; no native-app conclusion.')}
    print(json.dumps(outcome, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
