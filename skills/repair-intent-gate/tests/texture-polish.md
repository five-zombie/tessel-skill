# Fictional Session: Metal Surface Polish

Dry-run eval for a finish complaint on a prop. No example asset or showcase model is used.

## 1. Request

> "The brass surface looks rough. Polish it so it reads as one material from the front."

Visible symptom: inconsistent surface response. No size, direction, or placement change was requested.

## 2. Gate classification

Request class: surface/finish
Evidence: "looks rough", "polish", "reads as one material"
Forbidden operations: rotate, mirror, scale, duplicate, move

A previous attempt duplicated the panel and scaled it. That changed the composition but did not fix the surface. Duplicate is not polish.

## 3. Camera frame

Hero view: three-quarter camera from the front-left
Front face id: brass front panel P-front
Visible faces from hero: front, left side
Backface policy: hidden
Invariant: panel bounds and object orientation remain unchanged

Face identity map:

| Face id | Surface role | Allowed in hero view | Owner region |
| --- | --- | --- | --- |
| front | primary surface | yes | brass panel |
| side | secondary surface | yes | brass panel |
| rear | service side | no | prop body |

## 4. Intent mirror

Intent mirror: You want: the brass to read as one material from the front | Seen from: three-quarter front-left camera | I will change: roughness, base material response, causal vertex color | I will not change: panel bounds, object orientation, placement, duplication | Success means: the hero view shows one continuous brass response with unchanged bounds
Assumption basis: from brief
Intent confidence: 78
Intent confirmation: pending

The exact camera angle is an interpretation of "from the front" in the brief. It was not invented as a decisive value, but the user has not confirmed it. The score is 78, so only the low-risk surface pass is allowed. No structural edit is permitted while confirmation is pending.

## 5. Repair plan

Planned operations: material, roughness, vertex color, detail
Assertion: after the repair, the hero view shows one continuous brass response; panel bounds and orientation are unchanged

Adjust roughness by contact region. Unify the base material response. Add vertex color only at causal contact edges. Leave geometry and placement untouched.

## 6. Tool pass

Verify tool schemas before use (`tools/list` if MCP). Smallest sufficient set: inspect hero view → set material response → set roughness per region → add causal vertex color → inspect hero view → save and export.

## 7. Audit

- Hero view: brass reads as one material family.
- Invariant: bounds and orientation unchanged.
- Intent mirror: still matches the user's wording; confirmation still pending.
- Assertion: verified from the render, or confirmed by the user.
- If the composition changed, undo the pass.

## 8. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance: AI-assisted.

Provenance: AI-assisted
