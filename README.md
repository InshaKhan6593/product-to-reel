# Adverts for your products

You give a link to a product, you get a finished video advert: an AI woman talks to us while she uses the product, with title, captions and the name at the end.

## Set up once

| | What | How |
|---|---|---|
| 1 | **The Claude app** with a paid Claude plan of your own | claude.com/download. Everything runs in its Code tab |
| 2 | **This folder** on your computer | `git clone` it, or GitHub, "Code", "Download ZIP". Open the folder in the Code tab |
| 3 | **Python 3.12, ffmpeg and a few packages** | write to Claude: **"Set everything up"**. It checks, tells you what is missing and installs it after your yes |
| 4 | **An account at fal.ai with some credit.** It makes the women, the pictures and the video | Claude asks if the connection `fal` from this folder may be used: yes. Then sign in to fal in the browser. In a terminal: `claude`, `/mcp`, `fal`, Authenticate |

**No key is needed.** Never put a key or a password into the chat or into this folder. $5 on fal is enough for the first two adverts.

Not needed, only nice to have: Tein (picture edits a little cheaper, with a key), Apify (many new reels to learn from, with a key), a connector for Meta's Ad Library (without it Claude opens the public website).

## A new product comes in

**1. Write one line:** "Make an advert for this product:" and the link.

Good to have with it: a photo of the open pack, of what comes out, and of the back with the ingredients.

**2. What happens then**

| | Claude | You |
|---|---|---|
| Study | reads the page, the reviews and the pictures, looks what buyers doubt, watches about five running adverts of the same kind | |
| Plan | decides which woman fits the product, writes the script from a prompt that has worked, checks it | |
| Yes or no | shows the woman, the words and the price | **yes or no** |
| Make | product pictures from your photos, the woman, the first picture, the video | |
| Check | every frame, both hands, every word, the brand name | |
| Edit | title, captions, closer views, name and "link below" | |
| Hand over | the finished advert, and what is not perfect | **listen, and say what you think** |

**3. Say what you like and do not like,** in your own words. Claude writes it into `campaigns/lessons.md`, and the next advert follows it.

**Price:** about $1.25 for one advert, about $2.40 when the discount for the video ends (by our notes on 1 January 2027). Studying, writing, checking and editing cost nothing at fal. Claude names the price before every payment.

## Many adverts for one product

"Show me six ideas for this product" is free. Make two or three really different ones, post them with the same money on the same days, and look at three numbers: who still watches after 3 seconds, who clicks, who buys. Tell Claude the numbers, then it makes new openings for the best one.

Brand names in the examples are invented or changed. There are no pictures and no videos in this folder, everything you make stays on your computer.

## Before you post

- Every fact she says is true and may be said in your country. She says nothing about results she had, because she does not exist.
- The AI label of the platform is switched on, and the post says that it is an advert.

## Where things are

| | |
|---|---|
| `campaigns/<brand>/<idea>/` | everything of one advert, `final.mp4` is the finished one |
| `campaigns/lessons.md` | what you said |
| `.claude/skills/product-to-reel/` | what Claude knows: studies of 118 real reels, 93 more videos for the body, 33 running adverts, 53 real women, twelve ready prompts, the problems we had and what solves them |

**Something new from us?** `git pull`. Your own folder `campaigns` stays as it is.
