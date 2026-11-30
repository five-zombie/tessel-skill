# Fictional Session: Mall Facade Continuity

Dry-run eval for a continuity complaint. No example asset or showcase model is used.

## 1. Request

> "The two volumes should read as one from the front. The taller rear volume shows its back. Polish the upper section."

Visible symptom: a rear facade is visible from the hero view. No structural change was requested.

## 2. Gate classification

Request class: surface/finish
Evidence: "read as one", "shows the back", "polish"
Forbidden operations: rotate, mirror, scale, duplicate, move

A previous attempt rotated the taller volume. That moved the symptom but did not answer the request. Rotate is not polish.

## 3. Camera frame

Hero view: front camera looking along +Z
Front face id: main facade F-front
Visible faces from hero: front, side-left
Backface policy: hidden
Invariant: both volumes present a front facade to the hero view; no rear facade is visible

Face identity map:

| Face id | Surface role | Allowed in hero view | Owner region |
| --- | --- | --- | --- |
| front | primary facade | yes | main volume |
| rear | service side | no | taller rear volume |
| roof | top plane | conditional | both volumes |

## 4. Intent mirror

Intent mirror: You want: the two volumes to read as one from the front with no visible back | Seen from: locked front camera looking along +Z | I will change: visible facade, cornice, window rhythm, junction transition | I will not change: orientation, volume count, placement, rear face identity | Success means: both volumes show a front facade from the hero view
Assumption basis: from brief
Intent confidence: 92
Intent confirmation: confirmed

The user confirmed the mirror. No decisive value was invented. The previous rotation was rejected before this mirror was accepted.

## 5. Repair plan

Planned operations: facade, transition, material, detail
Assertion: after the repair, the hero view sees the front facade of both volumes; no rear facade is visible

Rebuild the visible face of the taller volume as a front facade. Continue the cornice and roofline from the main volume. Scale the window rhythm to the new height. Add a transition at the junction. Keep the orientation unchanged.

## 6. Tool pass

Verify tool schemas before use (`tools/list` if MCP). Smallest sufficient set: inspect the hero view → identify the visible face of the taller volume → rebuild that face → align cornice and roofline → add transition → inspect hero view → save and export.

## 7. Audit

- Hero view: both volumes read as one building.
- Backface policy: no rear facade visible.
- Intent mirror: still matches the user's wording after the repair.
- Assertion: verified from the render, or confirmed by the user.
- If any rear facade remains visible, the repair is not finished.

## 8. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance: AI-assisted.

Provenance: AI-assisted
