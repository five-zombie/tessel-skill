# Craft Contract

Write this contract before the first mutating tool call. It is the record of decisions that make the asset read as intentionally authored; if a line cannot be justified as capture, craft, story, or function, delete it.

Never derive the contract from Tessel's bundled `examples/` assets or from a sky example asset. Derive it from the user's brief, the failure-mode audit in [ai-failure-modes.md](ai-failure-modes.md), and, for sky, [sky-assets.md](sky-assets.md). "Sky example assets are never the standard" is the default.

```text
Intent: <what the asset communicates and why it exists>
Moment: <specific action or visual beat, not a generic pose>
Medium: <pixel sprite / voxel model / low-poly prop / sky texture or skydome / rigged character>
Assumptions: <facts taken from the brief; mark decisive ones that were asked and confirmed>
Source of truth: <capture = follows an observed/brief-given reality rule; craft = made or assembled>
Composition: <viewpoint, crop, subject placement, occlusion, negative space>
Light and color: <motivated source, tonal range, restrained palette logic>
Surface and marks: <medium-specific texture or material response, and where it appears>
Reality rules: <anatomy, mechanics, perspective, physics, culture or period>
Controlled irregularity: <1-3 local, causal, story-serving deviations>
Restraint: <what stays simple, quiet, soft, cropped, or absent>
Invariants: <facts and visual properties that must not drift>
Mirror decision: <regions where symmetry is permitted, with cause; regions where it is forbidden>
Duplication decision: <elements that may repeat, and the attribute varied per copy>
References: <source + allowed principles + scope; session-local only unless user says otherwise>
Edit authorization: <approved master, if any; exact region or property allowed to change>
Provenance: <AI-assisted; describe the workflow truthfully>
```

## Rules

- **Assumptions are not silent.** If an assumption decides identity, crop, handedness, era, or culture, ask before building. Record confirmed assumptions in the contract; never promote a guess to a fact.
- **Capture vs craft comes first.** Capture means the asset follows a reality rule given by the brief or observation (for example, dusk light coming from a low sun). Craft means the asset is deliberately made or assembled (for example, hand-placed pixels). Wear, dirt, chips, ink weight, and hand marks require a cause that the stated source of truth can produce. A pristine manufactured object does not get random distress.
- **Irregularity is evidence of process, not decoration.** Wear belongs where hands, weather, friction, gravity, or time would create it. Fabric creases at joints; pigment pools at wet edges; a tool marks the side it is used from. For sky, cloud irregularity comes from wind, altitude, and distance, not scattered stamps.
- **Keep quiet regions quiet.** Uniform micro-detail, universal sharpness, and evenly distributed distress read as procedural.
- **Mirror is a baseline, not a finish.** List exactly where bilateral symmetry is justified and which causal details break it. See the mirror tests in the failure-mode reference.
- **Duplication must be varied by cause.** Repetition is allowed when manufacture or pattern explains it; each copy still gets a reason for its specific scale, angle, wear, or placement.
- **References have scope.** A user-supplied or external reference may inform principles only. Copying its arrangement, a living artist's signature style, or an example asset is forbidden. Explicit user authorization makes a reference a standard for the current session only; it does not persist into future sessions or this shipped skill.
- **Invariants beat prompts.** Once approved, geometry, camera, identity, and non-target regions do not drift during local repairs.
- **No quality soup.** "Masterpiece, stunning, ultra-detailed, 8K, cinematic" are not decisions. Use concrete nouns, verbs, spatial relations, and surface behavior.
