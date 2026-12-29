# Legendary encounters: distinct art pass
Mark approved three distinct legendary-world-event concepts: Mountain King (armored giant from the mountains), Hollow Knight (fallen lord leading undead), Ash Witch (rogue mage in volcanic ruins), with unique figures, battlefields, signature abilities, exclusive rewards and rival competition. These are **art assets for review, not live encounters**. The art is built using original native anatomy and animation rigs plus newly sculpted equipment and neutral materials. The three GLBs retain Idle and Walk; battle movement/attack poses come from the game's existing battle rig.

## Assets
- `assets/legendary3d/models/encounters.json`: stable IDs, repository-relative staging paths, rough proposed heights and battle styles. Absolute camera sizing and map bounds should be confirmed by integration.
- Mountain King: 3.25 m proposed height; boulder crown with an attached bronze rim, asymmetric layered basalt cuirass and pauldrons with glacial fissures, heavy fractured quarry-stone warhammer. Slower, physically imposing.
- Hollow Knight: 2.15 m; asymmetrical broken helmet horns, skull-shaped iron face guard, cold spectral eyes, new notched tombstone shield with broken-oath rune, spectral chest chainwork, and long luminous-inlaid sword, slate-grey cloak. No House Metal heraldry.
- Ash Witch: 1.95 m; exposed fitted ash-gray flowing hair, seven-pronged obsidian crown and crescent staff with large suspended molten crystal, copper-brown mantle and fitted charcoal robes. No House Char heraldry.
- `python tools/battle-art/legendary-encounters.py` regenerates all three from the checked-in native models (Pillow is needed).

## Native review
Models are deliberately staged outside the live campaign manifest directory until the integration ticket registers all three. This preserves the game’s canonical-manifest guard; no game loader changes are necessary on the art-only draft.
On Dec 29 Mark liked the initial designs but asked for stronger distinction. All three were revised; no original lord files changed. The updated art removes detached hidden mesh references so the active triangle count remains inside the native budget. Before/after proof uses the same native review angle.
All three pass `node tools/battle-art/check-model.mjs assets/legendary3d/models/*.glb`. Rendered the actual models through the repository's native Three.js battle-art review renderer: 5 close angles each, 16 animated/posed views each (stand, both walking directions, attack, hit and fall), and a common camera scale standing comparison. No live map/battle asset indexes or gameplay modified. Visuals need Mark's critique before final bake/integration. Full game and physical iPhone tests remain pending.

## Proposed gameplay handoff (not implemented)
Coordinate with Claude before changing simulation or campaign UI. Treat the encounters as persistent, unique world events, not ordinary brigands, and use existing province, battle, army, reward and season-report systems where possible.

| Encounter | Suggested location and distinctive arena | Proposed signature | Proposed reward |
| --- | --- | --- | --- |
| Mountain King | Mountain pass, ledges and fallen rock | Telegraph a heavy ground strike; move out of its impact radius | Titan's Hammer relic |
| Hollow Knight | Fallen fortress, broken crypt walls | Raise fallen undead troops on a limited cooldown; defeat their commander to end the waves | Oathbreaker relic |
| Ash Witch | Volcanic ruins with fissures and charred trees | Telegraph ash/fire zones that change the safe ground | Emberheart relic |

Exact combat values, cooldowns, reward stats and encounter spawn eligibility need balancing against actual game state. Suggested behavior: prominently marked unique figure, clickable title and encounter card; explain difficulty, location, timer and reward before committing; rivals can compete and victory resolves the event once. Distinct encounter battle scene rather than replacing ordinary troop assets. Track identity and completion persistently and ensure one reward only, clear season notifications, correct army ownership/retreat behavior, and no impact on ordinary battles or new campaign startup. Add fixed seed/AI/cooldown tests and mobile map visibility and memory regression tests. Mark can critique each figure independently.
