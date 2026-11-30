---
name: repair-intent-gate
description: Gate repair requests before any mutation so the AI fixes the requested class of problem instead of substituting a transform. Use when a user asks to polish, clean up, make parts read as one, hide a visible back face, fix composition, or change size. Requires request classification, an intent mirror with a 0-100 confidence score, a locked hero camera, face identity, a before/after assertion, and an explicit forbidden-operation check. Tool-agnostic.
metadata:
  short-description: Mirror intent before mutating, and block transform-as-polish
---

# Repair Intent Gate

Load this skill **before any repair mutation**. It is a gate, not a generation skill. Its job is to stop the AI from replacing an appearance complaint with a transform, and to prove that the AI and the user mean the same thing before any change is made.

## Non-negotiable rules

1. Classify the request before any tool call. The class decides which operations are allowed.
2. A word that means polish, continuity, or a visible back face puts the request in `surface/finish`. **Rotate is not polish.**
3. Write an intent mirror in the user's words. Do not replace it with a technical plan.
4. Never invent a decisive assumption. If a decisive detail is missing, ask. If it is in the brief, label it `from brief`.
5. Score intent from 0 to 100. The score belongs to the intent, not to confidence in the plan.
6. Lock the hero camera before repairing. "Front" means the direction of the camera, not the direction of the object.
7. Give each face an identity: `front`, `side`, `rear`, `roof`. "Rear" is a geometric property, not an orientation result.
8. Write a before/after assertion. After the repair, verify the assertion. If it failed, undo the pass.
9. Do not duplicate a module to solve "too small". Scale one volume instead.
10. Do not expand a localized repair into a global transform. Escalate and ask if the repair requires structural change.
11. Truthful provenance: AI-assisted.
12. Target is a **human-made-feel repair**: a motivated, localized decision tied to the request and the object's logic, never transform-as-polish or generic uniformity.

Read supporting references as needed:

- [intent-classification.md](references/intent-classification.md) **first**, before planning any repair.
- [camera-and-face-identity.md](references/camera-and-face-identity.md) for hero view, face IDs, and backface policy.
- [repair-tells.md](references/repair-tells.md) when auditing a repair or a failed attempt.
- [tests/building-facade.md](tests/building-facade.md) for a worked example of continuity versus rotation.

## Activation routing

Use the **full gate** for any repair request, including polish, continuity, size, facing, uniqueness, or "make it look right".

Use a **localized route** only when the user names an exact region or property and no design decision is involved. In that route:

1. Still classify the request, write the intent mirror, and lock the hero view.
2. Make only the requested edit with the smallest sufficient tool set.
3. Re-check the assertion for that region.
4. Audit before export.

Escalate to the full gate if orientation, face identity, scale, composition, or an approved master would change.

## Companion routing

This skill gates repair intent; it does not author assets. Consult another skill only when the gate escalates into a design or medium decision. No skill depends on another.

| Signal | Companion | Scope |
| --- | --- | --- |
| Escalated mesh form, budget, or edge change | `low-mid-poly-craft` | new mesh contract only |
| Escalated voxel grid, volume, or palette change | `voxel-craft-contract` | new build contract only |
| Escalated sprite canvas, palette, or outline change | `pixel-craft-contract` | new sprite contract only |
| Substrate, scale, or light-response decision | `texture-intent-contract` | surface decisions only |
| Full cross-domain audit before export | `tessel-human-made-craft` | audit only |

Do not consult a companion for a bounded fix that stays inside the locked hero view and the declared class.

## Required classification

Read the user's words, not the desired implementation. Map them to exactly one class:

| Class | Typical wording | Allowed | Forbidden |
| --- | --- | --- | --- |
| `surface/finish` | polish, clean up, read as one, shows the back, continuity | facade, material, detail, color, transition | rotate, mirror, scale, duplicate, move |
| `form/scale` | too small, too short, taller | volume, height, proportion | duplicate |
| `orientation` | face that way, turn 90 degrees, point it there | rotate | silent facade changes |
| `composition` | not unique, too uniform, more hierarchy | hierarchy, variation, ordering | copy-paste modules |

If the wording fits more than one class, choose the class that matches the **visible symptom**, then ask before doing anything else. Record it in the repair plan as `Request class: <surface/finish | form/scale | orientation | composition>`.

## Intent mirror and confidence score

Before any tool call, write the mirror as one line with all five parts:

