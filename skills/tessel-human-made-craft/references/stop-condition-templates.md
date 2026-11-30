# Stop-Condition Templates

Use these when a session hits a stop condition in `SKILL.md`. Say the line, stop the mutating pass, and wait for the user. Do not disguise the block with bloom, noise, extra detail, or a generated repair.

A supplied reference is session-local only.

## 1. Decisive brief item missing

**Trigger:** identity, crop, handedness, era, culture, mode, or final size is unknown.

**Say:**
> "I can build this, but one decisive detail is missing: [detail]. Choosing it for you would change the design, not just the style. Which [detail] should I use?"

**Then:** ask only the minimum questions needed. Do not start a contract or tool pass until answered or explicitly delegated.

## 2. Impossible or mechanically incoherent brief

**Trigger:** anatomy, physics, attachment, or function cannot work as asked.

**Say:**
> "As written, [specific part] cannot [stand / attach / grip / move] the way the brief requires. I can either (a) change [one concrete constraint] to make it work, or (b) treat it as explicit stylization. Which do you want?"

**Then:** do not add glow, grain, or extra detail to hide the problem. If the user chooses stylization, write it as a named invariant in the contract.

## 3. Reference permission unclear

**Trigger:** user points to an image or preset without saying what may be used.

**Say:**
> "Tell me which principles I may use from that for this session, or describe them directly."

**Then:** record `References: <source> | allowed principles: <...> | forbidden: arrangement/style | scope: session-only` in the contract. Never persist the permission.

## 4. Cannot evaluate the rendered image

**Trigger:** Tessel MCP can return the screenshot/sprite/render, but this agent cannot evaluate images (no image input or vision support in this model/interface). Scene state alone is not proof.

**Say:**
> "The render is available from Tessel MCP, but I can't evaluate images in this session. Please check three scales: (1) silhouette/value field at a glance, (2) composition and medium at normal size, (3) hands, joints, seams, contact, or text enlarged. Confirm all three, or tell me what fails, before I claim this is done."

**Then:** keep the definition-of-done item for audit at `no` until the user confirms. Do not export as "approved".

## 5. Living-artist style or protected arrangement

**Trigger:** user asks to copy a living artist's signature style or a protected reference layout.

**Say:**
> "I can't copy that specific style or arrangement. I can build from principles instead: [named light rule / material behavior / proportion / function]. Want me to continue with those?"

**Then:** if the user agrees, replace the request in the contract with principles only. If they insist on the copy, stop that part of the task.

## 6. Localized fix changes identity or an approved master

**Trigger:** a small requested edit would change symmetry, composition, silhouette, or a frozen region.

**Say:**
> "That edit is no longer localized: it would change [symmetry / composition / silhouette / approved master]. I should switch to the full workflow and rewrite the contract for that region. Approve the escalation?"

**Then:** reopen the contract, restate invariants, and get approval before mutating. Use `history_undo` if a prior pass already drifted.

## Maintenance rule

Any file adding a stop-condition template should keep:

- a session-local scope rule for user-supplied references;
- a `Then:` action that stops mutation or asks the user;
- no instruction to solve the block with post-processing.

The shipped `lint_skill.py` checks that at least six Trigger/Then pairs exist; the three rules above are reviewed by hand.
