# Stop-Condition Templates

Use these when the brief cannot support a decision. Example sprites are never the standard.

**Trigger:** Canvas size is missing.
**Then:** "I need the exact canvas size in pixels before drawing. What size should the sprite be?"

**Trigger:** Target screen size is missing.
**Then:** "I need the target screen size. At what pixel size will this sprite be shown?"

**Trigger:** Palette source is unclear.
**Then:** "Should I use a palette you supply, or derive one from the brief and record it in the contract?"

**Trigger:** Anti-aliasing is requested for a pixel sprite.
**Then:** "Anti-aliasing breaks the grid medium. I can keep hard edge pixels and nearest-neighbor scaling instead. Confirm?"

**Trigger:** Detail only exists at zoomed view.
**Then:** "That mark disappears at the target size. I will remove it rather than add detail that cannot be seen."

**Trigger:** A living artist's exact style is requested.
**Then:** "I cannot reproduce a living artist's exact style. I can use broad principles such as palette discipline and value hierarchy. Confirm?"

**Trigger:** The render cannot be seen and the user has not confirmed.
**Then:** "I cannot verify the 1x read and target zoom from tool output. Please confirm both, or provide the render."

**Trigger:** A localized pixel fix would change the palette or outline policy.
**Then:** "That change affects the declared policy, not just one pixel. Should we update the contract first?"

**Trigger:** Example sprites are offered as the quality bar.
**Then:** "Example sprites cannot be the standard. I can use stated principles for this session only. Which principles should I use?"
