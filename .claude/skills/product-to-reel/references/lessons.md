# Problems we had, and what solves them

Read this table before every job. It holds what goes wrong in general. **What was said about your own videos stands in `campaigns/lessons.md` of the working folder:** after every video one line at the top, in the words of the owner or client, with what follows from it. Is it a new kind of problem? Then it belongs here too. No rule from a guess: only somebody's words or something measured. When two rules do not agree, the newer one wins, and the old line is changed.

Nearly every one came from a line in **our** prompt. So when something is wrong: find the line first, then correct the line, the ready prompt it stands in, and the check.

| What one sees or hears | Why it happened | What solves it | What stops it |
|---|---|---|---|
| **Same scripts, same first pictures** ("repeated hook frames", at a friend's too) | finished scripts stood here as examples, ready prompts were filled in like forms, nothing remembered what was made | five looks before every advert, everything written new, the ready prompts only as a pattern (`memory.md`) | `made.py check`, called by `prompts.py fill` |
| **Faces hard, uneven, old** | words for bones and "crooked" in our prompts | soft words, one thing of her own. Or a woman whose picture is ready (`people.md`) | `made.py check` |
| **No depth, a plain wall** | "behind her only a plain wall" | three distances (`rooms.md`, "Depth") | looking at it |
| **Nobody sees why to buy it** (brow gel on a woman without brows) | we chose her by age and mood | cast her for the product: she has what it works on, seen at once, somebody one wants to look like or somebody like me. Best: one side done, one not (`people.md`) | `prompts.py` wants the line `cast` |
| **The brand name is spoken wrong** ("a wrong name") | the last shot had 2 s, and a job before it took longer than planned, she hurried | the name gets 3 s or more at 2.7 to 3.2 words a second, slower sounds just as wrong, a job of the hands the time it really takes (`instructing.md`) | `preflight.py` before we pay, `takewords.py` after |
| **The last sentence is mixed up** | five loose facts in one line, number and name close together | one thought in a line, the name in its own shot (`instructing.md`) | reading it aloud |
| **The ad is not about the product** (husband, beard) | we told a story | two thirds of the words about the product, it comes within about 4 s (`selling.md`) | `share.py` |
| **She rubs where nothing was put** | "goes to the other cheek", and there was no drop | product on every place first, then the hand (`applying.md`) | `preflight.py` |
| **She does the same eye twice** | "the same hand" for both sides | one hand of the picture for each side, a small cut between (`instructing.md`) | looking at the hands, second by second |
| **An empty hand comes to the lens** | a move copied from a real reel without its reason | every movement has a reason we can see (`acting.md`) | `preflight.py` |
| **The product appears out of nothing,** or jumps into an empty hand | the text spoke of a thing that is not in the first picture, or her empty hands were still there at the cut | open the finished picture, then write. Her hands go down out of the picture, cut, it is in her hand. Or a hand brings it (`instructing.md`) | `preflight.py`, looking at the hand before the product comes |
| **Her lips stay shut while we hear her** | that she talks stood only once at the top, not where her hands put the product on | in every shot: she says on camera, or the voice is laid over on purpose (`video.md`) | `prompts.py fill` writes it, looking at her mouth in the applying |
| **Something small is gone in the middle** (nose ring, the bottle looks different) | it was only in the picture, not in the text | `instructing.md`, "What may never be left out" | looking at every frame |
| **An arm without a hand, or a third one** | two lines said different things about the same arm | both arms, both hands, always in the same order (`hooks.md`, "The pose in words") | `made.py check`, `hookpose.py` counts hands |
| **Always the same dark room** | "a little darker than she is" | `start.py` deals home, light and view, the brightness is said in words (`rooms.md`) | `made.py check` measures the room |
| **Letters on the pack are wrong** | the picture model writes small letters badly | the client's own photo, cut out: `sheet.py`, free | comparing every letter |
| **Bottle, dropper or drops have the wrong size** | the video copies the sheet one to one | true sizes in cm, all in one scale (`sheet.py`, `people.md`) | looking at the sheet |
| **She looks like AI:** pale, red, painted | words like pores, blush, strong, bushy are painted thick | few calm words about light and colour (`people.md`). Brows or lashes in an exact state: one edit makes them | `look.py check`, `realcheck.py` |
| **The pose does not fit her** (knee pulled up at 52) | taken over from a younger woman | ask how she would really sit there (`people.md`) | looking at her |
| **The voice sounds like a robot** | scraps of three words, "short gaps" | whole sentences that run on (`unedited.md`) | `preflight.py`, `talkcheck.py` |
| **The first picture is odd or a comedy** | our own invention, no real reel starts like that | a calm face, the odd thing is on the skin. Name the real reel first (`hooks.md`) | `hookpose.py` |
| **The text looks fake, the reel looks unedited or broken off** | yellow letters, no zooms, a cut right after the last word | plain white like typed in the app, a few closer views, let her finish (`editing.md`, style `native`) | `edit_reel.py` |
| **All ads look alike** | only the words were new | another buyer, reason, woman, room and temper (`variations.md`) | `different.py`, `outfit.py` |
| **The video model says no** | its safety filter, often no reason given | never the same text again, change it really, ask first | |

Two habits behind all of it: **look at real reels and running adverts before you write a rule or a picture** ("I don't want to work on assumptions"), and **where the prompt says nothing, the model invents.**
