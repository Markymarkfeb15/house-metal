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

## Still open

A lord's second weapon can't be chosen in a real-time battle (it was a switch once a round on the grid), so its effects and the quest steps that need it wait for that.

Check: `lord powers` (every power by itself, for your lord and a rival's, quests, bounty gold, saves, what the field shows).
