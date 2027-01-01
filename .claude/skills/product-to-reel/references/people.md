# The women

Contents: Cast her for the product · Why they look AI · What makes her look real · Her face in words · How made up is she · How to write her · Words that went wrong · After every picture · Her with the product · The product sheet

A new woman comes after the script, so that she fits it. Adults only, UK, US and European, no South Asian characters. A new character gets another age, face, hair and room than the last ones. **The character of an account keeps her face, age, hair, voice and home,** only clothes, light and corner change: use her saved pictures and her voice sample, never a new prompt that describes somebody like her.

**What the owner wants: clean, yet real.** "Influencer skins look clean yet real", "real people do make-up". Real is the light, the room, the moment and an ordinary face. Real is not damaged skin.

## Cast her for the product, before her face

The owner, 29 December 2026, about brow products: "the girls don't have sharp brows, so why would somebody buy this when there is no purpose of it? We should have characters based on the product we are selling." So the first thing we decide about her is not age or city, it is **what the product needs on her.** Three questions, answered in `product.md` and in the line `cast` of `values.json` (`prompts.py fill` stops without it):

1. **What does the product work on?** She has to have it, and it is worth looking at. A clay that holds hairs needs long hairs of her own.
2. **Is she somebody who uses it, or somebody it has to help?** Two ways, both run for months. **Somebody one wants to look like:** lashes, brows, lips, make-up. She is pretty, she has beautiful ones of her own and looks after them. **Somebody like me:** lines, dry skin, redness, spots, body. One sees on her what the product is for. Ask which one the buyer wants to see. Never mix them up in the words: a pretty woman does not say that her lashes came from the serum.
3. **Does a phone see it at once,** in the first picture, without a word? Contrast, distance, light from one side, nothing in front of it (fringe, make-up, glasses, a hand).

**And the end pays it off:** we see on her what the product is for. Only what it really does, the same woman, no new hairs, no new skin. How 53 real women look (skin, expression, clothes, small things, place), one per line: `women.jsonl`.

| Product | She has | Not her |
|---|---|---|
| **Brow clay, wax, soap, clear gel** (counted: 5 of 5 running adverts, 29 December 2026) | full dark brows with long hairs that hang down, hair pulled back, forehead free | thin or plucked brows (nothing to hold), light blonde ones (nobody sees it), brows from the salon |
| Brow pencil, tint, brow serum | gaps, a thin outer end, one can see the skin | full brows |
| **Lash serum, mascara** (looked at: the two that run longest, 448 and 429 days, 1 January 2027. The owner the same day: "pretty, with good eyelashes, instead of women that do not have eyelashes") | a pretty woman with long lashes of her own, eyes large in the picture, hair done. She shows how she looks after them and **never says that they come from the serum** | short thin lashes, nobody wants to look at them. False lashes |
| Eye serum, patches | ordinary soft shadows or a little puffy, morning | a smooth face of 22 |
| **Serum against lines or for firm skin** (peptides, retinol. Looked at: 4 of 4 running adverts, 29 to 418 days, 29 December 2026) | a woman of about 45 to 60 with lines one can see, bare skin, near and in plain daylight | smooth skin of 25: she does not need it, and nobody of 50 feels meant |
| Serum or cream for shine, vitamin C | bare cheeks that look dull in side light, the age of the buyer | cheeks that shine already |
| Sunscreen or tint that goes on white | skin on which one sees white: tanned, olive, brown, freckles | very pale skin |
| Cleanser | make-up on that comes off, or a washed bare face that is a bit red from the towel | a face that is done and stays done |
| Body lotion | dry shins, knees, elbows in side light | smooth legs from a catalogue |
| Lip balm | dry lips with fine lines | gloss on them already |

The rows in bold were looked at in running adverts. The others are our own reasoning: look at five running adverts of the kind before you decide, and correct the row.

## Why they look AI: light and colour, not pores

The owner, 26 December 2026: "too polished, shiny face. Polished does not mean add pores. The setting and the light play a role too: too sharp places, even light." So we compared 24 of our women with 23 real creators with light skin:

