# DEV-042 — Wizard advisor artwork (handoff for Claude)

Original elderly wizard illustrated in House Metal's existing hand-painted fantasy portrait style. White hair/beard, charcoal gray travel robes, muted antique bronze trim, wooden staff with amber ornament. Neutral colors complement all playable houses. No final name or personality is imposed by these assets.

## Ready-to-use artwork

| Mood | Small portrait (256 × 256) | Expanded bust (512 × 512) |
| --- | --- | --- |
| Neutral / teaching | `wizard-neutral-portrait.webp` | `wizard-neutral-bust.webp` |
| Approving / objective complete | `wizard-approving-portrait.webp` | `wizard-approving-bust.webp` |
| Concerned / warnings | `wizard-concerned-portrait.webp` | `wizard-concerned-bust.webp` |

All six files have transparent backgrounds and identical square canvases. Use the neutral portrait for the upper-left collapsed avatar, or the bust in an expanded dialogue if space allows; apply the game's existing gold border and faction-colored backdrop in CSS, not in the artwork. All assets are available as relative paths under assets/dev-042-wizard/. The neutral mood is the default; alternate moods are optional. Use accessible labels and don't cover battlefield units or map controls.

Approved tutorial direction: guided objectives in the actual campaign followed by a permanent contextual advisor, fully disableable and reenableable at any time without losing completed tutorial steps. This commit contains artwork only; tutorial logic, dialogue, settings, UI placement, progression and versioning are left to Claude.
