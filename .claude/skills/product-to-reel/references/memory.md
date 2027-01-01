# Every advert new: what we look at before we write

Contents: Why · The five looks · From there to the advert · What the tool stops · A version of an advert that works · The folder `made/`

## Why

A friend of the owner used this skill and got the same scripts and the same first pictures again and again. Cause, tested on 1 January 2027: finished scripts stood in the skill as examples, twelve ready prompts were filled in like forms, and two people with one product got the same answers. The owner: "It was a process that we were learning, not a hard coded thing." And about the ready prompts: they are there "to guide, how a detailed prompt works. Not copy and paste the same thing."

So nothing in this skill is a list to pick an advert from. It holds how things work. What one sees and hears is written new each time.

## The five looks

`python <skill>/scripts/start.py "<product>" --for <place> --pack "<kind of pack>" --folder campaigns/<brand>/<idea>` lays them out and writes an empty plan, `values.json`.

1. **The product.** Read its study again. No study, no advert: the hook comes out of a fact.
2. **What we made.** For this product: first pictures, first words, women, and what was said about them. The new one differs in all of them.
3. **The catalogue,** which grows with every kind of product we study (`inspiration.md`, "Too little for a product"). It says first whether enough is known about this kind. Then four openings of real reels and adverts, at least two of them without the product at the start. Two are strong ones, one is a reel that fewer people saw: otherwise the same sixteen come back for ever. Newer entries also say how the script is built (`build`). Ask of each: why does somebody stay? Take one reason that is true for this product too. Never the picture, the words or the joke. Write it into `learned_from`. **And one way to behave, from another reel** (`acting_from`): write into `acting` how this woman does it, two or three sentences (`acting.md`).
4. **The heart: one fact of this product, drawn by chance** from `## Facts to start from` in its study, and one question that may open it up. The advert grows out of this fact. **Two more facts are drawn to stand beside it** (`beside`), the others stay out: otherwise every script for this product has the same middle. Write the idea everybody would have into `obvious`: it is taken. The facts marked TAKEN may be told later in the script, never in the opening. Only a buyer says it? Then she tells it as her own habit, not as the brand's instruction. The heart cannot be seen or said at all? `--again` draws another one, twice at most, not because another one is nicer.
5. **The woman.** One with a ready picture, or sparks to write a new one from (`people.md`). Chance says where she comes from, how old she is, her home, the light and from where we see her (`scene`). Keep it: the product changes only what it needs on her.

## From there to the advert

Each step follows from the one before. Nobody begins with the picture.

1. **Script.** One woman, one reason, one question that keeps her (`selling.md`, `recipes.md`). Into `shots`, `says`.
2. **First picture.** What would one have to see to ask the same question without sound (`hooks.md`, "From the product to the first picture")? Into `first_picture` and `edit`.
3. **Moves.** What do the hands do while she says it, and does the product really go on like that (`applying.md`)? Where is the pack, what lies on her skin, in every line (`instructing.md`)? Into `shots`, `moves`.
4. **The pattern.** Read the two ready prompts that `start.py` names. They show how exact a prompt is that worked: one job for each line, the side of the picture for each hand, what stays on the skin. Is yours as exact? Then it is finished.
5. `python <skill>/scripts/prompts.py fill <folder>/values.json` puts the plan together with the fixed sentences this video model needs (`prompts/common.json`), and checks it.

## What the tool stops

`made.py check`, called by `fill`. Nothing is written as long as there is a STOP, so nothing is paid for.

| It compares | STOP when |
|---|---|
| the words | 30 % stand in an earlier script, the first sentence is nearly the same, or 20 % come from an example in this skill |
| the first picture | it is described nearly like an earlier one, or like the one of a ready prompt |
| real reels | three pieces of five words stand in one of them, or opening and acting come from the same one |
| the moves | nearly half is written like in an earlier advert or a ready prompt. `acting` is empty |
| the idea | `obvious` or `learned_from` is empty, the question was used for this product, or the opening is one of the TAKEN ones |
| the woman | she was in an advert for this product, speaks for another brand, or her face is described like somebody else's. Hard words for a face (`people.md`) |
| the room | her photo is dark and one of the last four was dark too. It is measured, not believed |

Clothes and room like one of the last four: LOOK, you decide. **It compares words, not ideas.** So at the end say both adverts in one sentence each: would a viewer think "I have seen this one"?

## A version of an advert that works

The owner: first completely different adverts. Only when one works, more of it. So a version needs a yes (`made.py word <id> yes "..."`) or numbers. Then write its name into `version_of`, keep why it works, change one thing (`variations.md`). Only here a ready prompt is filled in again.

## The folder `made/`

In the working folder, one folder for each video: `card.json` (product, first picture, words, moves, woman, clothes, room, what was said), `hook.jpg`, `strip.jpg`, `face.jpg`. It fills itself: `start`, `fill` and `check` look for new jobs, pictures and films. `made.py list --product "..."` shows it in short, `made.py page` writes `made/INDEX.html` for the user to open. After they have seen a video: `made.py word <id> yes|no "their words"`. A plan nobody makes: `made.py drop <id>`.
