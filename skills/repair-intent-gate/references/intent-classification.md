# Intent Classification

Classify from the user's words, not from the fix that seems easiest. The class decides the allowed and forbidden operations.

## Wording to class

| User wording | Class | Why |
| --- | --- | --- |
| polish, clean up, make it neat | `surface/finish` | Appearance, not geometry |
| read as one, continuous, blended | `surface/finish` | Continuity between regions |
| shows the back, back face visible | `surface/finish` | A face identity problem |
| too small, too short, make it taller | `form/scale` | Volume or proportion |
| face that way, turn it, point it there | `orientation` | Direction is explicitly requested |
| not unique, too uniform, more hierarchy | `composition` | Ordering and variation |

## Decision rule

If a visible symptom is named, classify by the **symptom**. If a mechanism is named, classify by the **mechanism only when the user explicitly requested it**.

Example: "The tall volume shows its back from the front. Polish it." The symptom is a visible rear face. The class is `surface/finish`. Rotation is forbidden even though it would move the rear face out of view.

## Conflict handling

When the wording fits more than one class:

1. Choose the class of the visible symptom.
2. State the alternative class in one sentence.
3. Ask before mutating.
4. Do not silently pick the class that allows rotate, mirror, scale, or duplicate.

## Forbidden-operation check

Before any tool call, compare the planned operations with the class:

```text
surface/finish: no rotate, mirror, scale, duplicate, move
form/scale:     no duplicate
orientation:    no silent facade change
composition:    no copy-paste module
```

If the plan contains a forbidden operation, the gate fails. Rewrite the plan or ask the user.

## Common wrong reclassifications

| User said | Wrong class | Correct class |
| --- | --- | --- |
| make it read as one | orientation | surface/finish |
| show less of the back | orientation | surface/finish |
| this part looks rough | form/scale | surface/finish |
| the building is too small | composition | form/scale |
| make it less repetitive | form/scale | composition |

## Rule of thumb

Ask: **"Did the user ask to change what the thing is, where it points, or how the visible surface reads?"** If they asked how the visible surface reads, the class is `surface/finish`.

## Intent mirror check

Classification is not enough. Before mutation, mirror the request back to the user:

```text
Intent mirror: You want: <goal in the user's words> | Seen from: <locked hero view> | I will change: <allowed operations> | I will not change: <forbidden operations> | Success means: <checkable assertion>
```

Score the intent from 0 to 100. Ask when a decisive value is missing. Never label an invented value as `from brief`. A score below 71 stops the session; a score of 90 or above requires user confirmation.
