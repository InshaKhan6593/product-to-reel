# The take: filmed naturally, as if nobody edited it

> **This page is about filming, not about the finished video.** First we make a take that feels unedited. Then `editing.md` makes a reel of it with title, captions and zooms. The owner wants both (25 December 2026): "purely talking reels that look natural" and "the final output fully edited in a reel style".

The owner, 25 December 2026: **"I want purely talking reels that feel unedited and look natural."** It was the second time. The first: "real reels feel more natural, not that hard cuts style". For how the take feels, this page wins. How the product goes on is decided by `applying.md`, what a kind of product needs by `kinds.md`.

**When this page counts:** for prompts written new, and for how the take should feel. **The approved videos have 2 to 5 cuts and some near views, each with a reason** (made on 27 December 2026 from reels the owner picked: "insane", "Loving it"). **An advert follows `selling.md`** for what she says and when the product comes, also where this page says it more slowly.

**In one sentence:** she put her phone somewhere, pressed record, talked while she did her skin, and posted it.

## What we learned from

120 real English talking videos measured on 25 December 2026, first 20 seconds. The 30 with the fewest cuts were looked at. Eight of them have the feeling we want: a woman at home, one spot, talking while she does something. They were studied twice a second with their words. Chosen by eye, so take the numbers as a guide.

| First 20 s, middle | The eight natural ones | Eight of ours |
|---|---|---|
| Cuts | **2 to 3** | 6 |
| Longest piece without a cut | **10 s** | 5 s |
| She moves sideways inside a piece, in face widths | **0.21** | 0.12 |
| Her head nods up and down, degrees | **14** | 8 |
| Words a second | 2.4 to 3.7 | about 3.5 |
| Stops longer than 0.4 s | 0 to 3, the longest about 1 s | almost none |
| Inserted pictures of the product | 0 of 8 | |

So ours were cut twice as much and she sat too still. **Natural is not less movement. It is one long piece in which she moves.**

## The rules

1. **One spot, one phone, one view.** The same framing from the first to the last second.
2. **Few cuts, each with a reason.** Our approved adverts have 2 to 5 in 24 s, a post for an account none to two. One piece may last 8 to 10 s. A cut only leaves out something dull (closing the bottle, putting it away). After it she sits in the same place, a little differently, and goes on in the middle of the sentence.
3. **Nothing of the edit is in the prompt.** No text, no captions, no zoom, no music, no inserted close-up of a hand, a drop or a pack. Title, captions and zooms come later from `edit_reel.py`, where they are free and can be changed.
4. **We come close because she comes close.** She leans in to show her cheek and sits back. She brings the bottle to us for a second. That is all the camera variety there is, and it is enough: about two such moments in 18 s, when she has a reason to come close.
5. **She talks from the first frame to the last** and the product goes on her skin while she talks. She does not stop talking to show something. Exceptions: a voice that is laid over on purpose, always for body products (`video.md`), and lips (she is quiet for the strokes, `kinds.md`).
6. **The hands do small unplanned things** between the big ones: a strand of hair behind the ear, a clip, wiping a finger on the sleeve, a wave that is half out of the picture. A new thing every 1 to 2 s.
7. **Something is not perfect.** The bottle is tilted, a finger is in front of a small word for a moment, the top of her hair is cut off, she looks past us, she stops for half a second to look for a word.
8. **The talk has no design.** No list of selling points, no slogan, no punchline after every line. (Counting while she does it is something else: `recipes.md`, S9.) Sentences run on with so, and, because. She starts in the middle of something and just stops. **A joke is one way to talk, not the only one:** 4 of our 97 real reels end with a joke, 4 of our own first nine did. Another reader graded ten of our scripts and saw the same dry woman in all of them (`variations.md`, "Who talks").

## How real women talk

Measured on 26 December 2026, when the owner asked "did we train how to speak naturally?": 47 English creators who talk while they put something on, out of 152 talkers. Words written down by a program that leaves out "um", so do not count those.

| | Real, middle half | Our salad oil reel |
|---|---|---|
| Words in a sentence | **9 to 16, middle 12** | 6.5, it sounds like a list |
| "I", "I'm", "my" in 100 words | **3 to 9, middle 7** | 3.4 |
| "and" / "so" in 100 words | 3 to 5 / 1 to 2 | 6.8 / 3.4 |
| Words a second | 3.0 to 4.0 | |
| Stops over 0.3 s in 10 s | about 1 | |

**So:** long sentences that run on, she talks about herself, and "and" and "so" do not start every part. `python <skill>/scripts/talkcheck.py <PROMPT.md>` compares a script with these numbers. It cannot hear: only the owner can say if the voice sounds natural.

