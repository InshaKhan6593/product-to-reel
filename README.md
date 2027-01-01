# Adverts for your products

You give a link to a product, you get a finished video advert: an AI woman talks to us while she uses the product, with title, captions and the name at the end.

**This is a fresh start.** In this folder is what Claude knows, not what we made with it: no finished videos, no scripts, no women. Everything you make is your own.

## Set up once

| | What | How |
|---|---|---|
| 1 | **The Claude app** with a paid Claude plan of your own | claude.com/download. Everything runs in its Code tab |
| 2 | **This folder** on your computer | `git clone` it, or GitHub, "Code", "Download ZIP". Open the folder in the Code tab |
| 3 | **Python 3.12, ffmpeg and a few packages** | write to Claude: **"Set everything up"**. It checks, tells you what is missing and installs it after your yes |
| 4 | **An account at fal.ai with some credit.** It makes the women, the pictures and the video | Claude asks if the connection `fal` from this folder may be used: yes. Then sign in to fal in the browser. In a terminal: `claude`, `/mcp`, `fal`, Authenticate |

**No key is needed.** Never put a key or a password into the chat.

Not needed, only nice to have: an Apify key, to find more real reels to learn from. Claude says when that would help and what it costs.

## The products that are studied already

The facts and the product sheets are here, so nobody has to study or pay for them twice:

| Product | Folder in `products/` |
|---|---|
| Lab Twist, 20 % vitamin C serum | `serenity-hue-vitamin-c-serum` |
| Peptide Snowlift eye serum | `serenity-hue-eye-serum` |
| Peptide lash serum | `serenity-hue-lash-serum` |
| Brow Lamination Clay | `serenity-hue-brow-clay` |

Just write: **"Make an advert for the eye serum"**. Another product? "Make an advert for this product:" and the link. Good to have with it: a photo of the open pack, of what comes out, and of the back with the ingredients.

## What happens then

| | Claude | You |
|---|---|---|
| Study, only for a new product | reads the page, the reviews and the pictures, looks what buyers doubt, watches about five running adverts of the same kind | |
| Plan | chance draws one fact, a woman, a home and a light, and the advert is written new out of them. So yours is never the one somebody else has | |
| Yes or no | tells you the idea, the words and the price | **yes or no** |
| Make | her photo, the first picture, the video. You see the first picture before the video is paid | **yes or no** |
| Check | every frame, both hands, every word, the brand name | |
| Edit | title, captions, closer views, name and "link below" | |
| Hand over | the finished advert, and what is not perfect | **listen, and say what you think** |

**Say what you like and do not like,** in your own words. Claude writes it into `campaigns/lessons.md`, and the next advert follows it. Claude cannot hear: only you know how the voice sounds.

**Price, looked up on 1 January 2027:** about $1.35 for one advert of 25 seconds. The video has a discount on that day, without it about $2.60. Claude looks the price up and names it before every payment. Studying, writing, checking and editing cost nothing at fal.

**New since 1 January 2027: the video is made with HappyWan.** We have not made one with it ourselves yet, all our experience comes from another model. So look at your first video very carefully.

## Many adverts for one product

"Show me three different ideas for this product" is free. Make two or three really different ones, post them with the same money on the same days, and look at three numbers: who still watches after 3 seconds, who clicks, who buys. Tell Claude the numbers, then it makes new openings for the best one.

## Before you post

- Every fact she says is true and may be said in your country. She says nothing about results she had, because she does not exist.
- The AI label of the platform is switched on, and the post says that it is an advert.

## Where things are

| | |
|---|---|
| `campaigns/<brand>/<idea>/` | everything of one advert, `final.mp4` is the finished one |
| `campaigns/lessons.md` | what you said |
| `made/INDEX.html` | all your adverts on one page, comes by itself |
| `products/<name>/` | the study and the product sheet of each product |
| `.claude/skills/product-to-reel/` | what Claude knows: 241 real openings, 118 real reels taken apart, 93 more videos for the body, 33 running adverts, 53 real women, 12 ready prompts as patterns, and the problems one runs into with what solves them |

**Something new from us?** Write "git pull". Your adverts and what you learned stay as they are. Names like Kate or Ellie on the pages of the skill are our test videos: they only explain where a rule comes from.
