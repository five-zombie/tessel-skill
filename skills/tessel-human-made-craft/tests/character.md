# Fictional Session: One-Handed Sword Draw

Dry-run eval for rigged character mode. Uses no Tessel `examples/` asset and no showcase sky asset. **Sky example assets are never the standard** by default.

## 1. Brief

> "Make a 2-second sword-draw clip for a rigged character, 3/4 view, exported as glb with animation. Right hand draws; left hand holds the scabbard. Both feet stay grounded. No mirrored keyframes."

Captured: audience = rigged game character; mode = `character`; final view = 3/4; moment = draw, not idle; duration = 2s; assumptions = "grounded" means no foot slide and no jump. No decisive item missing.

## 2. Step 0 — failure-mode diagnosis

| AI default | Decision | Cause |
| --- | --- | --- |
| Mirror right-arm keys to left arm | Forbidden | Left hand has a different job: holding the scabbard |
| Use symmetric `character_pose_preset` | Forbidden for final clip | Action has handedness |
| Linear in-betweens at equal spacing | Forbidden | Draw has weight: catch, pull, settle |
| Copy another character's clip | Forbidden | Different performer, different timing |
| Symmetric idle rig baseline | Permitted as starting state | Rig is bilateral, then asymmetry is authored |

## 3. Craft contract (condensed)

```text
Intent: Draw reads as a deliberate, weighted action.
Moment: Right hand grips hilt, left hand anchors scabbard, blade clears at 1.4s.
Medium: Rigged character clip, 2s, glb with animation.
Assumptions: Grounded feet; 3/4 view; right-handed draw.
Source of truth: capture/mechanics for contact; craft for timing.
Composition: Full body, 3/4, scabbard visible on left hip.
Light and color: Single key; no emphasis glow used to hide contact errors.
Surface and marks: None added for "wear" in this clip.
Reality rules: Hand touches hilt; blade follows arc; left hand holds scabbard; feet planted.
Controlled irregularity: Slight shoulder lead before pull; settle overshoot at end.
Restraint: No cape flourish, no secondary motion everywhere.
Invariants: 2s duration, right-hand draw, left-hand scabbard, grounded feet.
Mirror decision: Rig bilateral; pose and keyframes never mirrored across sides.
Duplication decision: No copied keyframes; left hand authored separately.
References: None supplied; examples/ not a standard.
Edit authorization: New clip; freeze contact keys after approval.
Provenance: AI-assisted.
```

## 4. Prompt translation and tool pass

Good prompt line: "2s right-handed sword draw, left hand holds scabbard, weighted catch-pull-settle, feet planted, no mirrored keyframes."

Call MCP `tools/list` first. Smallest sufficient set: `character_apply_biped_rig`, `character_list_bones`, `character_set_bone_pose` with `dry_run=true`, `character_solve_ik`, `character_snapshot_pose_to_keyframe`, `character_create_clip`, `character_set_keyframe` with ease/cubic control, `character_clamp_clip_to_floor`, `character_inspect_clip`, `character_sample_pose`, `viewport_render_turntable_gif`, `project_save`, `project_export(glb)`.

## 5. Audit plan

- Silhouette at a glance: draw arc readable; not a symmetric T-pose variant.
- Normal size: left hand on scabbard, right hand on hilt, one key light.
- Enlarged: grip contact, blade clearance, foot contact, no joint inversion.
- Playback: no foot slide, no linear float, no loop snap if the clip loops.
- If render cannot be seen, ask the user to confirm all three scales.

## 6. Done check

Run the ten-item **Definition of done** in `SKILL.md`. Provenance states AI-assisted; no example asset was used as a reference.