| | Real, middle (8 of 10 lie in) | Ours |
|---|---|---|
| **Red in her skin** | 23 (17 to 27) | 13, pale beige |
| **Brightness of her face** | 64 (55 to 70) | 74 |
| **Whites in the picture** | 78 (73 to 85) | 88, nearly burnt out |
| **Colour changes over her face** (forehead, cheeks, nose, chin) | 5.0 (3.7 to 8.9) | 2.6, like one coat of paint |
| Her eyes | darker, half shut | pale green or grey, wide open |
| Pores, shine, left against right | 13.3, 14, 1.9 | 13.2, 14, 1.8, the same |

"Shiny and polished" is a face that is too bright and has no blood in it. Pores were never the difference, so asking for them only paints patches.

## What makes her look real

The owner sorted 28 first pictures into "real" and "AI slop" (1 January 2027). Measured, light and colour are nearly the same in both groups. What differs is **what we asked her to do.** Six were AI, and each had one of these:

| AI | Real |
|---|---|
| she is posed: elbow on a table, on the stairs with a knee up, both hands arranged, seen down to the waist | head and shoulders, near, she is simply there |
| she acts a feeling: a scowl, a doubt one can read from far | calm, or just before the next word |
| she is dressed for a picture: leopard robe, dungarees with lemons beside her | one plain top, something small in the ears |
| redness, wrinkles or marks were asked for, twice or as a list: they are painted on | few words about the skin, and they say what is good: even, healthy, fresh |
| every room dark brown, one door behind her | a room as bright as its light really makes it, a little softer than she is, with depth |

**Then fifteen new women were made after this, one try each,** the first four approved at once ("they look all fine and nice"). What the prompts had in common, to be written new for each woman:

1. **"She films herself often and takes good care of herself."** This one sentence does more than any word about skin.
2. **Near, mostly:** her face in the upper half, about half as wide as the picture, head and shoulders, arms down, no hands. The dealt `view` may ask for more distance or another side, then follow it. This is `portrait` in the plan. **Hands, pose and product come with the one edit** and stand in `first_picture`, also when the product is not there yet.
3. **Her face** in one friendly sentence, **one small thing with eyes or head** (looks just past the lens, eyes come back to us, thinks of the next word), mouth calm.
4. **Skin:** one calm colour with small soft differences, only the nose a little warmer, a few small marks and fine pores one only sees from near, even, healthy and fresh. Bare: no make-up, her own brows and lashes, lips in their own colour, and the make-up words into the negative prompt.
5. **Older:** "a few fine lines at the outer corners of her eyes", once, nothing more. The model adds five to eight years by itself, so ask for a younger age than you want.
6. **Clothes: one plain garment, or one special piece she would really own.** Creative is fine (crochet cardigan, work jacket over stripes, scarf round the braids: eight tries, none looked dressed up). One piece is special, the rest is quiet, and nothing stands beside her that belongs to the look.
   **Age: say the number once and nothing else about it.** Three batches on 1 January 2027: only the number, 6 of 7 women of 27 to 31 looked right. "Teenager" in the negative prompt, 6 of 8 came out 38 to 50. "Young woman, smooth young skin" and "middle aged, wrinkles" in the negative prompt, 6 of 6 looked 15 to 20. So no word for young or old, neither in the prompt nor in the negative one. For a woman in her late twenties ask for 27 to 29 with a little make-up, and for about 26 without any: bare faces come out some years older (a bare one of 29 looked 34).
   **Adults only, also to the eye.** Would somebody ask whether she is eighteen? Then she is not used, whatever number stood in the prompt.
7. **Light from in front or from one window.** Never name a ceiling light or a bulb, it gets painted. Warm light: "warm white".
8. **The room:** two things near, one thing further back, and **how bright the room is, in words: "the walls behind her are as light as her face"**. Never "a little darker than she is": the model makes it nearly black. The owner, 1 January 2027: "why same light and all I am getting". Measured, 0 to 100: 47 real reels 50 in the middle, our 16 new women 18. Home, light and view are dealt by `start.py` (`scene`).
9. **"One single frame"** at the beginning, and "split screen, collage" into the negative prompt: once the room became a second picture below her.

