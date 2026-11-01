"""Read-only X06 geometry and semantic-fidelity guard for a Canvas candidate.

python tools/h_canvas_geometry_guard.py --original 04-visuals/claim-workbench.canvas \
    --candidate 05-audit/H-X06-LAYOUT-CANDIDATE.canvas

No application import is claimed. Does not write to the source/candidate.
"""
import argparse
import json
from pathlib import Path

def overlaps(nodes):
    result = []
    for i, a in enumerate(nodes):
        for b in nodes[i+1:]:
            w = min(a['x'] + a['width'], b['x'] + b['width']) - max(a['x'], b['x'])
            h = min(a['y'] + a['height'], b['y'] + b['height']) - max(a['y'], b['y'])
            if w > 0 and h > 0:
                result.append({'a': a['id'], 'b': b['id'], 'width': w, 'height': h})
    return result

def compare(original, candidate):
    source_nodes = {n['id']: n for n in original['nodes']}
    revised_nodes = {n['id']: n for n in candidate['nodes']}
    unique_nodes = len(source_nodes) == len(original['nodes']) == len(revised_nodes) == len(candidate['nodes'])
    identical_ids = set(source_nodes) == set(revised_nodes)
    unchanged_edges = original['edges'] == candidate['edges']
    changed_coordinates = []
    unchanged_contents = True
    for ident in set(source_nodes) & set(revised_nodes):
        before, after = source_nodes[ident], revised_nodes[ident]
        if {k: v for k, v in before.items() if k not in ('x', 'y')} != {k: v for k, v in after.items() if k not in ('x', 'y')}:
            unchanged_contents = False
        if (before['x'], before['y']) != (after['x'], after['y']):
            changed_coordinates.append(ident)
    endpoints = all(e['fromNode'] in revised_nodes and e['toNode'] in revised_nodes
                    for e in candidate['edges'])
    positive_dimensions = all(n['width'] > 0 and n['height'] > 0
                              for n in candidate['nodes'])
    original_intersections, candidate_intersections = overlaps(original['nodes']), overlaps(candidate['nodes'])
    result = {'original_nodes': len(original['nodes']), 'candidate_nodes': len(candidate['nodes']),
              'original_edges': len(original['edges']), 'candidate_edges': len(candidate['edges']),
              'overlaps_before': original_intersections, 'overlaps_after': candidate_intersections,
              'moved_nodes': sorted(changed_coordinates), 'node_ids_unique': unique_nodes,
              'node_ids_unchanged': identical_ids, 'node_non_coordinate_content_unchanged': unchanged_contents,
              'all_edges_byte_structurally_equal': unchanged_edges,
              'all_edges_have_valid_endpoints': endpoints,
              'positive_dimensions': positive_dimensions,
              'status': 'pass' if (unique_nodes and identical_ids and unchanged_contents and
                                  unchanged_edges and endpoints and positive_dimensions and
                                  not candidate_intersections) else 'fail'}
    return result

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--original', required=True, type=Path)
    ap.add_argument('--candidate', required=True, type=Path)
    args = ap.parse_args()
    original = json.loads(args.original.read_text(encoding='utf-8'))
    candidate = json.loads(args.candidate.read_text(encoding='utf-8'))
    report = compare(original, candidate)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if report['status'] != 'pass':
        raise SystemExit(1)

if __name__ == '__main__':
    main()
