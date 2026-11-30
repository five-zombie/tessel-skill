# Stop-Condition Templates

Use these when a session hits a stop condition in `SKILL.md`. Say the line, stop the mutating pass, and wait for the user. Do not disguise the block with texture, glow, or extra polygons.

A supplied reference is session-local only.

## 1. Budget or screen size missing

**Trigger:** no triangle/quad budget, or no target screen size / camera distance.

**Say:**
> "I can model this, but I need the budget and the target screen size. Without them, 'low-mid' is a guess and I may spend polygons where the eye never looks. What is the triangle/quad limit, and at what size will it be viewed?"

**Then:** do not start a mesh pass until both are answered or explicitly delegated.

## 2. Silhouette fails at target size

**Trigger:** the blocked form is unrecognizable or reads as a primitive stack.

**Say:**
> "At the target size, the silhouette doesn't read as [object] yet. Adding facets or texture would hide that, not fix it. I want to change [one proportion/signature decision] first. Approve that form change?"

**Then:** fix proportion and signature before any detail pass.

## 3. Reference permission unclear

**Trigger:** user points to an image without saying what may be used.

**Say:**
> "Tell me which principles I may use from that for this session, or describe them directly."

**Then:** record `References: <source> | allowed principles: <...> | forbidden: exact layout | scope: session-only`. Never persist the permission.

## 4. Cannot evaluate the rendered image

**Trigger:** the rendered image is not available, or this agent cannot evaluate images (model/interface limitation). Mesh state alone is not proof.

**Say:**
> "I can inspect topology and counts, but I can't evaluate the rendered image in this session. Please check two views: (1) target-size silhouette, (2) a turntable for edges and materials. Confirm both, or tell me what fails, before I call this done."

**Then:** keep target-size and turntable audit items at `no` until confirmed.

## 5. Living-artist style or protected design

**Trigger:** user asks to copy a living artist's signature mesh treatment or a protected design layout.

**Say:**
> "I can't copy that specific treatment or layout. I can build from principles instead: [named proportion rule / silhouette decision / facet rule / material rule]. Continue with those?"

**Then:** replace the request with principles in the contract. If the user insists on the copy, stop that part of the task.

## 6. Localized fix escalates into design change

**Trigger:** a small edit would change silhouette, proportion, symmetry, material identity, or an approved master.

**Say:**
> "That edit is no longer localized: it would change [silhouette / proportion / symmetry / material / approved master]. I should switch to the full workflow and rewrite the contract for that region. Approve the escalation?"

**Then:** reopen the contract, restate invariants, get approval, and undo any prior pass that already drifted.

## Maintenance rule

Any file adding a stop-condition template should keep:

- a session-local scope rule for user-supplied references;
- a `Then:` action that stops mutation or asks the user;
- no instruction to solve the block with subdivision, texture, or glow.

The shipped `lint_skill.py` checks that at least six Trigger/Then pairs exist; the three rules above are reviewed by hand.