Still wrong now and then: eyes too wide or too far to the side (say "relaxed lids"), arms stretched out like in a selfie, lashes that look made up in pretty women ("her own lashes, no mascara", and mascara into the negative prompt).

## Her face in words

Written new for each woman, no list. What one sees in running adverts and what the picture model does with a word:

- **Soft shapes.** Round, oval, heart shaped, wide, always with some cheek. Words for bones ("strong jaw", "high cheekbones", "long narrow face"), "crooked nose", "bump", "thin lips", "heavy lids" are painted much too strongly: on 31 December 2026 eight women in a row came out hard and old, "like a witch" (owner). The same model with soft words: "very good". `made.py check` stops them.
- **One thing of her own** that a friend would describe her by, in a friendly word: freckles that stop at the forehead, a mole, a gap in the teeth, a grown-out fringe.
- **She comes from one real place.** Skin, hair, eyes and brows follow from there together, and not each British woman is pale, not each German one blonde.
- **Skin has two or three soft colours:** forehead and chin paler, cheeks and nose warmer. Say a warmer nose once. Redness, pink cheeks or spots as extra words become painted red patches.
- **From 50 on she is a woman one likes to look at, not a warning.** One short mention of fine lines, a cared-for haircut, small earrings, a good jumper, awake and friendly eyes. Lists of wrinkles, age marks and creases gave the faces the owner called AI.
- **Hair she did something with,** for a reason of today: clipped up because she is washing her face, behind one ear, still damp.

## How made up is she

The owner, 1 January 2027: "All of them have a make-up. We need some without make-up as well." True: the first picture had "full brushed brows, soft long lashes, lip gloss" in every prompt. Now `SKIN_LOOK` is a choice, and it comes from the product and the moment. In one order all kinds appear.

| | When | What to say |
|---|---|---|
| **Bare** | cleanser, cream, serum, sun, evening, shower | no make-up, her own brows and lashes as they are, bare lips in their own soft colour. All make-up words into the negative prompt |
| **A little** | she is on her way out, or films herself often | one short phrase, nothing named singly: each named thing is painted thick |
| **Model type** | lashes, brows, lips, make-up | pretty in a natural way, clear cared-for skin with fine pores one only sees from near, long lashes of her own, well shaped brows with a little skin between the hairs, done hair |

Never "flawless", "perfect", "porcelain": they become plastic.

## How to write her

`prompts.py fill` puts `FACE`, `SKIN_LOOK`, `HAIR`, clothes, room and light from the plan into the sentences that work with this model (`prompts/common.json`). What follows is for a picture of a woman without an advert, for `women/`.

**Krea 3** on fal: `krea/v3/text-to-image`, 768 x 1344, `reasoning_level` "medium", png, a seed, a `negative_prompt`. Say the price (`video.md`, "Numbers") and show the prompt first. The model rewrites every prompt before it paints and the result shows the new text: read it when something strange appears.

1. `python <skill>/scripts/setting.py suggest --when evening` gives a real light, room, clothes and hair (`rooms.md`, "The light first").
2. Write her after "What makes her look real" above, in the order of `prompts/common.json`: FIRST_TOP, near and calm, one small thing with eyes or head, skin, hair, clothes, room, FIRST_END, and NOT as negative prompt.

What the form does, and why:

| In the prompt | Because |
|---|---|
| "a paused frame of an ordinary phone video", she is busy and looks at her hands | a woman who stands still and smiles at us is a stock photo |
| **her own face in words:** shape, nose, eyes, brows, lips, soft words | without it Krea paints the same woman every time: hazel eyes, wide mouth, strong chin |
| "her forehead and chin are paler, her cheeks and nose a little warmer, the colours fade softly into each other" | one even skin colour is what made ours look painted |
| light from one side, one cheek a little darker, "her face is normally bright" | the same light everywhere looks like a studio. The room is as bright as `start.py` has dealt it, and its brightness is said in words |
| a room with depth, in which nothing is arranged (`rooms.md`, "Depth") | "only a plain wall" stood in our own prompts, in 10 of the last 19 women. Of real creators 15 % sit in front of one |
| one short make-up phrase, or none | every make-up item that is named gets painted thick |

**An example the owner liked** (body lotion, 26 December 2026, all three women made with this form: "they all are good"):

