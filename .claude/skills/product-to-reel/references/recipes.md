# Recipes: why people keep watching, and how to decide for a new product

Open this page before any idea, with or without a reference reel. It does not tell you what to make. It shows how real reels are built and why they hold us, so that you can decide for the product in front of you.

**Contents:** How to decide · The data · What people reacted to · How it ends · What to keep, what to change · Somebody gives you a reel · The recipes · Seen, but not for us · What makes it look made by a machine

## How to decide

Think in this order. Each answer depends on the one before, so the same recipe looks different for every product.

1. **Which category and kind is it, whatever it is called?** `python <skill>/scripts/reels.py find "<its name>"` says its category, where it goes, its job, and which reels help. It says "I do not know"? Then look at the product and tell it in the data's own words (`--where`, `--job`, `--out`). Too thin? Say so to the user, and watch running ads of this kind first (`research.md`).
2. **What can we SEE with this product?** Something runs, melts, stretches, dries, shines, changes colour, sticks, comes off. Or nothing at all. This decides more than anything else, because a reel is watched, and mostly without sound at first.
3. **What does the buyer say or doubt** before she buys? From the study, in her words.
4. **Which reason to keep watching fits both?** Read the recipes below. Usually two or three are possible. Look up reels with this reason (`reels.py find --why ...`) and see how differently they solve it.
5. **What is her first picture?** It shows the question of the recipe before she says a word. A hidden eye asks "what is under there?". A dirty pad asks "what happened?".
6. **What do her hands do the whole time?** One job that belongs to the product and never waits for the words. The reels from step 1 show the real moves for this pack and this place.
7. **When does the product come, and how?** Early when it is the thing that changes. Late when she first talks about something else.
8. **What did our last ads do?** `different.py map` shows it. Not the same reason to watch, first picture or hand job again. Our first nine ads used only four reasons (something changes, facts, help, less is enough), and five of them began with something green or wet on her face. None used what people liked most: kind truths, stories, lists. That is a likely reason why they felt alike, although the women and rooms were different.

Then say it in one sentence: "**We stay because** ..., **we see** ..., **and it can only be this product because** ...". If another product fits into the sentence just as well, the idea is still too general.

## The data

`reels.jsonl` has 247 real reels with 502 products in them (30 December 2026, `reels.py check` counts them), one reel per line, all in the same form. `running_ads.jsonl` has 41 adverts with the same answers. The tables below were counted when it had 97. **R134 to R262 were chosen for the hands,** to fill the weak categories: 68 of these 129 have no word in them (`voice`: "nobody talks"). Learn the moves from them, and how to talk from the others. "Seen in" at the recipes names reels up to R133, the newer ones come with `find --why`. It grows with every reel we study. Search in it, do not read it from top to bottom:

```
python <skill>/scripts/reels.py find "brow lamination"       which kind it is and the reels that help, whatever name the shop uses
python <skill>/scripts/reels.py find --where lips --out jar  a product nobody knows by name, told in the data's words
python <skill>/scripts/reels.py categories --short           all 28 categories, what we have in them and what is too thin
python <skill>/scripts/reels.py sort list.csv                a list of new videos: which category does each one belong to
python <skill>/scripts/reels.py words                        the words for place, job, pack, tool, move and what we see
python <skill>/scripts/reels.py find --why "a side" --n 5    one reason to stay, solved in different ways
python <skill>/scripts/reels.py find "from below"            how hands bring the pack in
python <skill>/scripts/reels.py reasons                      the table below, counted again
```

Without Python, `grep 'eye' reels.jsonl` does the same, only longer to read.

