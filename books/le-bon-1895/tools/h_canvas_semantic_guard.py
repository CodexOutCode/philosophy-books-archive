"""H/X06 order-independent semantic graph/Canvas data fidelity guard.

Order of JSON Canvas nodes/edges is NOT a semantic invariant. Third-party
applications may reorder arrays when saving. This checks the 119 relations by
unique (fromNode, toNode) pairs and the 31 established display-label aliases.

python tools/h_canvas_semantic_guard.py --graph 04-visuals/argument-network-complete.json \\
  --canvas 04-visuals/claim-workbench.canvas \\
  --mapping 05-audit/H-X06-EDGE-SEMANTICS-MAPPING.json \\
  --candidate 05-audit/H-X06-LAYOUT-CANDIDATE-V2.canvas

No native Obsidian import/export or clickthrough is claimed.
"""
import argparse
import json
from pathlib import Path


def unique_by_pair(edges, source, target):
    indexed = {}
    for edge in edges:
        key = (edge[source], edge[target])
        if key in indexed:
            raise ValueError('Nonunique edge endpoints: %r' % (key,))
        indexed[key] = edge
    return indexed


def unique_by_id(elements):
    indexed = {}
    for item in elements:
        key = item['id']
        if key in indexed:
            raise ValueError('Duplicate ID: %r' % key)
        indexed[key] = item
    return indexed


def compare(graph, canvas, mapping, candidate=None):
    errors = []
    ge = unique_by_pair(graph['edges'], 'source', 'target')
    ce = unique_by_pair(canvas['edges'], 'fromNode', 'toNode')
    nodes = unique_by_id(canvas['nodes'])
    alias_list = mapping['mappings']
    aliases = unique_by_id([{'id': m['canvas_edge_id'], **m} for m in alias_list])
    detected_alias_ids = set()
    if len(ge) != len(ce) or set(ge) != set(ce):
        errors.append('Semantic graph / Canvas edge endpoints differ')
    for key in sorted(set(ge) & set(ce)):
        graph_edge, c = ge[key], ce[key]
        ident = c['id']
        expected_end = {'none': 'none', 'forward': 'arrow'}.get(graph_edge.get('direction'))
        if expected_end is not None and c.get('toEnd') != expected_end:
            errors.append('Direction changed: ' + ident)
        semantic, visible = graph_edge['type'], c.get('label')
        if semantic != visible:
            detected_alias_ids.add(ident)
            a = aliases.get(ident)
            if (a is None or a['semantic_type'] != semantic or
                a['visible_label'] != visible or a['from'] != c['fromNode'] or
                a['to'] != c['toNode']):
                errors.append('Unknown/altered semantic alias: ' + ident)
        elif ident in aliases:
            errors.append('Unexpected stale semantic alias: ' + ident)
    if set(aliases) != detected_alias_ids:
        errors.append('Alias registry does not match current graph')
    if candidate is not None:
        base_edges = unique_by_id(canvas['edges'])
        candidate_edges = unique_by_id(candidate['edges'])
        if base_edges != candidate_edges:
            errors.append('Candidate modified graph edges beyond ordering')
        old_nodes = nodes
        newer_nodes = unique_by_id(candidate['nodes'])
        if set(old_nodes) != set(newer_nodes):
            errors.append('Candidate modified node IDs')
        for key in set(old_nodes) & set(newer_nodes):
            before = {k: v for k, v in old_nodes[key].items() if k not in ('x', 'y')}
            after = {k: v for k, v in newer_nodes[key].items() if k not in ('x', 'y')}
            if before != after:
                errors.append('Candidate modified node data beyond coordinates: ' + key)
    return {'semantic_edge_count': len(ge), 'canvas_edge_count': len(ce),
            'document_nodes': len(nodes), 'registered_label_aliases': len(aliases),
            'detected_label_aliases': len(detected_alias_ids),
            'order_invariant': True, 'errors': errors,
            'status': 'FAIL' if errors else 'PASS'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('graph', 'canvas', 'mapping'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--candidate', type=Path)
    args = parser.parse_args()
    def load(path):
        return json.loads(path.read_text(encoding='utf-8'))
    result = compare(load(args.graph), load(args.canvas), load(args.mapping),
                     load(args.candidate) if args.candidate else None)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result['status'] != 'PASS':
        raise SystemExit(1)

if __name__ == '__main__':
    main()
