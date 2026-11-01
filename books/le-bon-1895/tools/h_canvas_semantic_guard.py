"""H/X06: verify 119 Canvas edges remain faithful to the semantic graph.

JSON Canvas edge.label is a display label, not a lossless machine-readable
relationship type. The sidecar records 31 intentional label/type differences.
No source or candidate files are modified. No Obsidian app test is implied.

python tools/h_canvas_semantic_guard.py \\
 --graph 04-visuals/argument-network-complete.json \\
 --canvas 04-visuals/claim-workbench.canvas \\
 --mapping 05-audit/H-X06-EDGE-SEMANTICS-MAPPING.json \\
 --candidate 05-audit/H-X06-LAYOUT-CANDIDATE-V2.canvas
"""
import argparse
import json
from pathlib import Path

def evaluate(graph, canvas, mapping, candidate=None):
    ge, ce = graph['edges'], canvas['edges']
    result = {'semantic_edges': len(ge), 'canvas_edges': len(ce),
              'edge_endpoint_mismatches': [], 'direction_mismatches': [],
              'unrecorded_label_type_differences': [],
              'incorrect_mappings': [], 'candidate_edge_changes': []}
    if len(ge) != len(ce):
        result['error'] = 'edge count differs'
        return result
    aliases = {m['canvas_edge_id']: m for m in mapping['mappings']}
    observed = set()
    for i, (g, c) in enumerate(zip(ge, ce)):
        ident = c['id']
        if (g['source'], g['target']) != (c['fromNode'], c['toNode']):
            result['edge_endpoint_mismatches'].append(ident)
        expected_end = {'none': 'none', 'forward': 'arrow'}.get(g.get('direction'))
        if expected_end is not None and c.get('toEnd') != expected_end:
            result['direction_mismatches'].append(ident)
        if c.get('label') != g['type']:
            a = aliases.get(ident)
            observed.add(ident)
            if a is None:
                result['unrecorded_label_type_differences'].append(ident)
            elif (a['position'] != i or a['semantic_type'] != g['type']
                  or a['visible_label'] != c.get('label')
                  or a['from'] != c['fromNode'] or a['to'] != c['toNode']):
                result['incorrect_mappings'].append(ident)
        elif ident in aliases:
            result['incorrect_mappings'].append(ident)
    unexpected = set(aliases) - observed
    result['incorrect_mappings'].extend(sorted(unexpected))
    if candidate is not None:
        if candidate['edges'] != canvas['edges']:
            result['candidate_edge_changes'].append('candidate differs from original')
        if len(candidate['nodes']) != len(canvas['nodes']):
            result['candidate_edge_changes'].append('candidate node count changed')
    result['display_semantic_type_aliases'] = len(observed)
    result['status'] = 'PASS' if all(not v for k, v in result.items()
                                   if isinstance(v, list)) and 'error' not in result else 'FAIL'
    return result

def main():
    ap = argparse.ArgumentParser()
    for key in ('graph', 'canvas', 'mapping'):
        ap.add_argument('--' + key, type=Path, required=True)
    ap.add_argument('--candidate', type=Path)
    args = ap.parse_args()
    def load(path):
        return json.loads(path.read_text(encoding='utf-8'))
    result = evaluate(load(args.graph), load(args.canvas),
                      load(args.mapping), load(args.candidate) if args.candidate else None)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result['status'] != 'PASS':
        raise SystemExit(1)

if __name__ == '__main__':
    main()
