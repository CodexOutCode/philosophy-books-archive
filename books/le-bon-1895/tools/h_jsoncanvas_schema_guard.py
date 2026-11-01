"""Check JSON Canvas 1.0 structural requirements without modifying source.

python books/le-bon-1895/tools/h_jsoncanvas_schema_guard.py \\
  books/le-bon-1895/04-visuals/claim-workbench.canvas \\
  books/le-bon-1895/05-audit/H-X06-LAYOUT-CANDIDATE.canvas \\
  books/le-bon-1895/05-audit/H-X06-LAYOUT-CANDIDATE-V2.canvas

Does not establish Obsidian-native import, editing or roundtrip.
"""
import argparse
import json
from pathlib import Path

TYPES = {'text', 'file', 'link', 'group'}
SIDES = {'top', 'right', 'bottom', 'left'}
ENDS = {'none', 'arrow'}


def audit(document):
    errors = []
    if not isinstance(document, dict):
        return ['root must be object'], {}
    nodes, edges = document.get('nodes', []), document.get('edges', [])
    if not isinstance(nodes, list) or not isinstance(edges, list):
        return ['nodes and edges must be arrays'], {}
    ids, edge_ids = set(), set()
    for node in nodes:
        if not isinstance(node, dict):
            errors.append('node is not object')
            continue
        ident = node.get('id')
        if not isinstance(ident, str) or not ident:
            errors.append('invalid node ID')
            continue
        if ident in ids:
            errors.append('duplicate node ID ' + ident)
        ids.add(ident)
        kind = node.get('type')
        if kind not in TYPES:
            errors.append('unsupported node type ' + ident)
        for key in ('x', 'y', 'width', 'height'):
            value = node.get(key)
            if type(value) is not int:
                errors.append(f'{ident}.{key} must be integer')
            elif key in ('width', 'height') and value <= 0:
                errors.append(f'{ident}.{key} must be positive')
        required = {'text': 'text', 'link': 'url', 'file': 'file'}.get(kind)
        if required and not isinstance(node.get(required), str):
            errors.append(f'{ident}.{required} required string')
    for edge in edges:
        if not isinstance(edge, dict):
            errors.append('edge is not object')
            continue
        ident = edge.get('id')
        if not isinstance(ident, str) or not ident:
            errors.append('invalid edge ID')
            continue
        if ident in edge_ids:
            errors.append('duplicate edge ID ' + ident)
        edge_ids.add(ident)
        if edge.get('fromNode') not in ids or edge.get('toNode') not in ids:
            errors.append('dangling edge ' + ident)
        for key in ('fromSide', 'toSide'):
            if key in edge and edge[key] not in SIDES:
                errors.append(ident + '.' + key + ' invalid')
        for key in ('fromEnd', 'toEnd'):
            if key in edge and edge[key] not in ENDS:
                errors.append(ident + '.' + key + ' invalid')
        if 'label' in edge and not isinstance(edge['label'], str):
            errors.append(ident + '.label invalid')
    return errors, {'nodes': len(nodes), 'edges': len(edges),
                    'text_nodes': sum(n.get('type') == 'text' for n in nodes if isinstance(n, dict)),
                    'link_nodes': sum(n.get('type') == 'link' for n in nodes if isinstance(n, dict))}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('paths', nargs='+', type=Path)
    args = parser.parse_args()
    failed = False
    for path in args.paths:
        errors, counts = audit(json.loads(path.read_text(encoding='utf-8')))
        print(json.dumps({'file': str(path), 'status': 'FAIL' if errors else 'PASS',
                          'errors': errors, **counts}, ensure_ascii=False))
        failed |= bool(errors)
    if failed:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
