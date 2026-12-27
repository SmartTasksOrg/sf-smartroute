"""Does this match what you're seeing?  —  sf-smartroute symptom reproduction.

    python -m pytest tests/test_symptoms.py -q
    python tests/test_symptoms.py

Uses the real public API on small example inputs you can edit to match your own case.
"""
import sf_smartroute.core as sr
A = sr.Agent

def check_symptom_risky_agent_is_blocked():
    """SYMPTOM: an agent ran with code_exec/delete it should never have had."""
    risky = sr.route([A("x", ["code_exec", "delete"])])[0]
    assert risky.allowed is False
    return risky

def check_symptom_trusted_agent_is_cleared():
    """SYMPTOM: gating blocks everything and nothing can run."""
    t = sr.trust(A("reader", ["read", "network"]))
    assert t.allowed is True
    return t


# --- pytest entry points (assertions live in the check_* functions above) ---
def test_symptom_risky_agent_is_blocked():
    check_symptom_risky_agent_is_blocked()
def test_symptom_trusted_agent_is_cleared():
    check_symptom_trusted_agent_is_cleared()


if __name__ == "__main__":
    print("=" * 72)
    print("sf-smartroute — do these symptoms match yours?")
    print("=" * 72)
    risky = check_symptom_risky_agent_is_blocked()
    print("\n[1] 'An agent ran with capabilities it should never have had.'")
    print(f"    route(code_exec+delete) -> allowed={risky.allowed}  reason={risky.reason[:70]}")
    t = check_symptom_trusted_agent_is_cleared()
    print("\n[2] 'Gating blocked everything.'")
    print(f"    trust(read+network) -> allowed={t.allowed} score={t.score}  -> routine agent runs")
    print("\nEdit the inputs above to match your own case and re-run.")
    print("ALL CHECKS PASSED - demonstrated on these example inputs.")
    print("(The control fired on these cases; engineering validity, not a field-efficacy claim.)")
