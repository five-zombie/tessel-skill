# Camera and Face Identity

"Front" is a camera fact, not an object fact. A repair without a locked camera cannot be verified.

## Hero view contract

```text
Hero view: <camera name and direction>
Front face id: <facade identity>
Visible faces from hero: <list>
Backface policy: hidden / intentional
Invariant: <what must remain true>
```

Rules:

1. The hero view is chosen from the brief or asked from the user.
2. All repairs are judged from the hero view.
3. A fix that only works from another angle is not a repair.
4. The invariant is written before mutation and checked after.

## Face identity map

```text
face id | surface role | allowed in hero view | owner region
front   | primary facade | yes | main volume
side    | secondary facade | conditional | main volume
rear    | service side | no | rear volume
roof    | top plane | conditional | both volumes
```

Face identity is geometric. A rear face remains a rear face when the object rotates. Rotation only changes which face points toward the camera; it does not turn a rear design into a front design.

## Backface policy

- `hidden`: rear faces must not be visible from the hero view.
- `intentional`: rear faces are allowed to be visible, and the reason must be recorded.

If the user says "should not look like the back", the policy is `hidden`.

## Repair from the hero view

For a continuity complaint, the correct repair acts on the **visible face**:

1. keep the object orientation unchanged;
2. rebuild the visible face of the affected volume;
3. continue the same structural language from the primary volume;
4. scale the detail rhythm to the new size;
5. add a transition at the junction;
6. re-check the invariant from the hero view.

## Assertion example

```text
Assertion: after the repair, the hero view sees the front facade of both volumes; no rear facade is visible.
```

If the render cannot be seen, ask the user to confirm this sentence. Tool output alone is not proof.
