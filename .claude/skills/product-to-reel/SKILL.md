---
name: product-to-reel
description: Makes talking UGC skincare and beauty reels for a brand or product, where a realistic AI woman talks to the camera while she puts the product on, in one natural take like a real person who filmed herself, which is then edited into a finished reel. With body products her own voice is laid over the picture. Knows the whole process, from reading the product and choosing a style from a library of real reels to the woman, the outfit, the script, the video, the reel edit with title, captions and zooms, and learning from feedback. Use it whenever someone gives a product link, product photos or a brand name, also without another word, or asks for an ad, a reel, a UGC or marketing video, a script, hooks, ad ideas or styles, asks what she should wear or says the outfits repeat, asks for editing, captions, titles, zooms or a reel style, wants to learn from new real videos or Pinterest, or says a video looks ordinary, boring, fake, too edited or bad, even if they do not name this skill.
---

# Product in, talking reel out

## What we make

**She talks to us while she puts the product on. The take is natural, the finished video is edited like a real reel.** The goal in the owner's words: "hook people, tell them about the product, and make it feel real".

| Ask | Answer | Then this counts |
|---|---|---|
| **What is it for?** | It promotes a brand. That is an **advert**, also when nobody said so | `references/selling.md`: two thirds of the words about the product, the product within about 4 s, at the end its name and where to get it |
| | A post for the account of a person, nobody sells anything | stories and jokes are fine, the end belongs to her (`references/recipes.md`, "How it ends") |
| **How is it built?** | **Written new for this product,** she talks (nearly always) | 2 to 5 views when each has a reason, no view under 1.5 s, never a cut between the product and the first stroke (`references/camera.md`) |
| | **A version** of an advert that works, and only then | its moves and cuts stay, one thing changes (`references/variations.md`) |
| | **Body product:** her lips stay shut, her own voice is laid over, from the same take (`references/video.md`) | she puts it on in front of the camera, a few views of it, no extra shots of only the pack or a leg (`references/broll.md`). The part we have tried least |

## They give a product, you do the rest

A link or a photo is a whole order. **Do not ask which hook, which woman, which room, which script or how to prompt.** Decide it with the pages below and say in a sentence why. Ask only:

1. **What only the brand knows:** a photo of the open pack or of what comes out, a claim that stands nowhere. Ask once, and go on with everything that does not need it.
2. **Before money.** First message: the idea in plain words (what we see first, what she says, how it ends), the woman, the highest price for everything. After the yes: the picture.
3. **Before the video:** show the first picture, all her words and the price of today. After the yes, send it once. Did they order the whole job ("I don't want to guide you")? Then the yes from 2 is enough.

**Prices change: look them up at the service before you name them.** Last known ones, to plan with: `references/video.md`, "Numbers". Write to the owner in short, simple English. They are not a programmer.

## The way

Everything for one product lives in `campaigns/<brand>/`, each advert in `campaigns/<brand>/<idea>/`. Go on at the first missing file, so nothing is paid for twice. Steps 1, 3 and 7 to 9 are free, step 2 costs something only when too little is known, step 4 only without fitting photos.

Copy this list and tick it off, so that no check is skipped:

```
- [ ] 1 Product read, every claim has its source
- [ ] 2 Enough known about this kind of product, or studied now
- [ ] 3 Plan written new, `fill` says A NEW ADVERT and READY TO SHOW
- [ ]   Idea, woman and highest price shown, YES
- [ ] 4 Product sheet, every letter right
- [ ] 5 First picture looked at large: face, both hands, product
- [ ]   First picture, words and price of today shown, YES
- [ ] 6 Video sent once and downloaded
- [ ] 7 Every frame, hands and words checked
- [ ] 8 Edited, voice untouched
- [ ] 9 Handed over, their words saved, catalogue and lessons have what is new
```

Run the scripts, do not read them. Each one explains itself with `--help`.

**Pages for every advert:** `hooks.md` from "From the product to the first picture" on, `selling.md`, `instructing.md`, in `applying.md` the seven rules and the one method for this product, `acting.md`. `research.md` and `kinds.md` once for a product. All others only when a step or a STOP sends you there.

### 1. Read the product -> `product.md`

