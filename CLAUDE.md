# Adverts for skincare and beauty products

**A product, a link, an advert, a reel, a script or an idea: use the skill `product-to-reel`** (`.claude/skills/product-to-reel/SKILL.md`), the part "The way". Everything you make goes into `campaigns/<brand>/<idea>/`. Do not change the files of the skill, they come from outside with `git pull`. What the user says about an advert goes into `campaigns/lessons.md`, newest first. Read it before the next advert, together with the skill's `references/lessons.md`.

**This folder is a fresh start:** no earlier adverts, no ready women. That `made/` and `women/` are missing is right, `made/` comes by itself with the first plan. A woman the user liked may be saved: `women/<city>-<age>.png` and an entry in the list `women/women.json` with `id` (the name of the picture without .png) and `for` (a list: face, eyes, lashes, brows, lips, sun, body).

**"Set everything up":** run `python .claude/skills/product-to-reel/scripts/setup_check.py`. Say in simple words what is missing. After a yes install it (`requirements.txt`, ffmpeg). Then look if the connection `fal` is there, and explain how to sign in to it. At the end `prompts.py list`, it is free and shows that everything runs.

## The product

`products/<name>/product.md` holds the study of a product: what may be said, who buys it, `## Facts to start from`. `start.py` finds it by the name of the product. `sheet.jpg` beside it is the product sheet: copy it into the folder of the advert, do not make another one. Look at the shop page for a minute: same pack, same facts?

- **A new product:** study it once (step 1 of the skill), then save `products/<name>/product.md` and `sheet.jpg` in the same form as the others.
- **The user gives a product sheet:** look at it, save it as `products/<name>/sheet.jpg` and use it. Something is missing on it (the open pack, the tool)? Say so and ask, do not invent it.

## Always

1. State the price before anything is paid, and wait for the yes. Look it up at the service with the real order. Send a video job only once.
2. Every advert is written new. `start.py` deals the fact, the woman, the home, the light. Never fill in a ready prompt for a new advert.
3. An advert is about the product, at least two thirds of the words. Only facts from the pack or the page.
4. She never says how long she has used it or what it did for her. No invented reviews, doctors, offers, before and after.
5. Adults only. Never the face of a real person, never the video, face or words of a creator.
6. The voice is never cut or changed. You cannot hear it: ask how it sounds.
7. Look at every frame and at both hands before you hand it over. Say what is not perfect, and which line of the prompt caused it.
8. Never show, copy or ask for keys. Never post anything.

Write in short, simple words. The user is not a programmer.