| Field | What it says |
|---|---|
| `products` | **one entry for each product in the reel.** `kind`: our one word for it, with its `category` from the tree. `where` it goes, its `job` for the buyer, how it comes `out` of the pack, what it is put `on` with, the `move` of the hands, what we `see`, and `also`: other names people use. "only shown" and "not put on": nobody uses it, so it teaches no move |
| `voice` | "she talks": her lips move with the words. "laid over": her lips are shut, the voice came later. "both": a bit of each. Our format is the first one, so look there for how somebody talks and moves at the same time |
| `hook.first_picture`, `hook.opening` | what we see at second 0, and what kind of first sentence it is |
| `why_we_stay` | hidden, change, test yourself, story, truths, list, help, a side, less is enough, used up, routine, first try, haul, facts |
| `hands` | what they do, in order |
| `product` | role (one, many, tool, by the way, none), how it comes in, at which second |
| `proof` | what we can see with our own eyes |
| `end` | how it stops, from her last words. "write to me" = comment and I send the link |
| `feels_real` | the one thing no advert would have left in |
| `pace` | changes of picture in 10 s, longest piece, words a second, first hand on the face |
| `reaction` | likes per 100 plays, plays per follower, and whether the views look bought. Only from Instagram: on TikTok people like far more often, so those numbers stay empty |

