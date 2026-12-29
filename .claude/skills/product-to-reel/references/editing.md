# Editing the take into a finished reel

Contents: Adverts that run for months · Why and when to zoom · Why and when which text · What the most watched reels do with text (26 December 2026) · Ten styles · Doing it · What stays forbidden

The owner, 25 December 2026: **"the final video edited properly, in a reel style"** and **"learn why we need a zoom, when to have a zoom, when to have those kind of captions".** So there are two jobs, and they do not mix:

1. **The take is natural.** One spot, she just talks, few or no cuts (`unedited.md`).
2. **The edit makes a reel of it.** Title, captions, a few special words, a few zooms. **Every one of them has a reason. No reason, leave it out.**

Learned from 120 real talking reels: 113 looked at for their text, 634 cuts compared picture by picture for zooms, 69 zooms read one by one with the words before and after. Reasons judged by eye by one reader, so take the shares as a guide.

**Plain white text, no yellow.** The owner, 26 December 2026, about a yellow title: "this yellow editing looks fake". So `native`, our standard, and when the client wants a design: `big_sister`, `one_word`, `two_fonts` or `quiet_serif`, always with the accent white (`--accent "#ffffff"`), also where a table below speaks of yellow. `colour_key`, `candy`, `glow` and `white_box` only when the client asks for colour.

