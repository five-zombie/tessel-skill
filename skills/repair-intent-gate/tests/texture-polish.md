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

## 4. Repair plan

Planned operations: material, roughness, vertex color, detail
Assertion: after the repair, the hero view shows one continuous brass response; panel bounds and orientation are unchanged

Adjust roughness by contact region. Unify the base material response. Add vertex color only at causal contact edges. Leave geometry and placement untouched.

## 5. Tool pass

Verify tool schemas before use (`tools/list` if MCP). Smallest sufficient set: inspect hero view → set material response → set roughness per region → add causal vertex color → inspect hero view → save and export.

## 6. Audit

- Hero view: brass reads as one material family.
- Invariant: bounds and orientation unchanged.
- Assertion: verified from the render, or confirmed by the user.
- If the composition changed, undo the pass.

## 7. Done check

Run the eight-item **Definition of done** in `SKILL.md`. Provenance: AI-assisted.

Provenance: AI-assisted