> A paused frame of an ordinary phone video that a woman films of herself at home in the evening, she is busy and does not look at the camera. A white English woman of 38, well rested, she looks after herself. Her bare forearm lies across in front of her, an uneven thin white stripe of body lotion is on it. The flat fingers of her other hand are just about to touch the stripe. She looks down at her arm, lids half lowered, lips shut. [Her face, written for her.] Her forehead and chin are paler, her cheeks and nose a little warmer, the colours fade softly into each other. No make-up, she has just washed. A dark green towel is wrapped round her wet dark blonde hair, two wet strands hang out. She wears a cotton strap top with small blue flowers. Warm lamp light in the room, walls and ceiling a quiet yellow brown, not orange. The same light reaches her face from one side, her face is normally bright, the other cheek a little darker, the lamp itself is not in the picture. Behind her: only old pink tiles and a shut door. Front camera at arm's length, a little below her eyes, from the waist up. Soft compressed phone video, details a little smeared. No text.

Take the form, not this woman. All three looked serious, because eyes down and lips shut belong together: a small smile comes in the video. A script that needs her eyes on us gets them there too, or a pose from `hooks.md`, always calm.

**Approved before that:** Aoife ("yes she looks", when asked if she looks real) and four women in a dark room, warm lamp, low sun and lilac light ("Yes, like this").

**The trained model is not used any more.** With the same words it came out paler and smoother (red 7 and 11 against 23). Training is on hold, the owner does not want to organise filming.

## Words that went wrong

Krea paints every word you name, and strongly.

| We wrote | It painted | Now |
|---|---|---|
| visible pores, fine lines, sun spots | patches, tired old skin ("so bad and fake", owner) | nothing about the skin except how the colours fade |
| clear even skin | one coat of paint | how the colours fade over her face |
| pink cheeks, soft blush | red cheeks, a red nose | "a little warmer" |
| satin rose lips, tinted lip balm | shiny red lips | "only a little darker than her skin" |
| light on face and room "in the same way" | friendly studio light | light from one side |
| weak light, dim light, in the shade, "a little darker than she is" | an almost black picture | say how bright the room is: "the walls are as light as her face" |
| a lamp stands beside her | the lamp, a yellow room and a white face: she looks cut out | the light comes from one side, "the lamp itself is not in the picture" |
| golden, glowing | orange walls | "a quiet yellow brown, not orange" |
| leaning in very close | stretched face, big hand, a stare | arm's length |
| "between two words", amused, one eyebrow up | comedy faces | a calm pose |
| marble, a mirror, framed photos | a showroom, a missing back, broken little faces | old tiles, a door, a curtain |
| "her upper arm fills most of the lower half", "very near to us" | forearm, upper arm and shoulder all huge and flat: "body builder woman" (owner) | "the elbow is down at the bottom middle and near to us, the forearm goes up from it and gets narrow towards the wrist, the upper arm goes back behind it to her shoulder. An ordinary slim arm, about half as wide as her head" (right at once, 26 December 2026) |
| thick wavy ribbon of lotion | cake icing in a zigzag | "a thin line of white body lotion, squeezed on in a hurry, uneven, a little wider at one place, its lower end already runs down" |
| brows "strong and bushy", "the hairs hang downwards over the bone to her eyes" | black painted brows, and hairs like a fringe in front of her eyes (29 December 2026) | "full and natural with a little skin between the hairs, a bit untidy". The exact state of the brows comes from the one Seedream edit: it made both brows real at the first try |
| phone propped on the table | a phone in the picture | never say where the phone stands |

She often looks about five years older than you ask. For an advert one woman is made, and a second one only when something is wrong (owner, 1 January 2027: "right in the first attempt, not generate and reject"). For a whole set of new women show two or three first.

## After every picture

