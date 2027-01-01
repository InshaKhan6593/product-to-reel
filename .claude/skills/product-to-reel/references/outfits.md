# What she wears

**Where real creators are creative** (59 settings and 50 adverts read again, 1 January 2027): not in the whole outfit, in **one small thing.** Hair clips with cherries, a blouse with little roses, blue drawings on a pyjama, a hat with ears, a cloth tied over the curls. So: one special piece that says something about her, everything else plain. Invent it for this woman: what did she make, inherit, find, or buy although she did not need it?

The owner saw it at once: "the same repeated outfit every time". It was true. Six of our last ten women wore a plain tank top, two the same white robe, none had a pattern. An outfit is half of the first impression, and the same one twice says "made by a machine".

## What real creators wear

302 people from our real videos looked at one by one, 209 with clothes to see (without doctors and brand films), 25 December 2026, labelled by eye.

| | Real | Our last ten |
|---|---|---|
| Plain tank or strap top | 16% | **60%** |
| Knit, cardigan, jumper | 14% | 0 |
| T-shirt | 10% | 20% |
| Towelling or waffle robe | 10%, a third of them in colour | 20%, always white |
| Shirt or blouse | 9% | 0 |
| Jacket, fleece, blazer | 7% | 0 |
| Pyjama shirt | 6%, three of four with a pattern | 0 |
| Fitted long sleeve, dressy top, lace camisole | 6% each | 0 |
| T-shirt with a drawing, satin robe, sweatshirt | 3 to 4% each | 0 |
| **With a pattern** (stripes, check, print, open knit) | **20%** | 0 |
| **In a real colour** | **40%** | few |

**No kind of clothes is above 16%.** That is the whole secret: not better clothes, but different ones.

What makes theirs look real: pyjamas with teddy bears, a fluffy striped robe, a faded T-shirt with a drawing, a crochet top, faux fur, a leather jacket over a blue sweater. **One thing she clearly chose herself, the rest is ordinary.** Rings, two chains, a watch, a hair tie on the wrist. Nobody matches the room or the pack.

## Choosing: five questions

1. **What time is it and what was she doing?** Before bed: pyjama, robe, old shirt. After the shower: robe, towel. Just home: blazer, shirt, knit. On the way out: denim, leather, blouse. Gym: zip jacket.
2. **What does the product need?** Neck or shoulders free for body lotion, no turtleneck. Sleeves up for cleanser. Nothing that hangs into the cream.
3. **Who is she?** Age, humour, country. Dry and funny at 48: a leopard robe. Shy at 24: a lilac cardigan. Tired mother: a sweatshirt with rolled sleeves.
4. **Can we see the pack in front of it?** A white bottle needs a dark or coloured top, a dark tube a light one. Never the colour of the pack or the wall.
5. **What did the last ones wear?** Ask the tool. No kind again within four videos, no outfit again within twelve, and a pattern when the last three had none.

```
python <skill>/scripts/outfit.py suggest --product face --time evening --age 48 --pack white,pink --room olive
python <skill>/scripts/outfit.py log "<video name>" leopard_robe "brown-and-black"        after the owner's yes
python <skill>/scripts/outfit.py worn
```

It gives four different kinds with the words for the model, hair, small things and what to watch. Take the one that fits **her**, and say in one sentence why. All 37 outfits with 113 colours: `outfits.json`. The memory is `campaigns/wardrobe.csv` in the working folder.

## Telling the picture model

- Put it into the woman's prompt from the start: "wearing [clothes], [small jewellery]". Real creators wear far more than tank tops: lace camisoles, plaid, gingham, satin robes with leopard, cardigans, lace blouses, denim, hoodies, a scarf.
- One loud thing, big and soft: "wide soft stripes", "big faded flowers". Thin stripes and small checks flicker in the video.
- **No letters, no logos, no numbers.** They come out wrong. A drawing instead.
- Say that it is worn: "washed out", "creased", "sleeves pushed up", "one button open". New satin in a tidy room looks like an advert.
- If she already has a picture: clothes are one point of the CHANGE list in the single Seedream edit, together with the product, never a second edit.
- In the video prompt name the clothes in @Image1 and again in CONTINUITY, with what must not change (which shoulder is free, how the sleeves are).

## Hair, nails and small things change too

Hair out of the face in most of them, but in many ways: claw clip, pencil, towel, bow headband, scarf, bonnet, two flat clips, braid, wet and combed back. Nails short and bare, long and red, chipped. Rings on the hand that holds the pack are seen in every close view, so choose them on purpose. Never the same hair and the same clothes together again.

**Not for us:** doctor's coats, uniforms, brand logos, underwear, bare shoulders with nothing else, anything that sells her body instead of the product.
