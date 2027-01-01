# Camera and cuts: one phone, and she moves

Contents: What she does instead of a cut · From where we see her · Where to cut, and why · Views for a prompt that is cut on purpose

> **Read `unedited.md` first.** The owner asked for variety of angles, and later the same day for reels that feel unedited. Both go together only in one way: **the phone stands still and she makes the variety herself.** After a cut she is in the same place, a little nearer or back home. Never another corner of the room, no inserted hand or cheek. (For prompts written new. The ready prompts have a few near views of their own, leave them as they are.)

| Instead of a cut to ... | She does it, inside the piece | Words for the prompt |
|---|---|---|
| her cheek from very near (with a coloured cream only after the cut, `instructing.md`) | leans in, turns her head, sits back | "- 13.6 to 15.4 s: she leans in until her cheek fills most of the picture, turns her head so that the light runs over the wet skin, then sits back into the normal view." |
| the pack at the lens | brings it to us for a second and takes it away again | "- 4.0 to 5.6 s: the bottle comes up towards the lens, a little tilted, label to us, and goes down again." |
| her hand with the drop | lifts the back of her hand towards us while she talks | "- the back of her hand comes up towards the lens, a wet line runs on it." |
| the side of her face | turns away to reach her jaw or ear | "- her head turns to the side, chin up, the flat hand goes along her jaw." |
| further back | sits up, both arms up for her hair | "- she sits back, both arms go up, she pushes a clip into her hair." |

Two or three of these in 18 s. Each shot still starts with a CAMERA line, and it says the same every time: "normal view as in @Image1, the same distance".

## From where we see her: another view for every ad

One view for the whole video, another one for the next ad. For a new woman `start.py` deals it (`scene`, eight views in `cards.json`), and it goes into her photo and into `first_picture`. **Never write "the phone stands": the model draws every phone it reads about.** Say from where we see her. It does not fit what her hands do? Then decide new: first the buyer's moment, then her hands, then from where we see exactly these hands best. Another table is not another angle: the height, the side or the distance has to change.

| View | Sentence | Take it when | Risk |
|---|---|---|---|
| **A little below her eyes** | "We see her from a little below her eyes, straight on, chest up, the corner of the ceiling behind her" | always works, we used it most | looks like all the others |
| **Low and close** | "We see her from low down and very close, a wide lens, her hand in front is bigger than her face" | something lies in her palm, cream or drops | big hands can go wrong, look at the picture first |
| **From one side** | "We see her half from her left side, near, one cheek and the ear more than the other" | she strokes along one cheek, a shine, drops under one eye | the far cheek is hidden, so her head has to turn for the second side |
| **Leans in** | "One shoulder points to us, her head leans into the picture, her face near the lens" | an opinion, a secret, a small area like the eyes | little room for both hands |
| **Further back** | "We see her from a bit further back, down to the waist, both elbows in the picture" | headband, clips, arms, shoulder, getting ready | face and label get small, not for a small area |
| **Beside the window** | "We see her from the height of her chin, straight on, the daylight comes from one side and runs over her cheek" | fresh, morning, texture on the skin | the light may jump at a cut |

These come from the reels the owner chose. "A little below her eyes" and "low and close" we have made ourselves, the others only seen in real reels: look at the first picture before the video. An own view is welcome when it has a reason.

In all of them: her face is large in the first picture, both hands have room, and the phone never moves.

## Where to cut, and why

**No reason, no cut** (owner, 25 December 2026). From 84 real talking reels, 833 cuts measured, 166 looked at one by one:

| Reason | Share | What happens | On which word |
|---|---|---|---|
| **skip** | 25% | the dull or difficult part is left out, the next step is already happening. **For us the most important one:** shut before the cut, open after it | anywhere |
| **new thought** | 25% | next point, other hands, same view | after the full sentence |
| **home** | 11% | back to her face after a close view | first word of the next sentence |
| **show** | 10% | we go to the thing she names: pack, drop, skin | just before its name |
| **next place** | 8% | same rubbing, already on the forehead | middle of a phrase |
| **nearer** | 5% | her face comes close for something personal | middle of a phrase |

The rest (16%) only takes out a breath. We do not do that, the voice stays whole: a step nearer in the edit covers it.

**Never cut** between the product touching the skin and the third stroke, in a joke or its last word, while we read the name on the pack, from one close view to the next without coming home (allowed once, and in a ready prompt), to another room, light or clothes, or because "it is time for a cut".

**Write it into `cuts` of the plan, `fill` puts it above the prompt,** `preflight.py` reads this table. If you cannot fill in "Why here", take the cut out:

```
| Cut at | On the word | Reason | Why here |
|---|---|---|---|
| 3.2 | "So this one's" | skip | Unscrewing is dull and goes wrong. Shut before, open after |
```

After the video look at one picture before and one after each cut: bottle, amount on her skin, hair, clip.

## Views for a prompt that is cut on purpose

For a new prompt after a real reel with several views, `Edited on purpose: yes` above it. Real reels: three views in 20 s, 82% of the time the normal one, another view lasts 1 to 2 s and we come home to her face. Ours need 1.5 s or more, the model skips shorter ones. **The room, the light and the clothes stay the same, and her hand does something we want to see.** That is why it does not feel like an advert.

| View | CAMERA line | Made well |
|---|---|---|
| **Home** | "Normal view: front camera a little below her eyes, chest up, the ceiling corner behind her." | yes |
| **Near on the cheek** | "Very near: her cheek and jaw fill the picture, face turned to the side, one ear visible, the room only a blur." | yes |
| **Pack at the lens** | "The pack stands upright close to the lens, sharp, bigger than her face. Her face behind it is blurred." | yes |
| **Palm or hand** | "Very close on her open palm, seen a little from above, fingers towards us. Behind it only her clothes, blurred." | yes |
| **Tip at the lens** | the drop, ball or brush right in front of the lens, her face soft behind it | yes (`morning_drops`, `cold_ball`, `read_box`) |
| **Only skin** | "Only her cheek from the eye to the corner of her mouth, two fingertips press." | yes (`quiet_sun`) |
| **Into the jar** | "The open jar is tilted to the lens, we look inside, one finger comes from above and takes some." | not yet |
| **Further back** | "Further away: we see her down to the waist, both elbows in the picture." | not yet |

- **A CAMERA line first in every shot:** how near, from where, what is sharp, what is not in the picture. "Normal view as in @Image1" is enough for home.
- **Her mouth is not in the picture?** "Her voice goes straight on: ELLA says: ..."
- **After every other view say the state again:** what is on her skin, in which hand the pack is, open or shut.
- At most one view that says "not yet" in a video. Never a zoom, a drone, circling, or a still picture of the product.
