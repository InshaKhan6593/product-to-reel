# Where she films and how she is styled

The owner, 26 December 2026: our pictures should not look like AI, and the places should be like the places where real creators film. So the rooms got the same treatment as the outfits.

## The light first

The owner, 26 December 2026: "in the reels I have seen many things, neon light, dim light, backgrounds and outfits, but we never get images like that. See it from real reels and make it structured." True: our list had places and hair and not one word about light, so every woman stood in the same friendly daylight.

271 people in our saved videos, sorted by eye by one reader:

| Light | How often | Her face / the room, of 100 |
|---|---|---|
| Plain daylight or ceiling light | 65% | 60 / 50 |
| **Warm lamp in the evening** | 13% | 68 / 51 |
| **Dark room, light only from the front** | 10% | 68 / 23 |
| **Something lit behind her:** shelf, mirror, bulbs | 5% | 66 / 46 |
| Car, plane, shop | 4% | 57 to 70 |
| **Low sun with hard patches on the wall** | 2% | 62 / 36 |
| Coloured or neon light | 1% | 74 / 29 |

**The rule behind it: her face is always normally bright, only the room changes.** So "dim light" never means a dim face.

- **For an advert `start.py` deals home, light and view,** none of the last ones, and the room is measured afterwards. The tool below is for women made without an advert, or when you look for an idea.
- `python <skill>/scripts/setting.py suggest --when evening` gives whole real settings that our last pictures did not have, with a sentence for the picture model. `find`, `log` and `used` like the other tools. The data: `settings.jsonl`, 59 real settings in one form (light, room, behind her, clothes, hair, hands, when, what makes it special).
- About one of three real ones has a special light. Coloured light is rare, use it when the script has a reason.
- **Mix:** light and room from one line, clothes and hair from another. A whole line is one creator, and we do not copy creators.
- **A lamp that is named gets painted.** "One small white light stands in front of her face" put a bulb into the picture. Write that the light comes from the front and that the lamp is not in the picture.
- "Golden", "glows" and "yellow" together made orange walls. Write "a quiet yellow brown, not orange".
- Tried once each with Krea 3 (`characters/real_light/round2.jpg`): dark room, warm lamp, low sun, lilac glow. All four lights came out at the first try, the faces a little dark. **Count on that with Krea:** also with "her face is normally bright" the face came out at 40 to 51 instead of 64 (KNEES, three pictures). `scripts/lift.py` lifts only what is too dark, for free. Look at a near arm or hand afterwards, lotion must stay visible on it.

## Depth

The owner, 1 January 2027: "the background, there is no depth, there is a plain wall. Why is this happening?" It was us: "behind her only a plain wall" stood in the prompts, to have room for text, and the one edit afterwards keeps the room as it is. Real rooms of adverts that run for months have three distances, also when they are simple:

- **At her shoulder,** big and soft: the edge of a lampshade, a door frame, the back of a chair, a towel.
- **Two metres behind her:** what she lives with. A bed not made, a shelf, a dressing table with bottles, a kitchen counter.
- **Further back, a way out:** an open door with light from the next room, a window, stairs, the end of a hallway. This is what makes a picture deep.

How to say it: she sits **away from the wall**, in the room and not against it. Name the three distances from near to far, each with one thing. Say how bright it is: "the walls are as light as her face", "the whole room is clearly lit". **Not "a little darker than she is":** this sentence stood here, and two thirds of sixteen new women sat in a nearly black room (18 of 100, real reels 50). A phone blurs a little, not like a portrait camera. One side of the room brighter than the other. Nothing matches, nothing is arranged, no words on things, no mirror, no people.

**Text does not need a wall.** It stands on the darker part of the room, above her hair or on her top. A plain wall stays for about one of seven women, or when her face fills the picture.

## Where real creators film

152 of our 209 real people with a place to see, sorted by eye by one reader:

| Place | Real | Our last 12 women |
|---|---|---|
| Bathroom | 20% | 2 |
| Living room | 19% | 6, three of them in **the same dark room** |
| Bedroom | 18% | 4 |
| Plain wall, or too near to see | 15% | 0 |
| **Hallway, stairs, an open door behind her** | **14%** | 0 |
| **Wardrobe, shelf with bottles, make-up table** | **7%** | 0 |
| Shop, kitchen, plane, gym, car | 5% | 0 |

**No place is above 20%.** What makes theirs believable: a ceiling fan, crooked picture frames, a closet door, a curtain, a coat on a hook. Things nobody would choose for an advert. About half (47%) have something in the hand, on the face or right in front of them.

## Choosing

```
python <skill>/scripts/setting.py suggest --when evening                  a whole real setting: light, room, clothes, hair
python <skill>/scripts/look.py suggest --time evening --hair "dark blonde"      only for ideas: another place, nails, jewellery, something for her hands
python <skill>/scripts/look.py log "<video name>" stairs claw_clip        after the owner's yes
```

Clothes come from `outfit.py`. The place must fit the time of day and the product: no car for a cleanser. **The prompt itself is written by `prompts.py fill`.** `look.py suggest` prints one too, in an older form with the same light everywhere: take the place and the small things from it, not the text.

## Words for places and hair that went wrong

| Word | What came out | Write instead |
|---|---|---|
| "make-up table, dark room behind" | Black studio background | A messy bedroom |
| "soft morning light", "amused look" to the side | Stock photo with a blurred background | A real light from `setting.py`, and what she is doing |
| "phone propped on the table" | A phone in the picture | Never say where the phone stands |
| "two velcro rollers" | One giant roller | Another hair style |
| "strawberry blonde" | Orange hair | "dark blonde", "light copper brown" |

Ten women in ten new places came out right at once (26 December 2026). So when the rooms repeat, our prompts repeat, not the model.
