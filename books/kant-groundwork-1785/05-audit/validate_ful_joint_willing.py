#!/usr/bin/env python3
"""Offline propositional/sourcing audit of FUL simultaneity. No GitHub Actions.
Not a philosophical demonstration of the validity of the moral law.
Run --self-test-only for parser tests without a repository checkout;
run --self-test from within a checkout to inspect model plus mutations.
"""
import copy
import itertools
import json
import re
import sys
from pathlib import Path

MODEL = Path(__file__).resolve().parents[1] / '03-comparisons' / 'FUL-ZUGLEICH-PUBLIC-REASON-PREMISE-GATES.json'
EXPECTED = {'FUL1': False, 'FUL2': False, 'FUL3': False, 'FUL4': False,
            'FUL5': False, 'FUL6': False, 'FUL7': False, 'FUL8': True,
            'FUL9': True, 'FUL10': False, 'FUL11': False, 'FUL12': False}
TOKEN = re.compile(r'\s*(<->|->|[!&|()]|[A-Za-z_][A-Za-z_0-9]*)')


def parse(expression):
    tokens = TOKEN.findall(expression)
    if ''.join(tokens) != re.sub(r'\s+', '', expression):
        raise ValueError('invalid token: ' + expression)
    at = 0

    def atom():
        nonlocal at
        if at >= len(tokens):
            raise ValueError('missing atom')
        tok = tokens[at]
        at += 1
        if tok == '!':
            return ('not', atom())
        if tok == '(':
            node = equivalence()
            if at >= len(tokens) or tokens[at] != ')':
                raise ValueError('missing close parenthesis')
            at += 1
            return node
        if re.fullmatch(r'[A-Za-z_][A-Za-z_0-9]*', tok):
            return ('var', tok)
        raise ValueError('unexpected operator: ' + tok)

    def conjunction():
        nonlocal at
        lhs = atom()
        while at < len(tokens) and tokens[at] == '&':
            at += 1
            lhs = ('and', lhs, atom())
        return lhs

    def disjunction():
        nonlocal at
        lhs = conjunction()
        while at < len(tokens) and tokens[at] == '|':
            at += 1
            lhs = ('or', lhs, conjunction())
        return lhs

    def implication():
        nonlocal at
        lhs = disjunction()
        if at < len(tokens) and tokens[at] == '->':
            at += 1
            lhs = ('imp', lhs, implication())
        return lhs

    def equivalence():
        nonlocal at
        lhs = implication()
        while at < len(tokens) and tokens[at] == '<->':
            at += 1
            lhs = ('iff', lhs, implication())
        return lhs

    ast = equivalence()
    if at != len(tokens):
        raise ValueError('extra operator: ' + expression)
    return ast


def evaluate(ast, values):
    op = ast[0]
    if op == 'var':
        return values[ast[1]]
    if op == 'not':
        return not evaluate(ast[1], values)
    a = evaluate(ast[1], values)
    b = evaluate(ast[2], values)
    if op == 'and':
        return a and b
    if op == 'or':
        return a or b
    if op == 'imp':
        return (not a) or b
    if op == 'iff':
        return a == b
    raise ValueError('unknown tree operator')


def entails(case, variable_names):
    ps = [parse(s) for s in case['premises']]
    q = parse(case['conclusion'])
    for vals in itertools.product((False, True), repeat=len(variable_names)):
        env = dict(zip(variable_names, vals))
        if all(evaluate(p, env) for p in ps) and not evaluate(q, env):
            return False
    return True


