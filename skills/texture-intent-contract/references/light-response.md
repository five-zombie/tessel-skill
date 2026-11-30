# Light Response

Albedo, roughness, normal, and emissive are four separate decisions. Collapsing them into one "textured look" is a primary AI tell.

## Channel separation

| Channel | Question | Failure |
| --- | --- | --- |
| Albedo | What color is the material itself? | Baked shadows or highlights painted in |
| Roughness | How polished is this *region*? | One global roughness for all materials |
| Normal | What surface relief actually exists? | Noise used to fake geometry |
| Emissive | What emits light, and from where? | Glow used to hide contact or material errors |

## Response by material

| Material | Typical response | Note |
| --- | --- | --- |
| Polished metal | Low roughness at contact, sharp narrow highlight | Reflects environment; albedo stays dark |
| Oxidized metal | High roughness in recesses, broad dull highlight | Oxide is a different substance |
| Cloth | High roughness, soft broad falloff | Fiber direction affects sheen, not brightness patches |
| Stone | High roughness, value from mineral variation | No wet shine unless water is in the brief |
| Skin | Mid roughness, local variation at pores and contact | No global speckle |
| Glass | Transmission/frost governed by thickness | Frost is not white paint |

These are starting principles, not a palette to copy. Override from the brief and record why.

## No baked light

- If a dark patch has no substrate, process, or history cause, it is a painted shadow. Remove it.
- If a bright edge has no light source or polish cause, it is a painted highlight. Remove it.
- Keep one light logic per scene so the surface reads consistently when the light changes.

## Audit order

1. Check albedo with light response disabled if the tool allows it.
2. Check roughness per region against the material matrix.
3. Check normal relief against real geometry; remove relief that implies impossible edges.
4. Check emissive against the stated source.

If the tool cannot separate channels, state that limitation and ask the user to confirm at 1× and 4× instead of claiming a channel pass.