```text
Intent mirror: You want: <goal in the user's words> | Seen from: <locked hero view> | I will change: <allowed operations> | I will not change: <forbidden operations> | Success means: <checkable assertion>
Assumption basis: asked / from brief / invented
Intent confidence: <0-100>
Intent confirmation: confirmed / pending / corrected
```

Score the intent, not the plan:

| Score | State | Action |
| --- | --- | --- |
| 0-40 | Decisive detail missing or wording conflicts | Stop. Ask. |
| 41-70 | Class known, hero view or face identity inferred | Ask for confirmation. |
| 71-89 | Class, view, and assertion clear, no user confirmation | Proceed only with a low-risk repair. Mark confirmation pending. |
| 90-100 | User confirmed the intent mirror | Proceed. Done only after the post-check. |

Assumption basis:

- `asked` — the user answered a direct question.
- `from brief` — the value is stated in the brief.
- `invented` — the AI supplied a decisive value that was never given. This fails the gate.

Gate rules:

- `invented` always fails.
- `corrected` always fails. Rewrite the mirror and ask again.
- `confirmed` requires a score of at least 90.
- A score of 90 or above requires `confirmed`.
- `pending` with a score below 71 fails.
- A score below 71 always stops the session.

If the user cannot confirm, keep the repair low-risk and leave confirmation pending. Do not claim shared intent from tool output alone.

## Camera frame contract

Write these fields before the repair:

```text
Hero view: <camera and direction>
Front face id: <facade identity>
Visible faces from hero: <faces>
Backface policy: hidden / intentional
Invariant: <what must remain true>
```

Every operation is judged from the hero view. An operation that solves the problem from another angle is not a repair.

## Face identity map

```text
face id | surface role | allowed in hero view | owner region
front   | primary facade | yes | main volume
rear    | service side   | no  | rear volume
```

If both sides are modeled as `rear`, rotation cannot fix the problem. Build a proper `front` facade on the visible side.

## Before/after assertion

Write the planned operations and one checkable sentence before mutating:

```text
Planned operations: <allowed operations for the class>
Assertion: after the repair, the hero view sees the front facade of both volumes; no rear facade is visible.
Provenance: AI-assisted
```

After mutating, verify it. If the render cannot be seen, ask the user to confirm. Do not claim success from tool output alone.

## Tool discipline

Verify tool names and schemas in the active session (`tools/list` for MCP tools). Never rely on remembered argument names. Use the smallest sufficient tool set for the current pass.

Resolve `scripts/check_repair_intent.py` relative to this `SKILL.md`'s directory, not the user's project root. Run the gate before mutating:

```bash
python3 <skill-dir>/scripts/check_repair_intent.py repair-plan.md
```

The script checks class, intent mirror, assumption basis, confidence score, confirmation, camera frame, face identity, backface policy, forbidden operations, assertion, and provenance. If shell execution is unavailable, check those fields manually against the repair plan and state that the gate was checked by hand; never claim the script ran. A failed gate means no mutation and no partial fixes.

## Definition of done

All ten must be `yes`:

1. Request class chosen from the user's wording.
2. Intent mirror written with all five parts, in the user's words.
3. Assumption basis is `asked` or `from brief`; no decisive assumption invented.
4. Intent score 0-100 recorded and consistent with confirmation.
5. Hero view and front face ID recorded.
6. Face identity map covers the affected faces.
7. Backface policy stated.
8. Forbidden operations checked; assertion written before mutation.
9. Intent mirror confirmed, or pending only for a low-risk repair with score 71-89.
10. Assertion verified after mutation, or user-confirmed; provenance states AI-assisted.

## Hard failures

- Rotating, mirroring, scaling, or duplicating to answer a `surface/finish` request.
- Duplicating a module to answer "too small".
- Inventing a decisive assumption instead of asking.
- Scoring intent below 71 and continuing the repair.
- Marking intent `confirmed` below 90, or `pending` at 90 or above.
- Using `corrected` as approval instead of writing a new mirror.
- Changing face identity without recording it.
- Losing the hero view frame during the repair.
- Claiming the assertion passed without seeing or confirming the render.
- Treating a structural change as a localized polish.

## Repair discipline

One deliberate change at a time. Restate the class, the intent mirror, the hero view, and the assertion before each pass. Prefer a localized edit over regenerating the whole asset. Undo a pass that breaks the assertion. If the class is wrong, stop and reclassify instead of continuing.
