# Adverts for skincare and beauty products

**A product, a link, an advert, a reel, a script or an idea: use the skill `product-to-reel`** (`.claude/skills/product-to-reel/SKILL.md`), the part "The proven way". Everything you make goes into `campaigns/<brand>/<idea>/`. Do not change the files of the skill, they come from outside with `git pull`. What the user says about an advert goes into `campaigns/lessons.md`, and you read it before the next one, together with the first table of the skill's `lessons.md`.

**"Set everything up":** run `python .claude/skills/product-to-reel/scripts/setup_check.py`. Say in simple words what is missing. After a yes install it (`requirements.txt`, ffmpeg). Then look if the connection `fal` is there, and explain how to sign in to it. At the end make the test: `prompts.py list` and one example filled with `prompts.py fill` in a folder of its own, free.

## Always

1. State the price before anything is paid, and wait for the yes. Send a video job only once.
2. Study first: the page, the buyers, about five running adverts of the same kind. Then the woman, chosen by what the product needs. Then the script.
3. An advert is about the product, at least two thirds of the words. Only facts from the pack or the page.
4. She never says how long she has used it or what it did for her. No invented reviews, doctors, offers, before and after.
5. Adults only. Never the face of a real person, never the video, face or words of a creator.
6. The voice is never cut or changed. You cannot hear it: ask how it sounds.
7. Look at every frame and at both hands before you hand it over. Say what is not perfect, and which line of the prompt caused it.
8. Never show, copy or ask for keys. Never post anything.

Write in short, simple words. The user is not a programmer.
