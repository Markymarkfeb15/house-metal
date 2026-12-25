# House Metal: art mistakes and how we fix them

> **ChatGPT: before any work, open [CHATGPT_QUEUE.md](CHATGPT_QUEUE.md) on main. Do only the job it marks READY. If it says WAITING, there is nothing for you yet.**

> **For ChatGPT or any coding agent:** when the queue or Mark says "do art fix N", read "Rules for every art fix" and then "Art fix N" in this file, and follow them exactly. One art fix per pull request. This plan is kept on `main`; the work happens on the `art-fixes` branch.
>
> Written by Claude (project manager), 24 Dec 2026, from Mark's request that day: "I need you to find errors in art. Shields in chests, lines that don't match up, and anything that you think doesn't look good."

Claude looked at every 3D figure close up, in every move, and at the campaign map and battlefields. The passing checks had missed all of this, because they count bones and triangles and don't look. The pictures are on the `art-fixes` branch in `tools/battle-art/faults/`.

## Who fixes what

| # | Art fix | Who |
| --- | --- | --- |
| 1 | Shields inside chests, crossbows aimed at the sky, bows swung like swords, weapons through bodies | Claude |
| 2 | Lords of houses 0 to 4, and the seven big men in black plate | ChatGPT |
| 3 | Campaign map: sea routes, rivers, coast roads, borders, map edge | Claude |
| 4 | The twelve women lords | ChatGPT |
| 5 | Battlefields: castle walls, forest floor, roads, rivers, fields, map edge | Claude |
| 6 | Men lords of houses 5 to 14 | ChatGPT |
| 8 | Outlaws, officers and the Royal Blade | ChatGPT |

## Rules for every art fix

- Branch from the latest `art-fixes` and open a pull request into `art-fixes`. Never push to main, never merge, never change repository settings.
- Change only the `.glb` files the art fix names. Keep each file's path, the skeleton, the bone names, the `Idle` and `Walk` clips, the overall height and the size limits as they are. Don't touch `index.html`, the picture sheets or the version: Claude makes new pictures from your models.
- Fix the shape, not the picture: a part that floats must touch the body, a part that pokes through must go under or be removed.
- **Look at your own work before you open the pull request.** `node tools/battle-art/look.mjs head /tmp/look lord-1-rowan` draws a figure large from four sides; the views `all`, `legs` and `close` show him walking, striking, falling and from the waist up. Its first lines say how to use it, and it needs the same tools as `bake.mjs`.
- Put the `head`, `legs` and `all` pictures of every figure you changed in the pull request, before and after.
- `npm run check` must pass. Say what you changed in each file and what you were unsure about.
- Then comment on pull request 59 naming it, for example "Art fix 2 is ready: PR 140".

A figure is done when all of these are true from every side, at rest and in every move:

1. No hole shows skin, hair or background through a helmet, cloth or armor.
2. Nothing floats: brooches, scales, plates, straps, emblems and cloth all sit on the body.
3. Nothing stretches into a thread when an arm lifts.
4. The weapon and the shield are clear of the head, chest and legs at rest.
5. The house colour is the house's own, and no large part is so dark that it reads as a hole. Keep the darkest cloth or armor at about 18 percent brightness or more.

## Art fix 2 (ChatGPT): lords of houses 0 to 4 and the men in black plate

Branch `art-fix-02-lords-a`. Pictures: `houses-0-1.jpg`, `houses-1-2.jpg`, `houses-3-4.jpg`, `house-4.jpg`, `houses-10-11.jpg`, `houses-9-14.jpg`.

1. **Broken helmets.** Rowan, Cedric, Morran, Corvin, Halvard, Sten, Brennan, Rhydan: hair and scalp from the sculpted head break through the right half of the helmet, so half of it is missing. Make the helmet enclose the skull, or trim the hair and scalp under it.
2. **Helmets that look like red bowling balls.** All of the above and Garran, Varek, Eirik, Orrin wear a smooth, glossy, dark red dome. Give them steel helms with a brow band, a nose guard or a proper visor, and some wear. Take the red off entirely for houses 3 (Frost) and 4 (Thorn), whose lords wear Crimson's red now, also on Halvard's, Eirik's, Sten's, Alys's, Brennan's and Orrin's weapons.
3. **Capes like a stiff board.** Garran, Varek, Eirik, Orrin have a short flat trapezoid on the back. Give them a draped cape to the knee, like Edric's, in the house colour. Eirik's is black and should be Frost's.
4. **Plate with holes at the back of the thighs, and loose scraps at the boots.** Garran, Varek, Eirik, Orrin, Vorrak, Granite, Ollo. Close the thigh plates and remove the scraps.
5. **Floating brooch and collar.** Edric, Cedric, Morran, Corvin, Halvard, Brennan, Rhydan (and Garrick): the brooch hangs in the air in front of the chest, and the folded mantle stands away from the left shoulder. Lay both on the chest.
6. **Axe blades in the chest.** Garran and Halvard hold the blade turned toward their own body. Turn it to face forward and away.
7. **Mark and Reuben:** a small loose disc floats beside the right hand and knee. Remove it.
8. **Braxton's shield** is maroon with a broken pattern like two question marks under the bear. Make the field Metal's purple and the pattern whole and even on both sides.
9. **Granite:** the wings are flat black triangles on sticks. Make folded stone wings with some thickness, in grey stone. **Ollo:** his head glows pale green. Give him natural skin with a green-grey cast. Lift the near-black plate on both.

