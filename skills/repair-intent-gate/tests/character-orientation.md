# Fictional Session: Character Orientation

Dry-run eval for a legitimate rotation request. No example asset or showcase model is used.

## 1. Request

> "Turn the character so it faces the other side of the scene. Keep the same design."

Mechanism and symptom both point to orientation. Rotation is explicitly requested.

## 2. Gate classification

Request class: orientation
Evidence: "turn", "faces the other side"
Forbidden operations: silent facade change

The rotation is allowed. Any change to the character design during the rotation is not allowed.

## 3. Camera frame

Hero view: new front camera after the turn
Front face id: character face C-front
Visible faces from hero: front, side-right
Backface policy: hidden
Invariant: the character design, proportions, and materials remain unchanged

Face identity map:

| Face id | Surface role | Allowed in hero view | Owner region |
| --- | --- | --- | --- |
| front | face and chest | yes | character |
| rear | back and cape | no | character |

## 4. Intent mirror

Intent mirror: You want: the character to face the other side of the scene with the same design | Seen from: new front camera after the turn | I will change: whole-object rotation | I will not change: mesh, materials, proportions, details | Success means: the hero view sees the character front with no design change
Assumption basis: from brief
Intent confidence: 94
Intent confirmation: confirmed

The user explicitly requested the turn and the unchanged design. The new hero view follows from that request. The mirror was confirmed before the rotation.

## 5. Repair plan

Planned operations: rotate
Assertion: after the repair, the hero view sees the character front; the design and materials are unchanged

Rotate the character as a whole. Do not edit the mesh, materials, or details during the rotation.

## 6. Tool pass

Verify tool schemas before use (`tools/list` if MCP). Smallest sufficient set: inspect current facing → compute target facing → apply one rotation → inspect new hero view → save and export.

## 7. Audit

- Hero view: character faces the new camera.
- Invariant: no design or material change.
- Intent mirror: still matches the confirmed mirror.
- Assertion: verified from the render, or confirmed by the user.
- If any design change occurred, undo it.

## 8. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance: AI-assisted.

Provenance: AI-assisted
