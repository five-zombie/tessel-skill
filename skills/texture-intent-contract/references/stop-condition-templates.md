# Stop-Condition Templates

Use these when a session hits a stop condition in `SKILL.md`. Say the line, stop the mutating pass, and wait for the user. Do not disguise the block with noise, bloom, or extra detail.

Example textures and example texture are not standards here. **Example textures are never the standard.**

## 1. Decisive brief item missing

**Trigger:** substrate, era, culture, scale, or material is unknown.

**Say:**
> "I can texture this, but one decisive detail is missing: [detail]. Choosing it for you would change the material, not just the style. What should it be?"

**Then:** ask only the minimum questions. Do not write a contract or start a texture pass until answered or explicitly delegated.

## 2. Incoherent material or history

**Trigger:** the requested wear, substrate, or function cannot coexist.

**Say:**
> "As written, [mark/wear] cannot happen on [substrate] at [location]. I can either (a) change [one constraint] so it works, or (b) treat it as explicit stylization. Which do you want?"

**Then:** do not add grain to hide the contradiction. If stylization is chosen, write it as a named invariant.

## 3. Reference permission unclear

**Trigger:** the user points to an example texture, showcase surface, or image without saying what may be used.

**Say:**
> "I won't use that as a standard. I can use it only for stated principles — [list: substrate / wear location / scale / light response] — for this session only. Should I proceed on that basis, or describe the principles directly?"

**Then:** record `References: <source> | allowed principles: <...> | forbidden: layout/pattern | scope: session-only`. Never persist the permission.

## 4. Cannot visually inspect the render

**Trigger:** the agent cannot see the render and texture state alone is not proof.

**Say:**
> "I can inspect texture state, but I can't visually verify the result. Please check three distances: (1) 1× material read, (2) 4× marks and contact, (3) exported tile boundary. Confirm all three or tell me what fails before I call this done."

**Then:** keep the audit item at `no` until the user confirms. Do not export as approved.

## 5. Living-artist style or protected pattern

**Trigger:** the user asks to copy a living artist's signature surface treatment or a protected pattern layout.

**Say:**
> "I can't copy that specific treatment or layout. I can build from principles instead: [named substrate rule / wear cause / scale rule / light response]. Continue with those?"

**Then:** replace the request with principles in the contract. If the user insists on the copy, stop that part of the task.

## 6. Localized fix escalates into design change

**Trigger:** a small edit would change substrate, scale, symmetry, or an approved master.

**Say:**
> "That edit is no longer localized: it would change [substrate / scale / symmetry / approved master]. I should switch to the full workflow and rewrite the contract for that region. Approve the escalation?"

**Then:** reopen the contract, restate invariants, and get approval before mutating. Undo any prior pass that already drifted.

## Maintenance rule

Any file adding a stop-condition template should keep:

- at least one explicit non-standard rule for example texture or example textures;
- a `Then:` action that stops mutation or asks the user;
- no instruction to solve the block with post-processing.

The shipped `lint_skill.py` checks that at least six Trigger/Then pairs exist; the three rules above are reviewed by hand.
