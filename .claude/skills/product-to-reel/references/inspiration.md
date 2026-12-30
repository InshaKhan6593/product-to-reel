# Bringing in new real videos

Do this when the owner asks for more styles, or when no card in `styles.md` fits the product. Everybody uses their own Apify key (`.env`). Say the price first. The free Apify plan has $5 a month.

**The list first, then the search.** When the owner asks for new looks or data, first send the looks, the moments and the search words as a short list and wait for "final" (owner, 26 December 2026: "tell me first, I will make it final"). Then search, and throw out by eye what is wrong **before** a board is made: food, studio adverts, glam make-up, men, and everybody who could be under 18. "get ready with me" brings many teenagers, so do not search for it.

## Where the talkers are (measured 25 December 2026)

| Source | Videos checked | She talks while she puts it on | Price |
|---|---|---|---|
| Instagram, chosen for talking | 203 | 43 | $0.00065 for each reel found |
| Instagram, second round, 25 searches | 185 found, 62 with speech | 21 | $0.103 for all |
| Pinterest, searched by product | 62 | 4 | $0.00265 for each video |
| Pinterest, searched for "ugc talking" and the like | 47 | 7, one of them an AI advert | $0.00265 |
| Pins the owner chose by hand | 17 | 9 | free |

So: **Instagram first for talkers, Pinterest for looks, light, clothes and hooks.** The best are links the owner sends.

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

**What the fourth search brought** (30 December 2026, 45 searches in two rounds, $0.21, for the weak categories): 357 reels, 314 between 8 and 100 seconds, **129 kept**. For the hands take the silent ones too (`--all`): make-up, lips, masks and nails are shown, not told. **Short words win:** "mascara", "body oil", "peeling gel", "how to apply sunscreen" brought ten each, "body lotion dry skin", "mascara short lashes", "body oil after shower" none. Nothing at all for "hand cream" and "body lotion" in both rounds. Look at strips of nine pictures first, 20 videos on one board, that is quick. Left out by eye: doctors, AI, brand films, everybody who could be under 18. Several creators had the same paid script (the search for the pimple patch): take two of them, not five.

**A link is free.** `yt-dlp` loads public TikTok and Instagram links and adverts from Meta's Ad Library (`https://www.facebook.com/ads/library/?id=...`) without Apify. Apify is only needed to find them.

**What the third search brought** (26 December 2026, 11 searches, $0.051): 92 reels, 26 with speech, 8 worth studying. Body 6 of 14 with speech, brows 15 of 35, eyes 6 of 14, lips 1 of 29. Three searches found nothing at all: "body lotion routine dry skin", "body cream that actually works", "under eye routine tired eyes".

**`learn.py` can call a laid-over voice "talking"**, because it only sees that her mouth is not always the same. `reels.py look` counts how often her lips open, trust that one.

## Reading them

1. Look at **every** board, not at the first ones. Write down each way of doing it that we do not have yet.
2. `study` shows two pictures a second with the words of that moment. Read: what do the hands do on which word? When does the product come in, from which side? When does the first hand touch the face? Where is the light? What does she wear, what stands behind her? How does she stop?
3. **Every reel worth keeping goes into the data:** `python <skill>/scripts/reels.py look <video> <folder>`, fill in the draft, `reels.py add` (`recipes.md`, "Somebody gives you a reel"). Then an idea can find it by product, reason or first picture.
4. A real new way gets a card in `styles.md`. A small new detail (a headband, a sweep with the arm) is added to the card it belongs to.

Leave out: AI videos and app adverts, before and after, doctors, empties ("I finished five bottles"), children, long life stories without skincare.

For study only. The videos stay in the working folder. They are never published, never given on with the skill, and no creator's picture, voice or words go into a model.
