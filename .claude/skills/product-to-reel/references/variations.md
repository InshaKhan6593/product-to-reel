# One product, many different ads

Contents: How people do it · The same product four times · New ad or version · An ad works: multiply it · An ad is these choices · The way we work · Accounts · Who talks · Four stages · What she may say · Studying a product · Where this comes from

The owner, 26 December 2026: variation has to come from angles and from a study of the product, not from the imagination of the writer. And: "we don't want to end up with the same script and the same video".

## How people do it (looked up on 26 December 2026)

| Seen | What we take from it |
|---|---|
| **Rosalique,** one green cream for red skin, 40 of its running video ads read: at least 12 creators, recognised by their discount codes, each in her own moment. Christmas lunch, a busy morning, no make-up today, a make-up artist's bridal kit, skin at 60, grey sky | the product stays, **the person and her moment change** |
| **Trinny London,** one ad with nine places for videos: only four different files, the same film cut for three screen sizes | more files are not more ads |
| **Creative teams** call it concept and variant. A concept is the big idea, a variant a small change in it, like another opening. Concepts first, then openings for the one that worked. Motion: small variants bring less than they used to, but still something | two kinds of work, never mixed up (next part) |
| **Meta** asks for ads that look clearly different, not one picture in small changes. Too many at once for a small budget teach nothing | few and really different |
| **Instagram,** April 2026: an account that mostly posts what it did not make is no longer recommended to new people, small edits do not count | the same video never goes to a second account |

Read were the texts of the ads, not all videos. How well they sell is not public.

## The same product four times, seen by us (27 December 2026)

One pink eye roller, four women, links from the owner. This is what different really means:

| | R128 | R130 | R131 | R133 |
|---|---|---|---|---|
| **Her reason** | no time in the morning, children, snooze pressed too often | one step before the eye patches | wants to look awake | tries two rollers of the brand side by side |
| **First picture** | the roller already under her eye | the pack across the whole picture | the pack huge, she is blurred behind it | she claps her hands, no product |
| **Voice** | talks fast, 4.9 words a second, a whole list of what is in it | her voice laid over the picture | no words, one line of text | talks like to a friend, 24 s without a cut |
| **Length** | 38 s | 25 s | 7 s | 57 s |
| **Woman, room** | rings and bracelets, white tiles | tattoos, green T-shirt, brown bathroom | blonde bun, blue sports top, bedroom | thick hair band, dark hallway |

The pack and what it does are the same in all four. **Everything else is different: the reason, the first picture, the way of telling, the length and the person.** Nobody has the same sentence in other words.

The other way round: R119 and R129 look like one woman in one dark room, R118 and R132 like one woman in one brown room. **The same person makes different videos by another subject, other clothes and other hair, not by another room.**

## One product, three ideas, made by us (27 December 2026)

MIRRA, a skin tint that comes out white. `prompts.py ideas tube white tinted --product MIRRA` lists what fits. Three were made, all on the first try:

| | Cheek test | The postman | Three minutes |
|---|---|---|---|
| **Prompt** | `one_cheek` | `tells_a_story` | `quiet_sun` |
| **Reason** | no edge, unlike the other one | it goes on white and then it is gone | it is quick |
| **How it is told** | proves it, annoyed | a story, dry and embarrassed | one sentence, then only hands |
| **Woman, room** | 35, Bristol, hallway | 52, Cardiff, stairs, pyjama | 38, Polish, kitchen in hard sun |

**The same fact (white, then gone) in three ways:** as proof, as the joke of a story, as something to watch.

## New ad or version

| | **New ad** | **Version** |
|---|---|---|
| What changes | the idea: her moment, the reason, why we stay, the first picture, the person, the build, the end | only the opening: first picture, first sentence, title |
| When | always first | only when an ad has worked, two or three openings for it. **Worked** means numbers: more people still watching after 3 seconds and at the end than with the other reels of the same account at the same age, for a paid advert more sales for the money. The owner's "I love it" is taste, important, but not this |
| Where | every account gets its own | stays in the account of its ad, or in paid tests |
| Costs | a new woman and a new take | from free to a whole new take, see "An ad works: multiply it". Making only the first seconds new is not tried yet |