def inspect(model):
    errors = []
    if (model.get('schema_version') != '0.1' or model.get('unit_id') != 'KG-P002'
            or model.get('status') != 'open_not_independently_reviewed'
            or model.get('primary_scope') != 'AA 4:393-400'
            or model.get('witnesses_1785_original_imaged') is not False
            or model.get('witnesses_1786_print80_imaged') is not False
            or model.get('V008_D1_no_upgrade') is not True):
        errors.append('scope/version/acceptance falsely upgraded')
    src = {x['id']: x for x in model.get('scholarly_sources', [])}
    if (len(src) != 3 or set(src) != {'KLEINGELD2017', 'WALSCHOTS2023', 'KLEINGELD2023'}
            or 'search_indexed' not in src.get('KLEINGELD2017', {}).get('read_tier', '')
            or any('publisher_full_open_HTML' not in src.get(k, {}).get('read_tier', '')
                   for k in ('WALSCHOTS2023', 'KLEINGELD2023'))):
        errors.append('scholar source tier or 2017 full-reading falsified')
    anchors = model.get('primary_anchors', [])
    if (len(anchors) != 8 or any(x.get('scope') != 'context_only' for x in anchors)):
        errors.append('cross-scope original text counted as pilot')
    cs = model.get('cases', [])
    if (len(cs) != 3 or {x.get('id') for x in cs} != {'PROMISE', 'TALENTS', 'NO_HELP'}
            or any(x.get('level') != 'interpretation_of_Kant_not_formal_bool_verdict'
                   or not x.get('extra_premise') for x in cs)):
        errors.append('concrete Kant examples simplified into invented Boolean observations')
    fixtures = model.get('logic_fixtures', [])
    indexed = {x.get('id'): x for x in fixtures}
    if len(fixtures) != 12 or set(indexed) != set(EXPECTED):
        errors.append('missing or duplicate truth fixtures')
    else:
        for name, correct in EXPECTED.items():
            item = indexed[name]
            vars_ = sorted(model.get('variables', {}))
            if item.get('expected_entails') is not correct or entails(item, vars_) is not correct:
                errors.append('bad entailment: ' + name)
            counter = item.get('countervaluation')
            if correct is False:
                if not isinstance(counter, dict):
                    errors.append('missing witness: ' + name)
                else:
                    try:
                        ps = [parse(s) for s in item['premises']]
                        valid = all(evaluate(x, counter) for x in ps) and not evaluate(parse(item['conclusion']), counter)
                    except KeyError:
                        valid = False
                    if not valid:
                        errors.append('countervaluation does not refute premises->conclusion: ' + name)
            elif not item.get('epistemic_warning'):
                errors.append('valid argument not distinguished from true philosophical bridge: ' + name)
    bridges = model.get('unresolved_bridges', [])
    if len(bridges) != 6 or any(x.get('status') != 'open' for x in bridges):
        errors.append('missing open bridges')
    guards = model.get('guards', {})
    if len(guards) != 10 or not all(x is True for x in guards.values()):
        errors.append('no-CI/source/independence gate removed')
    return errors


def parser_self_test():
    tests = [('A & B', {'A': True, 'B': False}, False),
             ('!A -> B', {'A': True, 'B': False}, True),
             ('!(A & B)', {'A': True, 'B': False}, True),
             ('A <-> B', {'A': True, 'B': False}, False),
             ('A -> (B | C)', {'A': True, 'B': False, 'C': True}, True)]
    for formula, env, value in tests:
        assert evaluate(parse(formula), env) is value, formula
    for bad in ('A -> ', 'A || B', '(A & B', 'A & & B'):
        try:
            parse(bad)
        except ValueError:
            pass
        else:
            raise AssertionError('bad formula accepted: ' + bad)
    return len(tests) + 4


def negative_self_test(data):
    assert not inspect(data), inspect(data)
    attacks = [
        ('pretend 1785 photo', lambda x: x.update(witnesses_1785_original_imaged=True)),
        ('pretend 1786 page80', lambda x: x.update(witnesses_1786_print80_imaged=True)),
        ('invent full 2017', lambda x: x['scholarly_sources'][0].update(read_tier='full_article_checked')),
        ('pass G2', lambda x: x.update(status='accepted')),
        ('expand pilot', lambda x: x['primary_anchors'][0].update(scope='pilot')),
        ('flip entailment', lambda x: x['logic_fixtures'][0].update(expected_entails=True)),
        ('false witness', lambda x: x['logic_fixtures'][0].update(countervaluation={'UL': True, 'C': True})),
        ('delete witness', lambda x: x['logic_fixtures'][1].pop('countervaluation')),
        ('accept bridge', lambda x: x['unresolved_bridges'][0].update(status='accepted')),
        ('make case proven', lambda x: x['cases'][0].update(level='automatic_boolean_fact')),
        ('claim action exists', lambda x: x['guards'].update(no_independent_philosophy_acceptance=False)),
        ('claim CI', lambda x: x['guards'].update(no_CI_or_Actions=False)),
    ]
    for label, mutate in attacks:
        bad = copy.deepcopy(data)
        mutate(bad)
        assert inspect(bad), 'fail-closed negative mutation was accepted: ' + label
    return len(attacks)


if __name__ == '__main__':
    count = parser_self_test()
    if '--self-test-only' in sys.argv:
        print('PASS: parser local self-tests:', count)
        raise SystemExit(0)
    data = json.loads(MODEL.read_text(encoding='utf-8'))
    errors = inspect(data)
    if errors:
        print('\n'.join('FAIL: ' + e for e in errors), file=sys.stderr)
        raise SystemExit(1)
    print('PASS: 12 independent truth fixtures and 6 unresolved philosophy bridges; no CI')
    if '--self-test' in sys.argv:
        print('PASS: rejected negative mutants:', negative_self_test(data))
