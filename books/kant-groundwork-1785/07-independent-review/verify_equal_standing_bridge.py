"""Finite countermodel audit for Agent A G2 (not a Kantian proof engine).

Premises deliberately test ONLY equality of legislative standing and
role-anonymous treatment, not Kant's full Formula of Universal Law.
Run with plain Python 3; no CI, dependencies, or GitHub Actions.
"""
from itertools import product
from json import dumps


def models():
    # Two rational subjects with equal co-legislative standing by stipulation.
    # R_ab means that a respects b as a protected subject of its action.
    for respect_ab, respect_ba in product((False, True), repeat=2):
        yield {
            "rational_a": True,
            "rational_b": True,
            "standing_a": True,
            "standing_b": True,
            "respect_ab": respect_ab,
            "respect_ba": respect_ba,
        }


def role_anonymous(m):
    """Exchanging agent/patient roles does not change verdict."""
    return m["respect_ab"] == m["respect_ba"]


def reciprocal_respect(m):
    return m["respect_ab"] and m["respect_ba"]


def bridge_protects_standing(m):
    """Explicit, ethically substantive premise; NOT pure equality."""
    return (not m["standing_a"] or m["respect_ba"]) and (
        not m["standing_b"] or m["respect_ab"]
    )


def audit():
    all_models = list(models())
    weak_models = [m for m in all_models if role_anonymous(m)]
    weak_countermodels = [m for m in weak_models if not reciprocal_respect(m)]
    bridged_models = [m for m in weak_models if bridge_protects_standing(m)]
    bridged_countermodels = [m for m in bridged_models if not reciprocal_respect(m)]
    assert len(all_models) == 4
    assert len(weak_models) == 2
    assert len(weak_countermodels) == 1
    assert len(bridged_models) == 1
    assert not bridged_countermodels
    assert weak_countermodels[0]["respect_ab"] is False
    assert weak_countermodels[0]["respect_ba"] is False
    return {
        "scope": "two-agent finite schema, not full Kantian universalisability",
        "all_models": len(all_models),
        "weak_role_anonymous_models": len(weak_models),
        "weak_countermodels": weak_countermodels,
        "with_explicit_protection_bridge_models": len(bridged_models),
        "with_explicit_protection_bridge_countermodels": len(bridged_countermodels),
        "verdict": "equal standing plus symmetric treatment does NOT entail reciprocal respect",
    }


if __name__ == "__main__":
    print(dumps(audit(), ensure_ascii=False, indent=2))