**Not a new ad:** the same words with another face, another room or outfit, another title, font or music, the same story in other words, the same film in another size.

## An ad works: multiply it

The user says "this one works, give me more of it", "multiply", "versions of the same ad". Looked up on 29 December 2026 in Higgsfield's Ad Multiplier and Arcads' tools, prices asked at fal.

1. **Ask where the versions will run:** paid ads, the same account, or another one. And ask for the numbers of the ad.
2. **Write one sentence: "This ad works because ...".** What stands in it stays in every version. For the brow ad: one brow done, one flat, the second goes up in front of us.
3. **Look what is weak.** Many leave in the first 3 seconds: new openings. They leave in the middle: a new cut. They watch to the end and do nothing: a new ending. It was good for weeks and gets weaker: another character and room. No numbers: three new openings first.
4. **Three to five versions, only one change in each,** otherwise nobody knows what made the difference. Show them with the reason and the price.

| Way | How | Price for 24 s | Good for |
|---|---|---|---|
| Other text | `edit_reel.py` with another title | free | paid ads. For Instagram it is the same video |
| New cut | the strongest moment as picture over her first sentence, her voice runs on untouched | free | paid ads |
| New opening or ending | only 4 to 5 s new: a new first picture of her in the same room, `reference-to-video`, her own untouched voice as @Audio1, joined at a cut between two sentences | about $0.25 | the first thing to try, same account and paid ads. **Not tried yet, say so** |
| Shot again | the same ready prompt, new `values.json`: another character, room, clothes, her own words for the same plan | about $1.10 | another account, or when people know the old one |
| Swapped in the old video | `meta/muse-video-2/video-to-video`, then the old sound put back untouched | about $1.92, the old video is counted too | only when movement and voice have to stay. **Not tried yet** |

- **Another account never gets the same video,** also not with other text. It gets "shot again" with other words, or a new idea.
- Instagram's trial reels are good for testing openings: they go to people who do not follow yet.
- Not ten "different customers" who say the same sentence. Versions run as ads of the brand, with the AI label.
- Each version gets a card with `version_of`, and is checked like a new ad.

## An ad is these choices

| Choice | Question | Comes from |
|---|---|---|
| **Moment** (the buyer) | Who is this for, and what is happening to her today? | the study: `buyers` |
| **Reason** | The ONE thing this ad says. A reason to buy or a doubt that we answer | the study: `reasons`, `doubts` |
| **Stage** | What does she know already? | the four stages below |
| **Why we stay** | What keeps us watching? | `recipes.md`, chosen by what we can see with this product |
| **Start** | What do we see before she says a word? | `starts.md` |
| **Hands** | What is their one job? | `kinds.md`, `styles.md` |
| **Temper** | How is she today? Curious, exact, in a hurry, unsure, surprised, tired, quietly pleased, annoyed, in trouble, dry | who she is and what is happening to her |
| **End** | How does it stop? | `recipes.md`, "How it ends" |
| **Build** | How long, how many cuts and where, does she talk or is the voice laid over? | the recipe, and what we did not have lately |
| **Point** | The one sentence she should remember tomorrow | written new for each ad |

Two ads never share the start or the point, and at most two of the others. They may share a true reason when they show it in a really different way. They share the moment only when the study has no more of them. **Fewer real ideas than ordered? Say so** and offer three strong ones plus versions. Never invent a difference or a problem to reach a number. **First choose for every ad and compare, then write the first script.**

**The build is the choice we forgot.** Seven of our first nine ads were 18 to 26 seconds with one cut around the middle, so they felt alike although the words were different. The talking reels we saved run from 16 to 86 seconds, 44 in the middle. Our model makes 4 to 30, so use all of it: 12 seconds in one piece is as real as 29 with two cuts.

