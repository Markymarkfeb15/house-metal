# Lords' powers in battle (v0.130.0)

Found by ChatGPT with Hannah's spells, checked for every lord on 27 December 2026: when battles went real time, two kinds of rules stopped working for your lords and rivals' lords alike.

- **After a hit.** Splash, healing, marks, wounds, knockbacks, second blows and counterblows were only called by the old grid engine (`strike`, `lordAfterAttack`, `lordMagicHit`, `weaponOnHit`).
- **"The next tile" and "this round".** Real-time distances are never exactly one tile and the round never moved past 1, so whatever asked for them was never true, or always.

Of the 72 powers (24 lords, a specialty and two masteries each), 50 did nothing and 5 were always on. Lords' quests did not count hits, last blows, marks or defeated lords in real-time battles either.

| Lord | Did nothing | Always on | Worked |
| --- | --- | --- | --- |
| Mark | Warlord, War Marshal | | Iron Vanguard |
| Hannah | Battleweaver, Stormcaller, the staff's splash | | Sanctuary |
| Reuben | Marauder, the Warhammer's fury | First Blood | Momentum |
| Braxton | Thorns (striking back), Blood Debt | | Iron Champion |
| Jeff | King's Blade, Lion's Pride, the Longsword | | Royal Guard |
| Alicia | Rapid Fire, Eagle Eye's reach | | Deadeye |
| Granite | Earthshaker, Stone Fists | | Harden, Colossus |
| Tavian | Iron Guard, Impaler, Skewer, the Spear | | |
| Tyler | Warborn, Hammerfall, Ravager, the Mace | | |
| Vorrak | | Overhead Smash | Skullcrusher, Executioner |
| Nyra | Bloodwarden, Siphon, Blood Price, the Staff's curse | | |
| Garrick | Deathless, Death's Door, Rearguard | the Spear's stand | |
| Kyle | Raven's Mark, Raven's Reach, Ghost Step | | |
| Fenrik | Feral Rage, Savage Instinct, Feast | | |
| Dorian | Mercenary, Riposte, Bounty Hunter | | |
| Veyra | Pinning Shot, Long Sight, Poison Tip | | |
| Austin | Cheap Shot, Feint, Backstab | | |
| Ashley | Volley | Steady Aim | Armor Piercer |
| Mordren | Unfinished Business | Grave Stillness | Graveward |
| Glenn | Iron Chin, Combo | Haymaker | |
| Dale | Lance Charge | | Family Glue, Ride Down |
| Kai | Tag Team, Fast Hands | | Quick Learner |
| Ollo | Earthquake Slam, Smash Through | | Bully |
| Gerald | Mentor, Old Guard, Steady Hand, the Longsword | | |

## How they work now

`assets/battle3d/lord-powers.js` (`hmPowers`) holds one real-time rule for each, in meters and seconds, the same for both sides; the numbers that are not on the lord's card are in `hmPowers.rules`. The lord's card says what each one does. `index.html` calls it at seven places: every tick (`tick`), before a blow's damage is worked out (`facts`, `mods`), when it lands (`land`, `save`), afterwards (`after`), when a man gives himself up (`gave`), for bow reach (`reach`) and for bounty gold (`slayer`). State lives in `u.pw` on the battle's own units, so a saved battle keeps it. Extra blows never set off more blows. A lord's own battle dice are used only when a power needs a roll.

In the field the name of a power rises over the lord who uses it, at most once in 5 seconds, and small signs beside a head show what is on him: pinned, marked, cursed, staggered, inspired or wounded.

Adjusted because a blow lands every second or two in real time and not once a round: Feral Rage grows 1% a blow (was 5%), Feint takes 5 / 8 / 12% (was 15 / 25 / 35% off the rare counterblow), Rapid Fire follows every second arrow at double strength, and knockbacks come every 3 seconds.

## Balance

Hands off, 8 against 10, 1,056 battles over all 24 lords on both sides: you win 59% (61% before). With your lord leading from the front, 480 battles: 83% (80% before). No lord moved more than chance would.

## Second weapons (v0.131.0)

Each lord's second weapon could not be taken in a real-time battle (it was a switch once a round on the grid), so its effects and these quest steps were out of reach; a quest stops at the step it is on, so one of them can hold up the rest.

| Lord | Quest | Steps |
| --- | --- | --- |
| Hannah | The Quiet Blade | 1 and 3 |
| Reuben | The Soul Eater | 1 and 3 |
| Jeff | Master of Arms | 2 and 3 |
| Alicia | The Duelist | 1 and 2 |
| Granite | Mountain-shaker | 2 |
| Tyler | The Chainlord | 1 and 3 |
| Nyra | The Reaper | 3 |
| Austin | Fight Dirty | 2 |
| Glenn | Bladefist | 1, 2 and 3 |
| Vorrak | The Ram | 1 (Strike a castle gate: never counted in real-time sieges) |

Now you select your lord by himself and tap the other weapon on the field, while setting up or in the fight (`assets/battle3d/second-weapons.js`, `hmArms`). He goes on with what he was doing, needs a second to change, and can change again after 5. He starts the next battle with the one you left him with; the lord's page has the same choice. A rival's lord starts with the weapon that suits your army better, and one with a bow or spell and a hand weapon changes as you come near or go far off; your own lord never changes by himself.

Balance: hands off, 384 battles, 61% won (59% before rivals chose). With your lord leading, 192 battles each: 84% with first weapons, 78% with second ones. No second weapon is simply better.

Since v0.132.0 his figure holds the weapon he fights with. ChatGPT modeled the 24 weapons (HOUSE_ART.md, ticket 17; `assets/battle3d/models/arms/`), and the picture maker puts them into the hands of the same figure: sheets `lord-HOUSE-NAME-second`, ordinary and close up. Both sets are fetched before the fight (`hmArms.sheet`).

Check: `second weapons`.

Check: `lord powers` (every power by itself, for your lord and a rival's, quests, bounty gold, saves, what the field shows).
