# Audit Scorecard

Turn the three audit levels into numbers. Example meshes and example low-poly assets are not a standard; score the mesh against the contract only.

## Required block

```text
## Audit score

Target-size read: <0-100>
Target-size read evidence: <one concrete observation>
Turntable read: <0-100>
Turntable read evidence: <one concrete observation>
Topology + budget: <0-100>
Topology + budget evidence: <one concrete observation>
Verification: seen / user-confirmed / none
```

Weights: target-size read 40, turntable read 30, topology + budget 30.

Pass rule:

```text
overall >= 80
no level below 60
Verification is seen or user-confirmed
```

`none` always fails. Tool output alone is not verification. If the render cannot be seen, ask the user to confirm the first two levels.

## Level 1: target-size read

| Score | Condition |
| --- | --- |
| 90-100 | Signature reads instantly; grounded; weight shift present; no texture or lighting help |
| 70-89 | Reads correctly; signature is weak or the mass is centered |
| 50-69 | Recognizable only with effort; signature depends on detail |
| 0-49 | Unreadable in silhouette |

## Level 2: turntable read

| Score | Condition |
| --- | --- |
| 90-100 | Silhouette holds from all angles; materials distinct; hard/soft edges behave; no repeat tell |
| 70-89 | One minor angle issue; core signature stable |
| 50-69 | Fails at some angles; repeated module or mirrored detail becomes obvious |
| 0-49 | Form collapses on rotation |

## Level 3: topology + budget

| Score | Condition |
| --- | --- |
| 90-100 | Within budget; no n-gon at joints; poles hidden; deformation zones clean |
| 70-89 | Within budget; minor pole placement or unused loop |
| 50-69 | Over budget or visible pole on silhouette |
| 0-49 | N-gon at joint, flipped face, or broken deformation zone |

## Repair routing

| Failed level | Next pass |
| --- | --- |
| Target-size read | Re-block proportion and signature; no added facets |
| Turntable read | Fix the visible face or repeated module, not the camera |
| Topology + budget | Follow the budget repair order in `topology-budget.md` |
| Verification | Ask the user to confirm, or stop |

After any repair, re-score all three levels. Do not carry a previous score forward.

Run `python3 <skill-dir>/scripts/score_audit.py <audit-report>` before export, resolving `<skill-dir>` relative to this skill's `SKILL.md`, not the user's project root. See [lowpoly-audit.md](lowpoly-audit.md) for the qualitative checks behind each level.