**The tree: `categories.json`.** 5 areas, 28 categories, 113 kinds, more than 700 names. The categories are the ones real shops use: seven lists compared on 30 December 2026 (Google's product list, TikTok Shop, Sephora, Ulta, Space NK, Lookfantastic, Cult Beauty), nearly all of them stand in six or seven of the seven. It also has kinds we have no reel of, then `find` says so and shows what comes nearest. Shops also sort by concern (spots, dry skin, dark circles) and by ingredient. That belongs to what she says, not to what her hands do, so it is not in the tree.

**New data finds its category by itself, and then you look.** `reels.py look` puts the products she names into the draft, with category, place, job and names. Tested with 129 reels it had never seen (30 December 2026): from her words alone the main category was right in 76 %, with the text under the video in 85 %, so give it along: `look ... --text "..."`. She often does not name what her hands use, and names things that are not there. From titles alone (`sort`) only about one in seven could be placed. A product nobody knows: `reels.py newkind`.

**What `find` puts first:** the same kind of product, then the same place and job, then another product with the same pack or tool, only for the hands. In every step first the reels that are about the product (up to three kinds in the reel). In a whole make-up or routine each one is there for a second or two.

First pictures, hands and `feels_real` were seen and written by hand, `products` too (30 December 2026, looked at again over the whole length of the reel), the pace was measured by a program. No names, no words of the creators are in it, and none belong into an ad.

## What people reacted to

Likes per 100 plays, the middle of each group, only reels whose likes are public:

| Why we stay | Reels | Likes | Changes in 10 s | Words a second |
|---|---|---|---|---|
| Truths, said kindly | 3 | 10.1 | 4 | 4.0 |
| A story | 4 | 5.8 | 7 | 4.3 |
| A list to finish | 4 | 2.9 | 9 | 3.5 |
| Help | 7 | 2.3 | 8 | 3.8 |
| She takes a side | 6 | 1.8 | 6 | 3.9 |
| A routine | 8 | 1.2 | 5 | 2.9 |
| Something changes | 6 | 0.6 | 10 | 3.2 |
| **Only facts about one product** | 9 | **0.5** | 8 | 3.5 |

**What follows from it:** a fact alone seems to hold fewer people (small numbers, and likes are not sales). It earns its place when the hand is doing it right now, or when it answers what she just asked. So let the recipe carry the reel and let the facts ride on it.

**How sure:** small groups and different creators. Adverts get fewer likes than friends do, some views were bought, and likes are not sales. Take it as a direction. As soon as there are real numbers from the client's own accounts, they count more than this table.

**Does she really talk?** Of the first 97: 76 do, 12 have a voice laid over shut lips, 9 have both. (Of all 118: 90, 18 and 10.) Likes per 100 plays, the middle: talks 1.6 (48 reels), laid over 0.5 (7 reels). Few numbers on the second side, and two body reels with a laid-over voice did well (2.2 and 1.7). It speaks for our format, it does not prove it.

## How it ends

From the last words of all reels, only those that show a product and whose likes are public:

| The end | Reels | Likes per 100 plays |
|---|---|---|
| **Like a person:** a small joke, a question she wants answered, goodbye, back to her day, or simply the last tip | 11 | 2.7 |
| **Shows or judges:** the finished look, back to the first picture, "I like it" | 16 | 1.2 |
| **Sells:** buy it, write to me for the link, a slogan | 21 | 0.5 |

**This is about posts, not about adverts.** Likes are not sales, and of the 22 running adverts whose end we know 10 ask people to buy or say where. An advert ends with the name and where to get it (`selling.md`).

**What follows from it for a post:** the product has had its moment before, so the last two seconds belong to her. The best end answers the first picture and sounds like something she would say to a friend. A client may still need the price or the shop: then that is text on the screen or in the post, not her last sentence. **How sure:** the same limits as above, and reels that tell a story end like a person anyway.

## What to keep, what to change

A good reel is a mechanism with a costume on. Keep the mechanism, change the costume:

| Keep, or it stops working | Decide new for this product |
|---|---|
| the reason to stay | the first picture that asks the question |
| the order of the parts, and roughly their seconds | what is seen: which place, which amount, which texture |
| what the hands do for the story: hide, test, count, wait | the hand job itself, as this product is really used |
| the moment when something is shown, and the quiet right after it | who talks, where, when in her day, what she wears |
| how fast it cuts | every single word |

**One reel, three products.** R90 in the data: one hand covers one eye for ten seconds, then goes away.

| Product | What we see when the hand goes away | What changed, and why |
|---|---|---|
| A clear shiny serum | one wet cheek beside a dry one | cheek and not eye, because the shine is on large skin. She stops for half a second, because we have to compare |
| A green cream | one green cheek | the surprise is the colour. So she says nothing about it before, and the first sentence is about something else |
| A cream that leaves nothing to see | nothing | the mechanism does not work here. Take another one, for example the doubt "does it leave anything on you?" |

**The other way round, one product, three reasons.** A stick that is rubbed on: *watch this* shows the line it leaves and the moment it is gone. *You don't need much* puts one stick on an empty table. *Right now* puts it on in a lift between two floors. Three different ads, although the product and its facts are the same.

## Somebody gives you a reel

They want its effect, not a copy. Break it down in the same form as the data, before you think about the product:

1. **Get the file.** A public link: `yt-dlp` saves the video, if it is installed. Otherwise ask the user for the video itself. Keep it in the working folder.
2. **Look:** `python <skill>/scripts/reels.py look <video> <folder>` makes boards of the whole reel (two pictures a second, her words under them, a red line at every cut), `words.txt`, and `draft.json` with the pace measured. Look at every board. For the second in which the pack comes in or something is shown: `reels.py near <video> <folder> 5.2`, because half a second hides how it happens.
3. **Fill in `draft.json`** in your own words. First `products`, one entry for each product she uses or shows, also the ones she never names: the hands teach something there too. What she names stands in the draft already, check it. Take the words that `look` prints (or `reels.py words`), a new word only when none fits. Look over the whole length, not only the first seconds. You cannot tell? Write "unknown", never a guess. A kind the tree does not have: `reels.py newkind`, with the other names people use for it, that is how it is found later. For `why_we_stay` ask: at which second would I have scrolled on, and what stopped me? If none of the reasons fits, you have found a new one. Give it a name and a recipe on this page. `feels_real` is what you saw, never what would sound nice.
4. Say in two or three sentences what carries it, what only decorates it, and what we cannot take: results on skin that nobody had, "no filter", friends and years that do not exist.
5. Then go through "What to keep, what to change" for the product.
6. **It is longer than your video?** Then do not squeeze it. Keep the mechanism and its answer, and leave out what only decorates it, mostly her own story and the second proof. **You only have still pictures or a description?** Say what you could not see, for example the cuts or how she sounds.
7. **Store it:** `python <skill>/scripts/reels.py add <folder>/draft.json`, with `--plays --likes --followers` if they are public. It refuses empty fields, her own sentences, names and reels we have already. Then write its number into "Seen in" of its recipe. The video itself stays on the computer where it was studied.

## Reels the owner picked themself (27 December 2026)

Twenty-one, R113 to R133. When you are unsure what "good" means here, look at these first. **14 of 21 talk to us the whole time,** 1 talks for three seconds, 1 has her voice laid over, 5 have no words of their own (short make-up and eye reels, 7 to 16 s).

| What they do | Which |
|---|---|
| **One side against the other:** one cheek or one eye done, the other one bare | R115, R118, R121, R122 |
| **Talks about something else** while the make-up grows: her life, bad boyfriends, a flight | R116, R119, R126 |
| **Rubs until nothing is left** | R113, R114 |
| **Tells what it is and who should be careful** | R117 (empty jar), R124, R125, R128, R132 |
| **Says that she got it wrong** and does it right this time | R122, R129 |
| **Her morning or evening, step by step** | R130, R131, R133 |
| **Only looks,** a joke or a beat | R120, R121, R123, R127, R131 |

**What they share:**

- **One place** in all 21, and one view in nearly all (R121 and R131 cut fast, on the beat). About 2 to 3 changes in ten seconds. It is never boring, because **her hands never rest longer than a second:** tube, brush, jar, her own cheek, and they talk along, point, count, wave.
- **The face works too:** brows up, a frown while she thinks, lips pressed together, eyes shut, very near and back again. It never holds one expression.
- **The product is there from the first picture** in 18 of 21, already open or already on the skin. **Strongest first pictures:** the product huge at the lens, her face behind it (R124, R130, R131), and a thick curl of cream standing on the tip of the tube while she tells us off (R132).
- **She begins in the middle:** a confession, a complaint, an opinion. No hello, no name.
- **Whole sentences,** 10 to 15 words, 3 to 5 words a second. Quiet is allowed when the hands are busy (R113, R114).
- **Rooms people live in:** sloped ceiling, bedroom, bed, car, floor. Light from one side, the room behind darker than her.
- **Simple clothes** (strap top, sweatshirt, grey cardigan, pyjama shirt), hair held back by clips, a band or a scrunchie, small earrings or a necklace, done nails.
- **One small white title** above her head or on her chest, never over her face.

Many short views (`broll.md`) are for the body and for a voice that is laid over. For the face this is the model.

## The recipes

Times are for about 24 seconds and come from real reels, stretch them as the words need. "Seen in" names lines of the data. Two recipes in one reel are possible, as long as one of them clearly carries it.

### S1 The doubt
**We stay because** she says out loud what we were thinking. **Needs:** a doubt from the study that the pack can answer.
0 to 3 the doubt as the viewer would say it. 3 to 5 a straight yes or no. 5 to 14 the hands show it. 14 to 20 why it is so, one fact. 20 to 24 back to the doubt, now answered. Pack: after the answer.
**Feels real:** the doubt is visible on her. R80 sits there with black smeared eyes, much too near. **Seen in:** R16, R37, R38, R43, R66, R80, R81.

### S2 The mistake
**We stay because** we might be doing it wrong. **Needs:** a use that people really get wrong, and a reason why.
0 to 4 what most people do, shown in the air and not on her face. 4 to 7 what to do instead. 7 to 17 she does it, step by step. 17 to 24 what else to know. Pack: early, because the amount comes out of it. Leave other brands out, it makes her small.
**Feels real:** she includes herself. R49 says it about herself, and that is why nobody feels told off. **Seen in:** R11, R49, R73, R76, R98, R107.

### S3 Watch this
**We stay because** something is changing and we want to see it finished. **Needs:** a change that happens within seconds. The strongest one when the product has it.
0 to 2 it has begun already. Few words, hands first, she names only what we see. 2 to 14 the change. 14 to 24 only now what it was, its name and what is in it. Pack: last, or from the first picture if the thing itself is strange.
**Feels real:** it goes a little wrong. The balm falls out of the jar (R79), the film hangs in front of her eye (R27), she talks with both hands over her eyes (R32). **Pace:** the fastest of all, about 10 changes in 10 s, each step only a second or two. **Seen in:** R21, R27, R32, R46, R66, R69, R71, R79, R80, R112, R113, R114, R115, R118, R120, R121, R122, R123, R127.

### S4 The order
**We stay because** we want to know where it goes between our own things. **Needs:** a product that people put in the wrong place.
0 to 3 the one step that people get wrong. Then before, now, after: what was on her skin already, what she does now, what goes on top. Pack: at "now".
**Feels real:** her hands are full of bottles, not only this one (R16). **Seen in:** R16, R49.

### S5 What is in it, what is not
**We stay because** we want to know one thing about it. **Take it last:** facts alone had the fewest likes. It works when the question is burning, for example perfume, or when the answer can be seen.
0 to 3 the question. One thing that is in it and what it is there for. One thing that is left out and why that is nice. How it feels. Pack: held for the whole middle part, label to us.
**Feels real:** she looks at the thing and not at us (R13). **Seen in:** R07, R10, R13, R17, R29, R31, R42, R43, R56, R62, R68, R70, R74, R77, R95, R99, R109, R124, R125, R128, R132.

### S6 Not for everyone
**We stay because** we want to know if we belong to it. **Needs:** an honest group for whom it is wrong.
0 to 4 who can scroll on. 4 to 8 who should stay. 8 to 20 what it does for exactly these people while she puts it on. 20 to 24 one more person who should leave it. Pack: in the middle. It builds trust, because she sends people away.
**Our own idea,** close to R24 and R65, not seen in this form.

### S7 The false rule
**We stay because** she takes a side, and we want to know if she can hold it. **Needs:** something that many believe about this kind of product, and a reason we can prove.
0 to 3 what everybody says. 3 to 6 "no". 6 to 18 the simple reason, shown on her skin. 18 to 24 the rule that is true. Pack: after the reason.
**Feels real:** she is a little annoyed and not clever about it. **Seen in:** R11, R24, R65, R72, R73, R79, R83, R92 (what everybody blames it on is crossed out in the first 3 s), R103, R105, R106.

### S8 Right now
**We stay because** something is happening while she films. **Needs:** a moment in which this product is really used, and hardly any explanation.
A call in ten minutes, a neighbour at the door, back from dinner. The product is only what she is doing meanwhile. The talk goes to and fro between both. The end closes the small moment, not the product. Pack: by accident, in the middle.
**Feels real:** she looks at her hands more than at us (R60), bites her lip in the middle of a sentence (R51). **Pace:** calm, 5 to 6 changes in 10 s, R51 has one piece of almost 11 s. **Seen in:** R14, R32, R51, R60.

### S9 Count with me
**We stay because** a list wants to be finished. **Needs:** three things that belong together and get more interesting.
One, two, three. Each number is one place on her face or one step, and brings one thought. The third one is the one nobody expects. Pack: before one or after three.
**Feels real:** one thought is not about a product at all (R61 has packing a suitcase). In R93 the patches sit around her mouth too, and she does not explain it until later. **Pace:** fast, about 9 changes in 10 s. **Seen in:** R00, R04, R20, R30, R61, R81, R93, R100, R101.

### S10 The answer
**We stay because** somebody asked, and we have the same question. **Needs:** a real question from the study. Without one, take another recipe, because an invented customer is a lie that people notice.
0 to 4 the question in her words. Then she answers it and nothing else, a bit slower, as to one person. A second small question comes up while her hands work, and she answers that too. Pack: when she says its name.
**Feels real:** the slow, sure touch of somebody who knows why (R59). **Seen in:** R28, R45, R59, R78, R82, R102.

### S11 Hidden, then shown
**We stay because** we cannot see it yet. **Needs:** a difference that is visible at once: colour, shine, amount, one side and the other.
0 to 2 something is covered, by a hand, hair, a towel, or it is there and nobody notices. 2 to 9 she talks about something else that leads to it, and does not say that there is a secret. At about 10 she shows it, quickly, and is quiet for half a second. Then both sides, one after the other. The rest calmly.
**Feels real:** the free hand goes on working while the other one hides, and she is silent for 0.7 s after she shows it (R90). **Careful with our video model:** the start picture cannot show what is behind the hand, so it would make something up. Put a small cut exactly at the moment when it is shown, see `instructing.md`. **Seen in:** R58, R90, R108.

### S12 Kind truths
**We stay because** she says what we feel and nobody says. The best liked of all. **Needs:** two or three small truths from the life around this product: being tired, cotton pads on the sink, going to bed with make-up on.
0 to 2 what it is about ("things I'd never judge you for"). Then two or three truths, each about 6 s. Her hands do the whole routine meanwhile and never comment on it. The last truth is where the product belongs, one sentence, no praise. Pack: seen in use, named once.
**Feels real:** she looks at her own face and at us only for the sentence that counts (R52). **For our character:** truths about people and mornings are fine. A childhood, a birth or an illness is not, because she has no past. **Seen in:** R08, R50, R52, R75, and as stories R22, R26, R51, R53, R54, R60, R97 (her childhood photo, not for our character).

### S13 You don't need much
**We stay because** it takes something off our shoulders. **Needs:** one product that does a simple thing well.
0 to 6 how much people think they need, a bit too much of it. 6 to 14 the one thing on the empty table, she rubs it in the whole time. 14 to 24 it is all right if you do not have the rest. Pack: stands there from the start, she does not present it.
**Feels real:** a towel on her head, an old T-shirt, a bed behind her (R72). **Seen in:** R37, R47, R72, R110.

### S14 Test yourself
**We stay because** we can do it on our own skin right now, and want to know which answer is ours. **Needs:** a small harmless check that everybody can do and that really shows something, close to what the product is for. And an honest answer for those who do not need the product.
0 to 3 do this with me. 3 to 10 what each result means, she does it herself. 10 to 24 the product for one of the results, while she puts it on, best on another place than the test, or it looks like a proof nobody made. The end asks what we got. Pack: after the result.
**Feels real:** her hands are on her own skin the whole time, a hair band on her wrist (R91). **Careful:** what a result means is a claim. Keep it to dry, oily, tight, and ask the brand first. Names of conditions belong to a doctor. **Seen in:** R91, R96 (look into a lamp and see if the shadow goes).

## Seen, but not for us

| Why we stay | Why not |
|---|---|
| **Used up,** a basket of empty packs (R03, R18, R35, R39) | the proof is that she really emptied them. Our character did not. A real customer or the client can film this one |
| **Before and after** (R94, R111) | a result on skin that does not exist is a lie. What we can show is wet beside dry, or one side done and the other not |
| **Haul, first try** (R14, R23, R104) | lives from having bought it herself |
| **A long routine with many brands** (R06, R09, R12, R15, R19, R33, R34, R38, R40, R41, R44, R57) | works when the client has three or more products of their own. Then take the calm pace and one thought for each step |

## What makes it look made by a machine

Seen in our own early videos beside the real ones. These belong together: each one alone would pass, three of them are an advert.

- **Everything is about the product.** Real people drift away from it for a moment and come back.
- **She waits.** In real reels the hands go on while the sentence ends. A pose between two sentences is dead time.
- **Nothing is in the way.** Real reels have a strap, a lamp, a thing half out of the picture, a finger over the label.
- **Every sentence ends well.** Real talk runs on, starts again, forgets a word, and is fast: about 4 words a second in the best liked ones.
- **We see how it was fetched and put away.** Nobody shows that. It is there after a cut, or a hand brings it in 0.2 to 0.4 s.
- **The skin, the light and the room are all equally nice.** Look at `feels_real` in the data: a grey car, a bed, wet hair, red skin.

Which of these it needs is your decision for this ad. Put one or two in on purpose, and give each a reason in her day.
