#!/usr/bin/env python3
"""Propositional stress test; does not prove Kant's premises or objective normativity."""
from itertools import product


def implies(p, q):
    return not p or q


def check():
    failures = []
    third_witness = []
    objectivity_counterexamples = []
    worth_counterexamples = []
    for A, F, M, T, O, W in product((False, True), repeat=6):
        core = implies(A, F or M) and implies(A, not M)
        if core and not implies(A, F):
            failures.append((A, F, M, T, O, W))
        relaxed = implies(A, F or M or T) and implies(A, not M)
        if relaxed and not implies(A, F):
            third_witness.append((A, F, M, T, O, W))
        if A and F and not O:
            objectivity_counterexamples.append((A, F, M, T, O, W))
        if A and F and not W:
            worth_counterexamples.append((A, F, M, T, O, W))
    assert not failures, "exhaustive formal/material premises imply formal ground"
    assert (True, False, False, True, False, False) in third_witness
    assert objectivity_counterexamples, "F alone does not entail objective law"
    assert worth_counterexamples, "F alone does not entail moral worth"
    return {"truth_assignments": 64, "conditional_inference_valid": True,
            "third_alternative_witness": [True, False, False, True, False, False],
            "F_implies_O_not_proven": True, "F_implies_W_not_proven": True}


if __name__ == "__main__":
    print(check())