1. **The whole body first, from two steps away:** do head, neck, shoulders, arms and hands belong to one ordinary person? A forearm is about half as wide as the head, an upper arm a little more. Something near the lens may be bigger, but then it covers what is behind it and only that one piece is big. An arm that lies flat across the whole picture and is big everywhere looks like a bodybuilder (owner, 26 December 2026). Put the real first frame beside ours before showing it.
2. **Look at full size:** hands, teeth, hairline, clips, a phone in the picture, letters on bottles behind her.
3. `python <skill>/scripts/realcheck.py picture.png` compares her with the real creators. Numbers show where to look again, the eye decides: a good picture often has two or three outside.
4. **Too dark is normal for Krea** (40 to 51 instead of 64): `python <skill>/scripts/lift.py in.png out.png`, free. Then look at a near arm or hand: product on it must stay visible.
5. **A picture that we already have in flat light:** `python <skill>/scripts/reallight.py in.png out.png` gives it the look the owner chose ("number 3"): real skin colour, the room darker, cooler, a little softer. Indoors, once, on the finished first picture. It changes only light and colour, an advert smile or a catalogue room stay.
6. Painted red patches: `python <skill>/scripts/redness.py picture.png`, repaired with `lessred.py in.png out.png 10 12`. Its limit of 3 for cheeks is strict, real ones have 1.6 to 8.4.
7. They want to choose? Put the women on one board. Do not argue with the pick: our own favourite was called "looks AI" once.

## Her with the product: one edit, never two

Her plain photo first, then **one** edit with Seedream 5.5: pose, clothes, product and its trace together. `fill` writes it into `EDIT.txt`, what belongs in it stands in `hooks.md`, "From the product to the first picture". On fal: `bytedance/seedream/v5.5/edit`, `image_urls` (her photo, then the sheet), `image_size` {width 768, height 1344}, `output_format` png. Every edit paints the whole picture new, so a second edit ruins her face. If it is wrong, change the words and start again from the original.

Describe the whole pack from top to bottom, above all the cap: "a white screw ring with fine ribs, on top a soft rubber dropper bulb with a round dome end. It is a dropper bottle, not a pump". "The cap is shut" alone gave us a pump on a dropper bottle.

If the product comes in later, use her untouched picture as the first frame and let the video bring it in.

**The pose fits her age and her body** (owner, 27 December 2026, about a woman of 52 on the stairs with one knee pulled up to her chest: "how can she sit like this, it's too difficult for them"). We had taken the pose from a real reel with a much younger woman. Moves and seconds are taken over, the way of sitting is not: ask for each woman how she would really sit there. Older: on a chair, at the table, on the edge of the bed, both feet on the floor. **Do not write "both feet on the floor" into the prompt,** Krea then paints her from head to feet (27 December 2026, repaired by cropping near before the edit): "we see her down to the lap". And say trousers, a pyjama shirt alone gives bare legs.

## The product sheet

**First `sheet.py`: it cuts the sheet out of the client's photos, free, and every letter is right.** Only when the photos do not fit: `prompts/sheet.txt`, Seedream 5.5 from the client's photos, 21:9, clean views in one row on light grey, no hands. **Because she puts it on, the sheet needs the open pack too:** the open neck, the dropper, pump or spatula, and the real texture, all taken from the client's photos. If no photo shows the open pack, ask the client before going on.

**Every part in its true size, the video copies lengths literally** (owner, 27 December 2026: "the model actually takes the literal length"). Our sheet had a glass tube barely longer than its cap is wide, so she held a tiny stick. In six real pictures the glass that can be seen is about 1.7 to 3.5 times as long as the cap is wide. So write a size in cm for each part, stand the parts beside each other, upright and not foreshortened ("the dropper stands beside the open bottle: 3 cm rubber top and cap, under it 6 cm glass tube, it reaches nearly to the bottom of the bottle"), and check three things before going on: does the cap fit the neck, does the glass reach nearly to the bottom, is the pack as big as her hand says. The same goes for the first picture: pack and part at the same distance from the lens, else one is twice as big as the other.

**The video copies the texture view one to one, shape and size.** We drew a perfect ball with a tail, and exactly this disc with a tail lay on her cheek. So show the texture as it should lie on the skin: small uneven dabs, as big as a fingertip, **in the same scale as the jar beside them**. Seedream draws them too big (half a jar) even when the prompt says a fingertip: measure them, a jar is about 7 cm and a dab 1.5 cm, and shrink them by code, that is free on a sheet. Compare every letter with the photo.
