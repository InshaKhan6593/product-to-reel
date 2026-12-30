# The library of ready prompts

**For an advert the words come from `selling.md`:** two thirds about the product, the product within 3 s, where to get it at the end. The moves of a prompt stay, the talk is new.

Seven real reels the owner picked, and four written after running adverts, taken apart move by move and written as prompts with open slots. `morning_drops` is `morning_steps` with a dropper. **The moves, the seconds and the order stay. The woman, the product, the words, the clothes and the room are swapped.** That is how a new video or a variation is made without starting again.

| Prompt | Good for | The moves in short |
|---|---|---|
| `one_cheek` | white, tinted or thick things that disappear | the other product fails on one cheek, ours goes away on the other one |
| `tells_a_story` | **not for adverts** (`selling.md`), only for a person's own account: anything out of a jar | she tells something that happened to her, the hands do the routine |
| `quiet_sun` | sunscreen, cream | one sentence, lines on her face, 14 s of rubbing in hard sun, near views, tube |
| `tells_us_off` | thick things that stand up | cream slides down the open tube at the lens, she scolds us, rubs, good night |
| `says_sorry` | serum with a dropper, an order to follow | she told it wrong, one hand rubs while the other holds the bottle |
| `morning_steps` | patches, masks | pack, inside, one piece, one side, other side, ready, her voice laid over |
| `morning_drops` | serum or oil with a dropper | reads the bottle, pulls out the dropper, a drop at the lens, one side, both sides, bottle, her voice laid over |
| `cold_ball` | **advert,** eye serum with a metal ball | the ball touches her cheek and she flinches, ball at the lens, rolls under both eyes, both ring fingers pat, shut bottle |
| `read_box` | **advert,** lash serum with a fine brush, box | the box at the lens with one line on it, she reads the back, one line at the roots of the lashes, tube and box |
| `what_is_left` | **advert,** lash or brow serum with a fine brush | she points at her short lashes, the tube out of the glass with the toothbrush, one line on each side with a cut between, brush back in, three fingers, tube |
| `one_brow` | **advert,** brow clay, wax, soap, clear gel | one brow stands up, the other one hangs down, tin, a bit on the brush, the second brow is brushed up in one piece, a finger pushes against it, tin |
| `only_looks` | balm, roller, stick | pack huge, tip, two strokes, pack, smile, no words |

## How to use it

1. `prompts.py list`, choose by what we can **see** with the product. `prompts.py slots <prompt>` shows what is needed.
2. Copy `<skill>/prompts/examples/<prompt>.json` into the new job as `values.json` and change it. These are filled in completely, for products we invented. **New product:** the pack, the label, the texture and every sentence with a fact in it, from the facts of this product only. **New variation of the same product:** another prompt first, then another reason and another woman (`variations.md`). Only other words is not a variation.
   **Then one card for each idea and `different.py check`, before anything is paid** (`variations.md`). 27 December 2026: "a video call in three minutes" was made first and checked afterwards, and an older ad of ours already had "a work call in two minutes".
3. `prompts.py fill <job>/values.json` writes the first picture, the edit and the video prompt, and checks them. It adds **one spare second** at the end (`video.md`, Numbers): a prompt with `length: 24` is made and paid with 25 s, the number stands in the first line of the video prompt. Fix a mistake in the prompt of the library, not only in the job.
4. First picture: the woman from Krea with `FIRST_PICTURE.txt`, then **one** edit with `EDIT.txt` and the product sheet. Two pictures go to the video model: this frame and the sheet. Nothing else: no pose picture, no voice sample, no second woman.
5. **Compare before paying for the video:** the first picture beside the first picture of its original. Light, room, how near she is, skin. If one can tell which one is made, change it first.
6. After the owner has seen the video: `prompts.py proven <prompt> yes|no "their words"`. **A "proven" prompt is always the first choice.** No proven one fits? A `draft` may be used, but the user hears it together with the price: "this one is new, nobody has judged it yet". (27 December 2026: the prompts for adverts are drafts, the owner has seen their videos and not said yes or no. Since 29 December `one_brow` is proven.)

## Can anybody tell?

The aim of the owner (27 December 2026): "I am not able to distinguish what is Pinterest and what you have generated". So each finished video is shown mixed with real ones, without names and in the same size. A prompt is good when the owner cannot find ours. What was named as the give-away goes into the prompt the same day.

## Differences to the originals, on purpose

- Lines or drops and the first stroke are in one piece without a cut. In the originals there is a cut, our model loses the product there.
- `only_looks` is made with 13 seconds and cut to about 7, the model skips views under 1.5 seconds.
- Nobody's face, words or name are taken over, and no claim either ("best", "anti-aging").