The other facts about the product come in passing, half a sentence each, and only when her hand is just doing them. There is no number to reach: real reels tell about four kinds, but the ones that only tell facts were liked the least. The reason of the ad gets the first sentence, the longest piece and the last sentence. **So a fact that carries one ad is only touched in the next one, or left out.** The same goes for our own favourite phrases: "it's quite thick, so" was in two green cream ads.

## The way we work

1. **Study the product once** (below). Two to six moments, with what these women say.
2. `python <skill>/scripts/different.py suggest --n 4 --product "..."` shows what we used least: why we stay, starts, ends, builds. It does not know the product. Throw out what cannot be seen with it.
3. **One card for each ad** in `campaigns/<job>/cards.json` (`different.py form` shows an empty one). Three or four really different ads for a new product are a good start, not twenty (our own number).
4. `python <skill>/scripts/different.py check cards.json` compares them with every earlier ad of ours and with each other: words, first sentence, choices, face, build. STOP must be changed.
5. **Read the pairs it prints.** `told` is how a viewer would tell the ad to a friend. If she would say "I have seen this one", change the idea and not the words. The tool cannot see that two ideas only mean the same: a KNEES ad told again with other labels went through it in our test.
6. Write the scripts, put the words into the cards, check again. Show the owner the scripts, not the check.
7. When the script is picked: `different.py keep cards.json`. The next ad is compared with it.

## Accounts

**One account is one person.** Real creators have one face, one voice, one home and their own way of starting. So an account gets one character with a corner of her own (the one who reads labels, the one who is always late), and she stays there. The tool stops a face that turns up in a second account. The account is written on every card, ads made before we had accounts are `tests`. The same product may be in several accounts, but each time as a new ad.

## Who talks: does it fit her?

**Not the same funny woman again.** A strict reader (ChatGPT, 26 December 2026) graded ten of our scripts blind and wrote: "Every woman has the same sense of humour", and saw the same order each time: small confession, funny comparison, name, facts, joke that comes back. Our real reels agree: 4 of 97 end with a joke, 4 of our first nine did. So:

- Every card has a `temper`. Dry jokes in one ad of four at most.
- **Break the order.** The name may come first, or while she does something else. One fact may be enough. She may stop in the middle.
- **What she talks about is what we see.** Talking about knees and showing a forearm fails without sound.
- **Never join two facts with a reason we made up.** "It is thick, so three dots are enough", "it is green, so it cancels the red": both halves may be on the pack, the "so" is not. It is a new claim, and it sounds written. Put the facts apart, or leave one out.
- **The product sentence must not sound like the back of the bottle.** "It's called X, it's a body lotion, for dry skin" stops every one of our scripts for three seconds. Say one thing at a time: the name where she reads it, what it is where she needs it, the rest is on the label in the picture or in the title.
- **Broken little sentences are a habit too:** "that bit", "this one", "and that one", "but anyway". One woman may talk like that, not all of them. Another one barely speaks, another explains exactly, another never stops talking and never jokes.
- The last sentence does not have to be clever. Looking at her arm for half a second and going on is an end too.

The owner, 26 December 2026: "does the context of the chosen character go to the agent when it plans the script? What if she is not in her 60s?"

**The client has chosen a character: she comes first, then the idea.** Look at her age, country, voice and what she is good for, and only then take a buyer, a moment and a first sentence. Read every sentence and ask: would this person say it this morning?

| | Not | But |
|---|---|---|
| **Her age** | Ellie, 28: "at my age you don't care any more" | something from her own day: work, friends, getting ready |
| **Her life** | a 28-year-old with grandchildren, a woman of 61 before her exam | a moment that really fits: post on the table, a train to catch |
| **How she talks** | the same words for 28 and 61 | Joyce, 61, reads the back of the tube aloud. Beth, 27, shows with her hands how not to do it |
| **The buyer is older or younger than she is** | she pretends to be that age | take the part of the reason that has no age: thick, no perfume, green goes away. Or another buyer |