## Art fix 4 (ChatGPT): the women lords

Branch `art-fix-04-lords-b`. Hannah, Nyra, Elara, Sigrid, Alys, Isolde, Selene, Liora, Astrid, Alicia, Veyra Sable, Ashley Lindsay.

1. **Skin thread.** When the left arm lifts, a thread of skin stretches from the hand down to the hip, on all twelve. Some corners of the hand mesh ("Real hands and closed staff grip", "Hannah_Original_Hands_and_Staff") follow the hips or a leg. Bind the whole left hand to `LeftHand`.
2. **Missing legs.** Liora, Astrid and Alicia have no shins: boots stand by themselves under the skirt. Add the leggings back.
3. **Skirts cut short.** On Liora and Astrid one long front panel still hangs to the ground. Shorten it to match the skirt.
4. **Red knees.** Elara, Sigrid and Alys have dark red knee balls that show in every move. Use the legging's colour.
5. **Black triangles in the shoulder cape**, on all but Hannah, and small horn-shaped tufts at the hairline of Sigrid, Alys, Isolde, Selene, Liora, Astrid and Alicia. Close the cape and smooth the hair.
6. **White shards through the cape.** Isolde and Selene: a shield on the back cuts through the cloth. Remove it or hang it outside.
7. **Ragged right hand.** The fingers around the staff, bow or haft end in spikes on Elara, Sigrid, Alys, Liora, Astrid, Alicia, Veyra, Ashley and Nyra. Close the hand.
8. **Wrong and too dark colours.** Isolde is House Dragon (magenta), Selene and Liora are House Moon (pale silver-blue), Astrid is House Wolf (rust and brown fur). All four are near-black and maroon now. Dress them in their house's colours.
9. **Axe blades in the chest.** Elara and Liora: turn the blade forward and away.

## Art fix 6 (ChatGPT): men lords of houses 5 to 14

Branch `art-fix-06-lords-c`. Pictures: `houses-5-6.jpg`, `houses-6-7.jpg`, `houses-8-9.jpg`, `houses-11-12.jpg`, `houses-13-14.jpg`, `houses-9-14.jpg`.

1. **Faces hidden.** Leofric and Ragnar: the cap sits over the whole face, and only a moustache hangs below it. Lift the cap so the face shows.
2. **Torn white neck.** All sixteen men of houses 5, 6, 7, 8 and 9: the neck ends in a ragged white edge above the collar. Join it to the body.
3. **Armor floats in front of the chest.** Scales on Lucan, Darian, Alaric, Leofric, Ulf, Hakon and Marcus; breastplates on Cassian, Emmerich, Silvan, Aurelian and Theon that stop halfway round; crossed straps and the emblem on Tavian of Sun, Aster, Ragnar and Gideon. Lay them on the chest and wrap them round to the sides.
4. **Two capes.** Kyle, Fenrik, Dorian, Austin, Mordren and Gerald wear a flat second cape over the first, in another shade. Keep one.
5. **Axe blades in the chest.** Darian, Leofric, Ragnar, Gideon: turn the blade forward and away. Mordren's scythe blade crosses his own face: turn it outward.
6. **Shields on the back** cut into the cape (Cassian, Lucan, Darian, Tavian, Emmerich, Alaric, Leofric, Aster, Silvan, Ragnar, Ulf, Hakon, Aurelian, Theon, Marcus, Gideon). Hang them clear of the cloth, on a strap.
7. **Hakon's hat** is a tall tube. Make it a wrapped fur hood that shows his face.
8. **Floating brooch** on Kyle, Fenrik, Dorian, Austin, Gerald, Mordren and Jeff: lay it on the cloth.
9. **House colour on faces.** Some of these men have patches of their house colour on the skin and beard. Garrick's picture (`models/char/garrick.glb`) has the same layout and clean skin: copy the head part from it. Keep every helmet a pointed medieval one, never a round dome.

## Art fix 8 (ChatGPT): outlaws, officers and the Royal Blade

Branch `art-fix-08-outlaws`. Pictures: `outlaws.jpg`, `officers.jpg`, `royal-blade.jpg`. Models in `assets/battle3d/models/outlaws/` and `crown.glb` and `char.glb` in `assets/battle3d/models/special/`. In the pictures the outlaws' house-coloured cloth shows as black; that was the viewer's mistake, now corrected, so leave their cloth as it is.

1. **Faces.** Both officers, the brigand bowman and the hedge mage have no eyes. Give them the eyes and brows the other outlaws have.
2. **Shirt through armor.** The layer underneath breaks through in ragged patches on the chest, belly and sleeves of the officers, the coastal, mountain and lowland chiefs and the axe, mace and bow brigands. Trim it where armor covers it.
3. **Shoulder cups.** The officers' shoulder plates hang open above the arm, with a grey ball inside. Close them onto the shoulder.
4. **Cinder Maul** (`char.glb`): a round shield boss with no shield is left on the left forearm. Remove it.
5. **Royal Blade:** three small balls float around the sword hand, the crown on the white tabard is cut off, and the picture on the shield is off centre. Remove the balls, and make both emblems whole and centred.
