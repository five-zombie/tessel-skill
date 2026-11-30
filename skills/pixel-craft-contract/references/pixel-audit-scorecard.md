# Pixel Audit Scorecard

Convert the three audit levels into numbers before export. Example sprites are never the standard.

## Required block

```text
## Audit score

1x readability: <0-100>
1x readability evidence: <one concrete observation>
Target zoom read: <0-100>
Target zoom read evidence: <one concrete observation>
Palette + grid discipline: <0-100>
Palette + grid discipline evidence: <one concrete observation>
Verification: seen / user-confirmed / none
```

Weights: 1x readability 40, target zoom read 30, palette + grid discipline 30.

Pass rule:

```text
overall >= 80
no level below 60
Verification is seen or user-confirmed
```

`none` always fails. Tool output alone is not verification.

## Level 1: 1x readability

| Score | Condition |
| --- | --- |
| 90-100 | Signature reads instantly at native size; value hierarchy clear; no outline or dither help |
| 70-89 | Reads correctly; signature or value hierarchy is weak |
| 50-69 | Recognizable only with outline or zoom |
| 0-49 | Unreadable at native size |

## Level 2: target zoom read

| Score | Condition |
| --- | --- |
| 90-100 | Same pixels hold at target zoom; no new noise or blur; nearest-neighbor only |
| 70-89 | Minor scaling artifact; core pixels intact |
| 50-69 | Detail merges into noise or disappears |
| 0-49 | Image breaks when scaled |

## Level 3: palette + grid discipline

| Score | Condition |
| --- | --- |
| 90-100 | All colors in palette; ramps ordered; integer coordinates; no anti-aliasing or subpixel marks |
| 70-89 | One ramp or grid issue; no off-palette color |
| 50-69 | Off-palette color or visible ramp drift |
| 0-49 | Anti-aliasing, subpixel marks, or broken grid |

## Repair routing

| Failed level | Next pass |
| --- | --- |
| 1x readability | Re-block silhouette and value steps; no added pixels |
| Target zoom read | Remove zoom-only marks; re-export nearest-neighbor |
| Palette + grid discipline | Repair ramp and grid integrity before adding detail |
| Verification | Ask the user to confirm, or stop |

After any repair, re-score all three levels. Do not carry a previous score forward.

Run `python3 <skill-dir>/scripts/score_pixel_audit.py <audit-report>` before export, resolving `<skill-dir>` relative to this skill's `SKILL.md`, not the user's project root.