Several chosen characters: first match every idea with the one who would say it, and write her ID into the idea. The same idea in two mouths needs other words.

**A new character is made:** the other way round. The buyer and the words come first, then think who would say them, and give her that age.

A product made for one age, like a cream for women over 50, and only characters of 28: do not fake it. Take what is true for everybody in it, and say in `why` that an older character would fit better.

## Four stages

| Stage | She thinks | So the first sentence is about |
|---|---|---|
| `not thinking about it` | nothing, she scrolls | a small moment from today, the product comes in by itself |
| `has the problem` | "I go red all the time" | the moment when it bothers her, named better than she would |
| `compares` | "there are green creams, which one, do they work?" | what is different: how it feels, how little, what is in it |
| `has a doubt` | "I nearly bought it, but" | exactly that doubt, said out loud, then the answer |

## What she may say about herself

She does not exist, so she has no experience to report. In the US a testimonial may not come from a person who does not exist or never used the product, and TikTok and Meta want the AI label. This is not legal advice, a client should ask a lawyer.

| Yes | No |
|---|---|
| what her hands do now: "I push it out to my ears" | how long she has used it: "I've been using it for weeks" |
| what is on the pack, what is in it, how it looks and feels right now | what it did to her skin: "my redness is gone since" |
| what people ask, if it is in the study | praise from people we made up: "everyone asks me what I use" |
| an opinion about the colour, the name, the tube | doctors, before and after, "it changed my life" |

## Studying a product, once, before the first script

Saved as `study` with the product and its version, used for every order. A new version of the product gets a new look at it.

1. **What buyers say:** reviews of this product, or of the same kind of product when it is new. Take what is said more than once, in their words, shortened. Good and bad.
2. **What people ask:** questions on the shop page, comments, forums. Each one is a doubt. When our facts do not answer it, the brand is asked, and until then no ad is made from it.
3. **Who they are:** two to six kinds of buyers, each with one moment of a day. Not age and income.
4. **What the others show:** Meta's ad library is free. Which reason do they use, which one runs for months, which one does nobody use?
5. **Which fact proves it:** a reason without a fact from the pack is thrown away.

Example of what this brings, green creams for red skin, 26 December 2026: one brand (Rosalique, over 3,600 ads in the library) sells one cream with a glass of wine, cancelled plans, a make-up artist, three products in one, summer sun and women over 50. Buyers talk about other things: too much of it looks grey, it needs patience, does it roll up under foundation, does the green really go.

## Where this comes from

Persona, awareness, angle and format as the four parts of a concept: [Woxal](https://woxalagency.com/insights/meta-creative-diversity/), [Adverra](https://adverrastudio.com/creative-diversity-ugc-ads-meta/), [Spark UGC](https://www.sparkugc.com/resources/meta-andromeda-creative-is-the-new-targeting), [Pilothouse](https://www.pilothouse.co/post/the-p-d-a-framework-deep-dive-how-to-generate-conceptual-diversity-that-andromeda-actually-rewards). Who may say what: [FTC questions and answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers). The shapes: 79 openings of real talking reels that we saved, kept to what one woman can do in one spot. Concept and variant: [Motion](https://library.motionapp.com/glossary/creative-concept-vs-variant). Clearly different ads, after Meta: [Jon Loomer](https://www.jonloomer.com/meta-andromeda-creative-diversification/). How many: [AdExchanger](https://www.adexchanger.com/data-driven-thinking/what-metas-andromeda-update-actually-changes-and-what-it-doesnt/). Instagram and reposts: [PetaPixel](https://petapixel.com/2026/04/30/new-instagram-policies-target-reposted-content/). Rosalique and Trinny London: Meta's public ad library, Great Britain, 26 December 2026. Most of these sources sell ad services, so their numbers are not proof. What works for us, we only learn from our own posts.
