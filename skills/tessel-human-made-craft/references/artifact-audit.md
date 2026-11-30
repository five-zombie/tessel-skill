# Artifact Audit

Audit before selecting a pass, before calling an asset done, and before export. Judge the asset itself — never against Tessel's bundled `examples/` assets or showcase sky assets. **Sky asset contoh ngak boleh jadi standard.** For sky, apply [sky-assets.md](sky-assets.md) in addition to this checklist.

## Three scales

1. **Silhouette, at a glance.** Use `viewport_set_shading_mode` with `silhouette_check`. Is the read intentional? Does it rely on mirrored symmetry or duplicated modules to fill space? Is anything floating or ungrounded?
2. **Composition and medium, at normal size.** Use `luminance_value_check` and `viewport_screenshot`. Is there one medium grammar? Is the crop/viewpoint motivated? Is light consistent with the stated source? Are materials distinct?
3. **High-risk detail, enlarged.** Hands, face, joints, seams, tool contact, edges, reflections, text. Inspect with `mesh_inspect`, `pixel_inspect`, `voxel_inspect`, `character_sample_pose`, then a close `viewport_screenshot`.

By material region, check body, controls, wood/metal/cloth/glass, emitted light, and marks separately. Unrelated materials must not share one hue, one roughness, one texture scale, or one generic highlight.

Also audit the contract itself:

- Does the `Assumptions` line contain any guess that decided identity, crop, handedness, era, or culture without asking?
- Does `Source of truth` (capture vs craft) explain every mark? Would a pristine manufactured surface have that scratch?
- Does `References` name only principles with session-local scope, not an example arrangement or living-artist style?
- Does `Medium` match the brief, or did the AI choose the easiest available medium?

## Duplication and mirror re-check

- List every repeated element. Can a cause be stated for each repetition? Does each copy vary in at least one causal attribute?
- List every mirrored region. Is the subject bilateral there? Did mirroring copy wear, text, ink weight, or shadows that should stay local?
- Confirm the mirror axis with `mesh_inspect` / `scene_set_node_transform` `dry_run=true`. Confirm pose asymmetry with `character_inspect_clip` / `character_sample_pose`.

## Reject or repair

- Anatomy, pose, gaze, hand-object contact, or mechanics implausible.
- Object cannot stand, attach, close, or be used as depicted.
- Light, shadow, reflection, perspective, scale, depth, or contact contradicts the scene.
- Text, numerals, counts, or required spatial relationships wrong.
- Medium logic changes arbitrarily, or the easiest medium replaced the brief's medium.
- A bundled example or sky example was used as the standard, reference board, or calibration.
- A decisive assumption was invented without asking, or a surface mark contradicts its source of truth.
- Sky reads as a gradient plus cloud stamps, or as arbitrary mirrored weather, instead of a light field.
- Approved master changed outside the authorized region.
- Unrelated materials collapse into one treatment; global smoothing/sharpening/grain replaces regional variation.
- Procedural "authenticity": repeated speckles, pseudo-grain, evenly distributed scuffs or jitter.
- Uniform detail, waxy/plastic surfaces, over-gloss, hyper-saturation, local resolution mismatch.
- Cultural, historical, or contextual details unsupported or stereotyped.
- Imitation of a living artist's distinctive style, or reproduced protected reference arrangement.
- Provenance misrepresented as purely human-authored.
- Final placed crop/export not inspected.

## Repair discipline

One deliberate change at a time. Before each change, restate the invariants and the exact region being changed. Prefer a localized edit over regenerating the whole scene. Use `history_undo` if the pass drifts. After resizing, masking, or export, recheck the important details in the final file. If a single refined pass keeps the same systemic artificial surface language, stop refining through the same route and change the production grammar (for example, rebuild the silhouette explicitly instead of polishing its texture).

Before declaring done, run the ten-item **Definition of done** in `SKILL.md`; every item must be `yes`. If you cannot see the render and the user has not confirmed the three scales, the answer is `no`.