`references/research.md`. In one sentence: what does it really do, what can it not do? Every word on the pack, size, how it opens, what comes out, how it is used, what is odd about it, what people ask and complain about. **Every claim gets a line:** where it is written, yes or no. A reason is a claim too: "it is green" may be on the pack while "green cancels out red" is not. Look for the open pack in every photo. **At the end of `product.md` stands `## Facts to start from`:** at least eight lines, one fact, habit or sentence of a buyer each, and before them the two or three everybody would take first, marked `TAKEN:`. Known already? `start.py` finds the study, read it again. Nothing from a client, or practising? Invent one with a name that a web search does not find, say so in `product.md`, and never post it as an advert.

### 2. Is enough known about this kind of product? -> the catalogue grows

`python <skill>/scripts/gap.py count "<product>" --for <place> --pack "<pack>"`. **TOO LITTLE? Then first find real reels:** `references/inspiration.md`, "Too little for a product". Search words, price, yes, boards, look, and what one learns goes into the catalogue. This is paid once for a kind of product. Enough? Watch five running adverts all the same (`references/research.md`), and put in what is new.

### 3. Look, then write it new -> `values.json`

`python <skill>/scripts/start.py "<product>" --for <place> --pack "<pack>" --folder campaigns/<brand>/<idea>` lays out the product, everything we made, real openings, one real way to behave from another reel, a woman, and **the heart: one fact that chance has drawn. The advert grows out of it, also when you like another one better.** Two people with the same product wrote the same advert as long as they were free to choose: both took the best story. Then it writes the empty plan. Fill it in this order, each step follows from the one before (`references/memory.md`):

1. **Script:** out of the heart. One woman, one reason, one question that keeps her (`references/selling.md`, `references/recipes.md`). Read it aloud. `share.py` counts how much is about the product.
2. **First picture:** what must one see to ask the same question without sound? The product may come later (`references/hooks.md`).
3. **Moves and acting:** `references/applying.md`, `references/instructing.md`, `references/acting.md`. Ways to use the hands, second by second: `references/styles.md`. From one view to the next: `references/transitions.md`.
4. **Woman, clothes, room:** cast for the product (`references/people.md`), clothes we did not have lately (`references/outfits.md`, `outfit.py suggest`), a room with depth (`references/rooms.md`).

Then `python <skill>/scripts/prompts.py fill <folder>/values.json`. It stops everything that is too near to an earlier advert, to an example in this skill or to the words of a real reel, and writes the finished prompts. **It says STOP? Change the plan and run it again until it says READY TO SHOW.** Never go around it. Several adverts: another reason, question, woman, room and temper for each, and `different.py check`.

### 4. Product sheet -> `sheet.jpg`

`sheet.py` cuts it out of the client's photos: free and every letter right. No fitting photos: `prompts/sheet.txt` (paid).

### 5. The woman and the first picture -> `hook.png`

Always two steps: her plain photo, then **one** edit of it with the pose, the clothes and the product, if it is there already. Is there a fitting woman with a ready picture (`women/women.json`)? Take her, then only the edit is made. How to prompt both: below. Look at it large, beside her first photo, and run `hookpose.py`. Something is wrong: say what, and which line caused it, before a new one is paid for.

### 6. The video -> `take.mp4`

Open the finished first picture and make the text fit it. `preflight.py` and `talkcheck.py`, then the yes. `fill` has written the whole order into `VIDEO_JOB.json`: upload the two pictures, put in their links, first picture first, ask for the price with exactly this order, send it **once** and change nothing in it. Write the number of the job into the folder, wait, download it in the same turn. Missing? Look into the request history before paying again. The model says no (`content_policy_violation`)? Do not send it again unchanged, tell the user.

### 7. Check

- **Every frame:** `allframes.py take.mp4 0 <length> board 16 6`. Look at all boards, enlarge what looks odd.
- **Her hands:** `handlog.py <folder>`, fill in `hands.md`, one line for each second: what does each hand do, is the pack open, would a real person do this? The edit does not start before.
- **Her words:** `takewords.py <folder> "Brand Name"`. MISSING: a line was skipped. STOP: the brand name sounds wrong, then this sentence does not go out.

Say what is wrong, at which second, and which line of the prompt probably caused it. The client decides: fine, or a new one with the price first. The sound is only checked when the owner has heard it.

### 8. Edit it like an advert -> `final.mp4`