## How real women talk about the product

The owner, 26 December 2026, about the first reel that was loved (voice, video and edit): **"we talk less about the product. Our goal is to hook people and tell them about the product, and make it feel real."** That reel said the name and "only light oils", nothing else.

Measured on 31 real reels, first 30 seconds: **4 kinds of product facts** and **about half of the words** in sentences about the product. The first word for the product comes at 4 to 12 s, middle 8 s.

| Kind | In real reels | How they say it |
|---|---|---|
| When, how, with what | 80% | inside the action: "so this goes under my make-up" |
| What it is for | 74% | tied to herself today: "my skin is on the drier side, so" |
| What is in it | 64% | one ingredient, not a list |
| How it feels or looks | 58% | while we see it: "it is not a gel, it is a rich cream" |
| Price, where, size | 22% | only when it is a surprise. Prices change, ask the brand |

**So, for a post that is no advert** (in an advert the product or its problem is there from the first second, `selling.md`)**:** hook 0 to 4 s, no selling. Then **one fact for each thing her hands do**, never two facts in a row without an action. The bottle comes with the name, what is in it and what it is for. The end answers the hook. With three or four facts that takes 22 to 28 s. An ad with one fact is done in 12 to 16. Always the name and what it is for. Four kinds is what real reels have in the middle, not a number to reach: when every ad for a product brings the same four facts, they all sound alike (Queasy, five scripts, 26 December 2026). `talkcheck.py` counts them as a hint.

**It stays real because** each fact has a reason to be said now ("it runs, because there is no water in it"), and she says it about this morning, not about results. Only facts from the pack or the brand's page, never "after a week my skin". A list of facts at the end is an advert.

## How the eight do it

| | What happens | Take from it |
|---|---|---|
| **Back from dinner** | "Okay, we're back from dinner, it's time to take all of this off." Waves over her face, shows the jar 5 s while she turns it, bites her lip in the middle of the sentence. Cut: headband on. Dots on the face while she tells about her grandmother. No text at all | The moment of the day first. A tiny memory while the hands work. **Our best model** |
| **Now I'm 55** | Bottle in hand, unscrews it while she talks and never mentions it, dropper to the back of her hand, strokes the cheek. Comes so near that the cheek fills the picture for 4 s. Then the bottle beside her face while the other hand goes on patting | The hands never wait for the words. **Best for serum** |
| **My husband uses hand soap** | 10 s without a cut: brushes her eyebrows, stops in the air for the important word. Then cream, both hands over the whole face, head back for the neck | She does something else first. One joke about home |
| **I bought a new moisturiser** | Shakes the box, it goes to the lens and away, she puts clips in her hair while she explains why she bought it | Restless hands, the pack is never presented |
| **If I stopped this account** | Head lies on her hand, elbow on the table. Sits up, comes near, falls back again | Posture changes inside one piece |
| **Reply to a comment** | Phone in her hand, she walks to a brighter place and sits down, 18 s without a cut | The room moves behind her. Hard for the model |
| **Disappeared overnight** | 14 s without a cut, only hands and face | Works without anything if the first sentence is strong |
| **Skincare in my forties** | Eye patches still on, takes one off, holds the jar with both hands | Start with something already on the face |

## Writing it for the model

**First line:** "One real phone video, 25 seconds, as if she pressed record once. One spot, one phone that stands still, the same framing all the time. No zoom, no camera moves, no close-ups cut in. One small jump cut at 9.4 seconds: after it the place, the distance and the light are exactly the same, she is simply already doing the next thing."

**Shots:** one shot for each piece. A post for an account has one or two, an advert two to five. Each has a line with a time every 1.5 to 2.5 s that says what each hand does. This is what keeps a long piece alive. We had a video in which one hand pose stayed for 8 s because the lines were missing.

**Her movement, in words:** "She never sits still: her head nods and tilts with the words, her shoulders turn, twice she comes nearer and sits back." With times, inside the lines.

**A small stop:** never "..." in her words. Write it as an action: "- 4.0 to 4.6 s: she looks at the bottle and does not talk for half a second, then goes on."

**Opening a pack:** the model gets it wrong. **Start with it shut and let a cut hide the opening.** Do not start with an open bottle and the dropper in her other hand: we did that, and she screwed at a bottle that was already open (owner, 26 December 2026). Details: `video.md`, "The life of a pack".

**It works:** Niamh, 21 s, one spot, first piece 10 s, right on the first try. Her talk was wrong (a neighbour instead of skin) and one hand waited too long.

## Before the edit starts

Watch the take without thinking of the product and ask: **would I believe that she filmed this alone?** Whatever says no goes into `campaigns/lessons.md`.
