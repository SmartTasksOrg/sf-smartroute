# sf-smartroute — route only what you trust — gate agents and tools by trust score

**Decide which agents and tools are cleared to run, by capability and trust — before they act.**

```
pip install sf-smartroute        # one command · imports out of the box
```

Keywords: agent trust scoring · tool allowlisting · capability gating · least privilege agents · AI tool authorization · agent routing · guardrails.

🏛 **Maps to:** NIST AC/SC · ISO 27001 A.5 · EU AI Act Art.15 — supporting technical controls + audit evidence, **not** a compliance product (see COMPLIANCE-CROSSWALK.md; not legal advice).

---

## 🔎 Symptoms you may be seeing

- An agent ran with **capabilities it shouldn't have had** (code_exec, delete).
- You have **no trust score** to decide what's cleared to run.
- Allowlisting is **ad hoc** and lives in people's heads.
- A **risky tool slipped through** because nothing scored it first.

## 👥 Who this is for

Platform and security teams deciding which agents/tools may run, and with what powers.

## ⚠️  The problem

Not every agent deserves every capability. Without a score and an allowlist, 'can it run?' is answered by whoever wired it, not by policy.

## 🔥  The risk

| if this happens … | area | unchecked |
|---|---|:--:|
| risky capability, no gate | least privilege | ✕ runs |
| unknown tool, trusted anyway | tool authorization | ✕ cleared |
| no trust score | policy | ✕ ad hoc |

## ✅  The solution

```python
from sf_smartroute.core import route, trust, Agent
trust(Agent("reader", ["read", "network"]))          # TrustScore(allowed=True)
route([Agent("x", ["code_exec", "delete"])])          # [RouteDecision(allowed=False, ...)]
```

## 🔌  Snaps into your stack

| you have | the one line |
|---|---|
| one agent | `trust(agent, allowlist=…)` → TrustScore |
| many agents | `route(agents, allowlist=…)` → decisions |
| per-capability risk | `risk={...}`, `min_score=…` |

## ▶  Reproduce *your* symptom in 60 seconds

```
python -m pytest tests/test_symptoms.py -q
python tests/test_symptoms.py
```

## 🔬  Proof

```
 ✓ imports out of the box
 ✓ trust()/route() score capabilities against an allowlist
 ✓ symptom tests pass — real route() clearing a reader, blocking a risky agent
```

## 🧩 The rest of the stack — this is one control; the family is the moat

| the gap this package doesn't close alone | the sibling that does |
|---|---|
| attest the agent | **sf-smarthardwareguard** |
| authorize the action | **sf-smartdelegate** |
| gate / kill | **sf-smartgate** |
| cost-aware routing | **sf-smartllmcost** |

Closure is a property of the **stack** (24 installable packages + `iaiso-layer0-governor`, the out-of-process Layer-0 enforcer) plus the infra you run (egress proxy, the hypervisor/KVM host) — not of any single package.

Part of the IAIso / Smart family. Apache-2.0.