`references/editing.md`: style `native`, as in adverts that have run for months. `edit_reel.py plan <folder> --style native --title "..." --title-to 8 --title2 "her last words=NAME what it is"`, then `make`. A reason for every zoom and every text. The voice is never touched. They always get the edited video, never the raw take.

### 9. Hand it over and remember it

The video under 30 MB, what is not perfect, and the question how it sounds. Then, the same day:

- `made.py word <id> yes|no "their words"`, and `made.py page` shows them everything we made.
- Their words into `campaigns/lessons.md`, newest first, with what follows from them.
- What we learned from real reels on the way: `gap.py add`.

## How to prompt the three things

`fill` writes the prompts out of your plan. This is what makes them good, and the page with everything.

**The woman** (`references/people.md`, `references/rooms.md`). Krea 3, `krea/v3/text-to-image`, 768x1344, `reasoning_level` medium, png, a seed. Text: `FIRST_PICTURE.txt`, the line NOT goes into `negative_prompt`.
- **First cast her:** what does the product need on her, and does a phone see it at once? For lashes a pretty woman who has lovely ones herself.
- Near, calm, head and shoulders, "one single frame". Posing, acting and lists of wrinkles make her look like AI.
- Her age is a number and nothing else: no "young", "old" or "teenager" anywhere, also not in the negative prompt. Without make-up she comes out about three years older.
- Her face in soft words, her skin in few words: even, healthy, fresh. Hard bone words make a witch.
- One plain piece of clothing, or one special piece and the rest quiet. Two things near her, one further back. **Another home, light and view each time:** `start.py` deals them (`scene`), say in words how bright the room is. Never "a little darker than she is", it comes out nearly black.

**The first picture** (`references/hooks.md`). One single edit of her photo, Seedream 5.5, `bytedance/seedream/v5.5/edit`, `image_size` 768 x 1344, png. Her photo first, the sheet second, only when the product is in the picture. Text: `EDIT.txt`.
- First the list of what stays, then only what changes: pose, clothes, product and its trace.
- Every hand with its side of the picture and its job, **also the one that is not seen**, or a second arm comes in.
- How big the pack is against her face, what lies on her skin and where there is nothing. Her face calm.
- No chain of edits. Every edit paints her face again.

**The video** (`references/instructing.md`, `references/video.md`). HappyWan, `alibaba/happy-wan/reference-to-video`, 720p, 9:16, whole seconds. Everything of it stands in `VIDEO_JOB.json`, the model itself in `prompts/video_model.json`. Two pictures in this order: first picture, sheet. Only a woman who was in a reel before also gets her own untouched voice sample as @Audio1. Text: the block in `PROMPT.md`.
- One job for each line, with its seconds: which hand, where the pack is, open or shut, what lies on her skin now. Where the text leaves a gap, the model invents.
- **In every shot stands that she says it on camera, above all while her hands put the product on,** or that her voice is laid over. Said only once at the top, her lips stay shut. Everything small she wears and what the pack is made of stands in the text too, not only in the picture.
- The body starts before the word. Product, fingers and three strokes in one piece, never a cut in between.
- 3.1 to 3.7 words a second. The shot with the brand name 2.7 to 3.2, never "slowly". One spare second at the end.
- Her own way to behave, in two or three sentences. Without it every woman moves like the last one.

**The pattern:** `start.py` names two ready prompts (`references/prompt_library.md`). They show how exact a prompt is that worked. Read them, never fill them in for a new advert.

## What grows, and what we remember

| What | Where | It gets in | It is used |
|---|---|---|---|
| **Inspiration:** real openings, how they behave, how the script is built | `references/catalogue.jsonl` | `gap.py add`: every real reel or advert somebody studied | `start.py` deals openings of this kind of product, and the acting from another reel |
| Their words, only as marks nobody can read | `references/their_words.json` | by itself, with `gap.py add` | `fill` stops a script that says the same |
| **What we made:** first picture, words, moves, acting, woman, clothes, room | `made/` in the working folder | by itself, with `start`, `fill` and `check` | the next advert has to differ in all of it |
| What they said about it, and numbers | `made/<id>/card.json` | `made.py word` | only what works may get versions |
| Women with a ready picture | `women/` in the working folder | when the owner says yes to her | `start.py` offers her |
| What they said, in their words | `campaigns/lessons.md` in the working folder | the same day | read it before a job |
| Problems everybody has, and what solves them | `references/lessons.md` | when a new kind of problem is understood | read it before a job |

