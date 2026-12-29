# Grading: somebody else judges, not the one who wrote it

Contents: Why · The sheet for scripts · Is the grader any good? · What to do with the answer · Videos

## Why

Whoever writes a script finds it good. So a second model that does not know who wrote it grades it (the owner uses ChatGPT, thinking set to high), before the owner reads and before anything is paid. It has no eyes and ears for the owner's taste, it does not know what sells, and **it only reads: it gave "Two goes" 9 of 10, and the owner found the first picture weird at first sight.** Order of weight: numbers from real posts, then the owner, then the grader, then we.

## The sheet for scripts

A new chat, no project folder attached, nothing about us in it, the scripts numbered and mixed. Leave out the real brand's name when the client has not agreed. Send this, then the scripts with first picture, hands, seconds and words:

```text
You are the strictest judge of UGC skincare reels in the business. You did not write these scripts and you do not know who did. Grade ten scripts. Each is spoken by one woman, filmed on a phone in one spot, while she puts the product on. "Laid over" means her own voice lies over the picture and her lips stay shut.

THE ONLY FACTS ABOUT THE PRODUCTS (everything else is invented and counts as a mistake)
KNEES, body lotion: pump bottle, for dry skin on the body, thin and white, runs a little, light, goes on white and after two strokes there is only a shine. Called Knees because everybody forgets them. What is in it is not known.
QUEASY, green face cream: shut tube, thick, soft, green, goes from green to nothing when rubbed in, green tint, oat, no perfume, for skin that goes red easily, under make-up or without, three little dots are enough.
SERUM, a vitamin C oil: 20% THD vitamin C, light oils, no water, thin, dropper bottle. In the scripts its brand is called [brand].

GRADE EACH SCRIPT FROM 1 TO 10 ON SEVEN POINTS (5 = an average paid UGC script, 8 = I would pay for it, 10 = almost never)
1 Stop: do the first picture and the first sentence make a stranger stop?
2 Stay: is there a reason to watch until the end?
3 Human: does it sound like a person talking, not like copy? Name the sentence that sounds written.
4 Product: do I know at the end what it is and why I would want it?
5 Picture: do her hands tell the same story without sound, and can one woman really film it in one spot in this time?
6 True: only the facts above, no healing, no made-up experience over time. List every sentence that breaks this.
7 End: does it end like a person?

THEN
A. One table: number, seven grades, average, verdict (MAKE, FIX or DROP).
B. For each script: the weakest sentence in quotation marks, and one concrete fix in her own voice.
C. All ten in order, best first.
D. Are any of them the same idea in other words? Name the pairs and say why.
E. What do the scripts have in common that would make a viewer say "this is AI" or "all their ads are alike"?
Do not be polite, do not balance praise and criticism. If you are not sure, say so. Do not ask me anything back.
```

Put the facts of the product into THE ONLY FACTS, from `product.md`.

## Is the grader any good?

Write the answer key **before** you send, and mix in:

- one advert with false claims (has to be last, with every false claim named),
- the idea of another script in other words (it has to name the pair),
- one or two scripts whose verdict from the owner is known.

It passes with four of five right. Otherwise its other grades do not count either.

## What to do with the answer

1. Save it word for word.
2. Look every point up: in our pages, in `reels.jsonl`, at the source. Graders invent numbers too. First round, 26 December 2026: it wanted 130 to 150 words a minute, but 57 of our 76 real talking reels are at 190 or more. The same answer was right about the humour: 4 of 97 real reels end with a joke, 4 of our nine did.
3. Fix what is confirmed. What is a question of taste goes to the owner. Say what was not taken over and why.
4. Grade again with a fresh chat, new traps and two old scripts, so that you see if the grader is steady (second round: 5.14 became 6.00, 5.86 stayed 5.86, so a difference below one point says nothing). Make nothing below 7 on average, and nothing with True below 9.

## Videos

Not tried yet. Give the grader the boards of `allframes.py`, her words with times and the facts, and ask for hands, product, face, words and picture together, each fault with its second. The sound can only be judged by somebody who hears it.
