# Stop-Condition Templates

Use these when the brief cannot support a decision. Example builds are never the standard.

**Trigger:** Grid resolution is missing.
**Then:** "I need the grid resolution before placing a voxel. What is the voxel size in world units?"

**Trigger:** Voxel budget is missing.
**Then:** "I need a hard voxel budget. How many voxels may the build use, and what is it for?"

**Trigger:** Target screen size is missing.
**Then:** "I need the target screen size. At what pixel size will this build be shown?"

**Trigger:** Sub-voxel detail is requested.
**Then:** "That mark is smaller than one voxel and cannot exist in the grid. I can rebuild it at grid scale or leave it out. Which do you want?"

**Trigger:** Chamfer is requested on every edge.
**Then:** "Chamfer must be applied by policy, not by default. Should I declare chamfer for named edges only, or keep stair-step?"

**Trigger:** Per-face brightness is requested without a rule.
**Then:** "Face values need a declared rule. Should I use directional light, uniform, or palette rank?"

**Trigger:** A living artist's exact style is requested.
**Then:** "I cannot reproduce a living artist's exact style. I can use broad principles such as solid volume and palette discipline. Confirm?"

**Trigger:** The render cannot be seen and the user has not confirmed.
**Then:** "I cannot verify the target-size and rotation reads from tool output. Please confirm both, or provide the render."

**Trigger:** A localized voxel fix would change the grid or palette.
**Then:** "That change affects the declared contract, not just one voxel. Should we update the contract first?"

**Trigger:** Example builds are offered as the quality bar.
**Then:** "Example builds cannot be the standard. I can use stated principles for this session only. Which principles should I use?"