We learn **how** they do it: the kind of opening, the acting, the pace, how a script is built. Never a sentence, a face, a voice or a whole scene. Only real people, never AI videos.

## When pages disagree

The **take** has to be believable: one phone, as if she filmed herself (`references/unedited.md`). The **edit** has to be watchable (`references/editing.md`). Text or zooms in the take can never be corrected later, in the edit they are free.

The pages hold what real reels do, what our videos got wrong, and why. They are experience and not a form. This order counts: 1. the rules nobody can switch off, and what is true about the product, 2. the client's order and the character of the account, 3. the page for this step or this kind of product (`references/kinds.md`), 4. the general pages. An example never wins against a rule.

A good idea has these, and this is why:

| It has | Because |
|---|---|
| a reason to keep watching that comes from what we can **see** with this product (`references/recipes.md`) | facts alone were among the least liked in our real reels |
| a first picture that asks a question without sound (`references/hooks.md`, `references/starts.md`) | most people see it before they hear it |
| the product on her skin, from her own hands | holding a pack is what adverts do. The owner calls it "so ordinary" |
| hands that go on while she talks | in real reels the hands never wait for the words |
| one reason carried from the first sentence to the last, other facts only when the hand is just doing them | a list of facts sounds read out, and it makes all ads for one product alike |
| the product's name and what it is for, once | otherwise nobody knows what they saw |
| very little product, on every place that is rubbed later | people see at once when the amount is wrong, and the video model fills in what is missing (`references/applying.md`) |
| an end that fits its job | an advert: the name and where to get it, said like a person, no slogan (10 of 22 running adverts ask at the end). A post for an account: the end belongs to her, those were liked more than "buy it" (`references/recipes.md`, "How it ends") |
| the pace of its recipe | what changes is cut fast, what is told is calm. The video model managed up to 5 cuts in 24 s, no view shorter than 1.5 s. Closer views come from the edit |

What the owner loved most: a serum that runs, both hands busy, one long run of talk, each stroke with its time ("it sounds very real, I loved the video and the editing"), and one brow done beside one that is not ("this was amazing"). What they did not want: a woman who only holds a bottle, a plate with fruit and no woman, comedy faces, a take full of captions and jumps.

**Only a part is ordered?** Hooks: steps 1 to 3, then stop. Scripts: the same. A finished take that needs an edit: steps 7 and 8. A part of a video made new: `references/video.md`, "Making one part new". Another model at hand? Let it grade the scripts blind first (`references/grading.md`). **Something changed** (formula, pack, script)? Everything made after it is checked again.

## First time in a folder

`<skill>` is the folder of this file. Work in the user's own folder, never inside the skill. What one learns on the way stays in the working folder too (`campaigns/_research/`, `campaigns/lessons.md`), so the next version of the skill can be loaded without a conflict. Only in the folder where the skill itself is looked after (it has `client/`) the scripts write into the skill.

1. `python <skill>/scripts/setup_check.py` says what is missing and how to get it.
2. Needed connection: **fal** (women, picture edits, videos), signed in through the browser, no key. For new inspiration: an **Apify** key as `APIFY_TOKEN` in `.env`. Everybody uses their own accounts and keys. Keys live in `.env` of the working folder, never in the skill, never in the chat.
3. Read `references/lessons.md`, then one ready prompt in `prompts/`. Then you know how exact good is here.

## The two other skills

This skill makes one reel from start to end. Two more lie beside it, if they were installed too:

- **`direct-reel-campaign`**: the plan above it. Many reels at once, several accounts, different ideas and controlled variants. It decides *which* reels, then each one is made with this skill.
- **`edit-brand-reels`**: a documented edit for a brand that wants evidence and approvals, or word-timed marker captions on footage that is already there.

Order for a big job: campaign plan, then every reel with this skill, then the documented edit only if the brand asks for it. Where they disagree, this skill wins.

## Rules nobody can switch off

Adults only. UK, US and European people, no South Asian characters. No real person's face. She never says that she used it for a time or that it healed something. **The picture may not claim it either:** the product does on her skin only what it really does, and no cut makes it look better. No fake reviews. The real label, never mirrored. State the price before paying, a yes before every video. Never post anything yourself.
