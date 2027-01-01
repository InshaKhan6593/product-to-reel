# Bringing in new real videos

## Too little for a product

The owner, 1 January 2027: "If we don't have enough data for the product, we should use the Apify scraper and then study the reels. We don't want to copy their scripts, we want to copy their acting styles, their hook frame style, so that we have more variety."

`start.py` and `gap.py count` say TOO LITTLE when there are fewer than 12 openings of exactly this kind of product (our own number: each advert sees three and uses one up). Then, before anything is written:

1. **Words.** Four to six searches, in the way people title such videos, not how adverts talk: "how I use ...", "... over 50", "... that actually works", "dry hands winter". A kind nobody films? Take the problem or the place instead ("cracked heels"). The user ordered the whole job or just gave a product: choose them yourself. They asked for new looks or data: send the words as a short list first.
2. **Price, then the yes.** `python <skill>/scripts/gap.py search campaigns/_research/<kind> --words "..." "..."` shows it, with `--pay` it runs. Four searches with 15 videos each cost at most $0.23 on all three sources, $0.05 on TikTok and Instagram only.
3. **Running adverts, free.** facebook.com/ads/library, active, videos, this kind of product, the ones that run longest (`research.md`). Save them as mp4 into `<folder>/own/`, links the user sends too.
4. **Boards.** `gap.py board <folder>`: every video with its picture at 0, 0.5, 1, 2 and 3 s, most seen first. **Look at every board yourself.** Leave out AI videos, studio films, before and after, and everybody who could be under 18.
5. **Choose 10 to 15 that are different from each other,** not the ten strongest of one sort: product there and not there, near and far, talking and silent, calm and quick. `gap.py draft <folder> <numbers> --kind <kind>` makes two pictures a second of each.
6. **Write down how they do it, in our words:** what one sees first, what one wants to know, why one stays, **how she behaves** (eyes, hands, pace, what she does not do), **how the script is built** (says the doubt, shows the hand, gives one number), never one of its sentences. `gap.py add <folder>` stops empty lines and their own words, and puts it into the catalogue. From then on `start.py` deals it, for every later product of this kind.

**How it turns into something new:** the opening comes from one reel, the acting from another, the reason and the words from this product and its buyers. `fill` stops when opening and acting come from the same reel, and when three pieces of five words stand in a real one.

Prices looked up on 1 January 2027, free plan: TikTok `deepmine/tiktok-search-api` $0.00015 a video, it marks AI videos and they are left out, but not all of them: look for letters on a pack that make no sense. Instagram `deepmine/instagram-reels-search` $0.00065. Pinterest `maximedupre/pinterest-video-downloader` $0.00265 and $0.005 for each search.

## Searching by hand, and what we measured

For more styles, or one source alone. Everybody uses their own Apify key (`.env`). Say the price first. The free Apify plan has $5 a month.

**The list first, then the search.** When the owner asks for new looks or data, first send the looks, the moments and the search words as a short list and wait for "final" (owner, 26 December 2026: "tell me first, I will make it final"). Then search, and throw out by eye what is wrong **before** a board is made: food, studio adverts, glam make-up, men, and everybody who could be under 18. "get ready with me" brings many teenagers, so do not search for it.

## Where the talkers are (measured 25 December 2026)

| Source | Videos checked | She talks while she puts it on | Price |
|---|---|---|---|
| Instagram, chosen for talking | 203 | 43 | $0.00065 for each reel found |
| Instagram, second round, 25 searches | 185 found, 62 with speech | 21 | $0.103 for all |
| Pinterest, searched by product | 62 | 4 | $0.00265 for each video |
| Pinterest, searched for "ugc talking" and the like | 47 | 7, one of them an AI advert | $0.00265 |
| Pins the owner chose by hand | 17 | 9 | free |
| TikTok, 12 searches, 1 January 2027 | 178 | 94 with words, 39 kept | $0.027 |
| Pinterest, the same 12 searches | 178 | 7 kept, good for first pictures | $0.54 |
| Instagram, the same 12 searches | 21 | 1 kept, nothing at all for lashes and brows: these phrases were too long for it | $0.01 |

So: **TikTok first, it is the cheapest and brought the most talkers. Instagram with two or three words only ("lash serum", "brow gel"), Pinterest for looks, light, clothes and hooks.** The free Apify plan runs five searches at once, `gap.py` keeps to that. The best are links the owner sends.

```
python <skill>/scripts/inspire.py reels <folder> --words "chatty grwm skincare" "applying serum talking" --each 14        price
python <skill>/scripts/inspire.py reels <folder> --words ... --each 14 --pay                                              runs it, downloads the talkers
python <skill>/scripts/inspire.py search <folder> --words "serum ugc video" "skincare hook ideas video" --max 60 --pay     Pinterest
python <skill>/scripts/learn.py scan <library folder> <folder>/videos
python <skill>/scripts/learn.py board <library folder>
python <skill>/scripts/learn.py study <library folder> 3 8 15
```

Words that worked: how people title such videos ("get unready with me", "things I swear by at 47", "lazy girl skincare", "how to apply eye cream"), not how adverts talk. Every search gets its own share, so that the first one cannot use up everything.

**`learn.py` keeps only videos with a hand on the face.** Right for creams, wrong for body lotion, lips and eyebrows: it threw all body reels away, and for a long time we did not notice that there were none (26 December 2026). For these make boards of everything that was found, choose by eye, then `reels.py look`.

**What the third search brought** (26 December 2026, 11 searches, $0.051): 92 reels, 26 with speech, 8 worth studying. Body 6 of 14 with speech, brows 15 of 35, eyes 6 of 14, lips 1 of 29. Three searches found nothing at all: "body lotion routine dry skin", "body cream that actually works", "under eye routine tired eyes".

**`learn.py` can call a laid-over voice "talking"**, because it only sees that her mouth is not always the same. `reels.py look` counts how often her lips open, trust that one.

## Reading them

1. Look at **every** board, not at the first ones. Write down each way of doing it that we do not have yet.
2. `study` shows two pictures a second with the words of that moment. Read: what do the hands do on which word? When does the product come in, from which side? When does the first hand touch the face? Where is the light? What does she wear, what stands behind her? How does she stop?
3. **Every reel worth keeping goes into the data:** `python <skill>/scripts/reels.py look <video> <folder>`, fill in the draft, `reels.py add` (`recipes.md`, "Somebody gives you a reel"). Then an idea can find it by product, reason or first picture.
4. A real new way gets a card in `styles.md`. A small new detail (a headband, a sweep with the arm) is added to the card it belongs to.

Leave out: AI videos and app adverts, before and after, doctors, empties ("I finished five bottles"), children, long life stories without skincare.

For study only. The videos stay in the working folder. They are never published, never given on with the skill, and no creator's picture, voice or words go into a model.
