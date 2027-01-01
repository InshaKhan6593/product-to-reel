# The ready prompts: the pattern for a new one

**They are here to be read, not to be filled in** (owner, 1 January 2027: "to guide them, how a detailed prompt works. Not copy and paste the same thing"). Before you write the moves of a new advert, read the two that are nearest in pack and hands. `start.py` names them. What to learn from them:

| Look at | What it does |
|---|---|
| the first picture | every hand has a side of the picture, a job and a distance. Nothing is left for the model to choose |
| the edit | one picture, one change, and a list of what stays |
| the lines of a shot | one line, one job, its own time. Where the hand lands, what gives way, what stays on the skin |
| CONTINUITY | where the pack is in which second, open or shut. What lies on her skin when |
| the ends of the shots | a cut only where nothing has to go on |

**Filled in again only for a version of an advert that works** (`memory.md`, `variations.md`).

**For an advert the words come from `selling.md`:** two thirds about the product, the product within about 4 s, where to get it at the end. The moves of a prompt stay, the talk is new.

Seven after real reels the owner picked, the others after running adverts, taken apart move by move. `morning_drops` is `morning_steps` with a dropper.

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
| `read_box` | **advert,** lash serum with a fine brush, box | the box at the lens with one line on it, she reads the back, one line on the shut lid just above the lashes, tube and box |
| `what_is_left` | **advert,** lash or brow serum with a fine brush | she points at her lashes, the tube out of the glass with the toothbrush, one line on each side with a cut between, brush back in, three fingers, tube |
| `one_brow` | **advert,** brow clay, wax, soap, clear gel | one brow stands up, the other one hangs down, tin, a bit on the brush, the second brow is brushed up in one piece, a finger pushes against it, tin |
| `only_looks` | balm, roller, stick | pack huge, tip, two strokes, pack, smile, no words |

## How to fill one in again, for a version

1. Which advert works? It has a yes or numbers in `made.py list`.
2. Copy `values.json` of the advert that works into a new folder, write its name into `version_of`, and change the one thing this version is about.
   **Then one card for each idea and `different.py check`, before anything is paid** (`variations.md`). 27 December 2026: "a video call in three minutes" was made first and checked afterwards, and an older ad of ours already had "a work call in two minutes".
3. `prompts.py fill <job>/values.json` writes the first picture, the edit, the video prompt and the order for the video service, and checks them. Fix a mistake in the prompt of the library, not only in the job.
4. First picture: the woman from Krea with `FIRST_PICTURE.txt`, then **one** edit with `EDIT.txt` and the product sheet. Two pictures go to the video model: this frame and the sheet. Nothing else: no pose picture, no voice sample, no second woman.
5. **Compare before paying for the video:** the first picture beside the first picture of its original. Light, room, how near she is, skin. If one can tell which one is made, change it first.
6. After the owner has seen the video: `made.py word <id> yes|no "their words"`.

## Can anybody tell?

The aim of the owner (27 December 2026): "I am not able to distinguish what is Pinterest and what you have generated". So each finished video is shown mixed with real ones, without names and in the same size. A prompt is good when the owner cannot find ours. What was named as the give-away goes into the prompt the same day.

## Differences to the originals, on purpose

- Lines or drops and the first stroke are in one piece without a cut. In the originals there is a cut, our model loses the product there.
- `only_looks` is made with 13 seconds and cut to about 7, the model skips views under 1.5 seconds.
- Nobody's face, words or name are taken over, and no claim either ("best", "anti-aging").