**The end.** Never cut right after the last word, that looks broken off (owner, Bethan's reel). Let her finish the movement: hands down, a look at us, about one second. When she does not say the name, or says it early, the name stands there now.

## Adverts that run for months (27 December 2026), the style `native`

**Approved, this is the standard.** The owner about five reels edited like this: "Loving it".

The owner: "edit them how ads that perform get edited". How well an advert sells is not public. What can be seen is **how long it runs**, and nobody pays for months for an advert that loses money. So 17 skincare video adverts from Great Britain and the US that had run for 100 to 689 days were looked at, picture by picture for the first 13 seconds and the last 3 (`analysis/ads/board_1.jpg`, `board_2.jpg`). One reader, a small number, one of them looks made with AI, so take it as a guide.

| Seen | How many | What we do |
|---|---|---|
| Text in the very first picture | 15 of 17 | Title from 0.0 s, always |
| The title stays long | 8 of 13 titles stay 5 s or more, some the whole time | `--title-to`, until the first big change of picture, 7 to 12 s. Not 2.6 to 4.6 s any more |
| It looks typed in the app: white, thin dark edge, small, no design | most of them | `--style native`. Title about 5.5% of the width, captions smaller |
| Small captions or lines of text run all the time | 12 of 17 | captions on. Nobody speaks? Then short lines say what we see: "it goes on white" |
| Few cuts | 11 of 17 have 0 to 3 cuts in the first 10 s, in the middle one every 3 s | the cuts of the take plus 2 to 5 closer views |
| The product in the last 3 s | 11 of 17 | she holds it, the name stands there as text. Still no end card |
| An offer or "shop now" at the end | 6 of 17 | only when the client gives us a real offer |

**The title names the topic or asks a question, it never says her first sentence again:** "This isn't foundation!", "people are bleaching their WHAT?!", "You should NOT be paying $185 for a vitamin C serum". Ours: "why the postman won't look at me", "serum: dry skin or damp skin?".

**Not taken over from them:** made-up comments, before and after pictures, "today only", doctors, medical promises.

**Captions stay at one height.** When a closer view would push them onto her face, make the closer view smaller or leave it out, do not let them jump to the top. In a take that is very near itself: `"hold": true` in `edit.json`. She holds the pack in front of her chest while the title stands? Then title at .10 and captions right below it at .17 (`title_cap_y`), never on the label. Write "sun cream" and "vitamin C" as one word in `words.json`, or the line breaks in the middle.

## Why and when to zoom

A zoom tells the viewer "listen now" or "look here". Real creators do not zoom slowly. **They step nearer in one picture and step back later.** There are only three reasons.

| Reason | Share | When exactly | How much | Example from real reels |
|---|---|---|---|---|
| **new** | 38% | A new point starts. **After a full sentence (88%),** on its first word | small, 1.12 | "First of all, ...", "Step 2", "The thing is, ...", "Now I'm going to ..." |
| **strong** | 30% | The strong word comes. **Always in the middle of the sentence,** just before that word | 1.15 to 1.2 | "it could be / **hollowness**", "but / **doesn't really do** something else" |
| **strong, three small steps** | part of it | A phrase that builds up: one small step on each word | 1.1, 1.2, 1.3 | "you could pry those / out of my cold / **dead hands**" |
| **show** | 32% | She touches or shows skin, or the cream. Mostly in the middle of the sentence (77%) | 1.25 to 1.3 | "glide it / **to your ear**", "tackle the / **fine lines**" |
| **back** | | With the next sentence (66%), or with a cut of the take | to 1.0 | |

**How long:** the strong word and the look at the skin about 1 s, a new point about 1.3 s, then the next change. Ours may stay until the sentence ends.
**How many:** steps of 12% and more: 2 in 20 s in the middle, half of the reels have 0 to 5. **Ours: 3 to 5 in 18 s,** because the take itself has hardly any cuts.
**Never:** a zoom because "it is time for one", during a joke's last word, while a name on the pack is being read, two reasons at once, anything under half a second.

**Deciding, sentence by sentence:** Does a new point begin here? → *new*. Which one word would she say louder? → *strong*. Is her hand on the skin or the cream in the picture? → *show*. Nothing of it → stay.

## Why and when which text

| Text | Real reels | Why | When | When not |
|---|---|---|---|---|
| **Title** | 72% | Without sound people decide in one second. It says **what this is about and for whom** | From the first picture. In adverts 7 to 12 s (part above), in other reels 2.6 to 4.6 s | When her first sentence needs no help and the picture is odd already |
| **Running captions, small** | 61% | Many watch without sound, and an accent is easier to follow | When she talks fast or explains | While the title stands in the same place |
| **One word at a time** | 9% | The eyes stay on her face, nobody reads ahead of the joke | A fast opinion, one long take, nothing to read on a pack | Long explanations, names and numbers |
| **A special word, big or in another letter** | 13% | It is the word people should remember | One every 3 to 5 s at most | On and, the, is. If many are special, none is |
| **No text at all** | 10% | We look at her skin or her hands | She shows something and is silent, the last second | |

**Which words may be special.** In real reels it is always one of five:

| Reason | Examples |
|---|---|
| **verdict** | "wrong", "lies", "is normal", "overhyped" |
| **name** | the brand or the ingredient, once. **Not when the label is in the picture and can be read** |
| **problem** | "dry face", "dark circles", "perfume" |
| **number** | "20%", "step 1", "3 drops" |
| **how** | "gently glide", "press, don't rub" |

**The title says the topic, she tells the story.** Never the same words twice. Real: title "Things I swear by at 47", and she says "Do you notice what I have on my face?" The first line is small or short, the last word is the point.

**Where:** title above her hair if there is room, if not on her clothes. Captions always at the same height on her clothes. **Never on her face, and never on the label:** when she holds the pack up, the text goes below it.

## What the most watched reels do with text (26 December 2026)

The owner: "the captioning seems too simple". So the captions of ten reels with 0.8 to 8 million views were read picture by picture. What they do and we did not:

1. **Title and captions at the same time.** The big title stands, the small words run above it. Ours waited for each other.
2. **Real size difference.** The title is three to four times bigger than the captions and fills 80% of the width, in two or three lines close together.
3. **The title builds itself,** line after line, in 0.5 to 0.8 s, while she says the first words.
4. **Colour has a meaning.** Yellow: who or what it is about. Green: what to do. Red: the problem. Blue: things and numbers. All other words white with a thick black edge.
5. **A second title** after about 3 s says what we get: "broke girly and crusty skin, not me!" becomes "3 drugstore skincare under $20". `--title2 "words she says=line|line"`
6. **Two kinds of letters in one title,** one line in the colour of the pack.
7. **The name comes as its own label** when the pack comes in.
8. Then calm: small white captions for 5 to 8 s, until the next important word. Not everything is loud.

## Ten styles

**`native` first, for every advert** (part "Adverts that run for months"). The others when the client wants a design. The four from the most watched reels:

| Style | Looks like | Choose it for | Real model |
|---|---|---|---|
| `stack` | Very big cream serif lines from the left, last line in the pack colour, writes itself, captions run above it | A hook question, any age, magazine look | "Pore Korean Skincare", 2.3M |
| `candy` | Fat slanted serif in the pack colour with a deep edge, writes itself | Playful, a warning with a smile, pink packs | "Fake K-Beauty Trends", 0.8M |
| `colour_key` | Round bold letters with a thick black edge, the colour says the meaning, words jump in | How to, facts, steps, the clearest one without sound | 8.2M |
| `glow` | One word at a time, narrow serif with a glow in the pack colour | One product, soft, pretty light | "Best Indian Cleansing Balm", 1.1M |

**The six quieter ones:**

See all ten on your own take: `edit_reel.py try` makes one picture of them. Older examples, only in the project of the owner: `examples/edit_ten_styles.jpg`.

| Style | Looks like | Choose it for | Real models |
|---|---|---|---|
| `quiet_serif` | Tall thin letters like a magazine, tiny captions in two lines, special word in a soft slanted serif | Women of 35 and more, serum, calm voice, a brand that wants to look good | "Things I swear by at 47", "The reason my skin looks smoother" |
| `big_sister` | Round bold white title with three dots, special word in the accent colour | Young, advice, a list, a friendly warning | "Things your mom should've taught you..." |
| `one_word` | One word at a time, the important one in a yellow slanted serif | A fast opinion, a rant | the towel and jar reel |
| `two_fonts` | Small slanted line, then CAPITALS, last line in colour. Special words jump in big | A hook with a twist, humour, attitude | "how to actually REMOVE YOUR MAKEUP" |
| `white_box` | Black on a white box, captions in capitals with a box in the brand colour on the word she says | Facts, the right order, how to | "You're layering wrong" |
| `handwritten` | Handwriting that is written line by line, hardly any captions | Evening, slow, beautiful light | "my summer morning skincare" |

**Choosing:** first her age and mood, then the product, then what the last videos had. Not the same style twice in a row. The accent colour comes from the pack or from her clothes, never a third colour.

## Doing it

1. `takewords.py` writes `words.json`, with our own commas. Read it: the breaks of the captions come from the commas.
2. Write the edit as a small table first, in `PROMPT.md` under "Edit": time, words, what happens, **why**.
3. See it in all ten styles: `python <skill>/scripts/edit_reel.py try <folder> --title "..." --word "problem:perfume"` makes `styles.jpg`.
4. Plan and make. You say the words, the tool finds the times, sizes and places:

```
python <skill>/scripts/edit_reel.py plan <folder> --style two_fonts --accent "#ffffff" \
    --title "face cream things|I FIND SO|OVERHYPED" \
    --new "First one is" --new "And I do love" --strong "so bad on a dry face" --ladder --new "For a face cream" \
    --word "problem:perfume" --word "verdict:any plain one" --pack 18.8-22
python <skill>/scripts/edit_reel.py make <folder>/edit.json
```

5. Look at the board, then at every change of picture large. Text on a face, a label or a hand with cream? A word that breaks badly? Correct `edit.json` by hand (`caption_y`, `title_y`, times) and make it again. It is free.
6. Watch it once without sound. Do we know after one second what it is about?

## What stays forbidden

- **Still product pictures in the middle.** "They look bad" (owner). Real reels do it, ours do not. The product is seen in her hand.
- Anything done to the voice: no cutting pauses, no speeding up, no volume, no sounds mixed in. Music is added in Instagram.
- A made-up comment or question from a follower, before and after pictures, an end card, a logo at the end.
- Emojis from this computer: they look like Windows. If the client wants some, add them in Instagram.
