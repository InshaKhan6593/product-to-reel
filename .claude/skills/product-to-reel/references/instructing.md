# How to instruct the video model so that it invents less

Contents: Seven reasons why it invents, and what we write · First look at the start picture, then write · How the product comes in and goes out · The state of things, in every small action · A coloured cream that has to go away · Words · What single takes taught us · What may never be left out · What the makers of HappyWan say · Not tried yet, worth a test

The owner, 26 December 2026: "we need to instruct the model very clearly so that it doesn't hallucinate: how the product appears, where it goes, what happens, what is in the frame."

From about 35 videos we paid for, all made with Muse Video 2, and from the guides of the makers. Since 1 January 2027 we use HappyWan, see the part about it below. **It never becomes zero.** The same text gives another video each time, so one good take does not prove a sentence.

**The one idea behind all of it: where we say nothing, it fills the gap with what usually happens.** So look for the gaps, not for nicer words.

## Seven reasons why it invents, and what we write

| Why | What we saw | Write | How sure |
|---|---|---|---|
| **1. A gap** | Cream on one cheek, "both hands rub": suddenly both were wet (Sulk). A bottle and its cap in two hands: she screwed (Fussy) | where everything is, all the time: pack and skin in every line | the gap caused it twice. With both sides named it was right in Kate, Ellie, Morag |
| **2. Two jobs in one line** | "The tube goes down, both hands pat": she patted with the tube in her hand (Kate). Words and fall in one line: it fell too early (Sulk) | one line, one job, its own time. Putting away is a job | right in Morag, where it had its own line |
| **3. No cause** | cream came out of a tube that nobody pressed (Jess). "Appears": it popped up | what makes it happen: which finger, what gives way, from where, when it stops | seen wrong, right after it was written out |
| **4. It paints every word** | "the phone stands": a phone. "Like a panda": a panda. "Dot": perfect balls. The makers say it too: naming what you do not want can bring it | what is there, never what is not there. Colour, thickness, edge | seen wrong four times |
| **5. Too much for the time** | 94 words in 24 s: a mixed-up sentence (Morag). An action of 1.2 s was skipped (Sulk) | 3.1 to 3.7 words a second, 1.5 s or more for each action (one stroke is shorter, about 0.7 s, several strokes are one action) | measured in all good takes |
| **6. A picture beats the text** | the ball of jelly on our sheet was copied one to one (Sulk) | correct the picture first. The sheet shows the real small amount | seen once, right after the sheet was changed |
| **7. Too long** | sudden jumps nobody planned at 5.4 and 24.7 s (Kate, 26 s) | the makers of Muse: about 10 s follows best, longer ones drop actions, add cuts, change the order | their experience, for HappyWan not known |

## First look at the start picture, then write

The owner, 26 December 2026: "when your start frame doesn't have the product and you ask for it to appear, the model makes it up. We need to check the first frame, so that the director knows the product is not in the frame and she brings it from outside."

**The video begins with exactly this picture.** What the text takes for granted and the picture does not show, the model puts there by itself. So before the text goes out, open the finished picture, not the plan of it, and write down four things:

| Look for | Because |
|---|---|
| **The pack:** where, in which hand, or not in the picture | not in the picture means: it can only come in, it cannot stand, lie or be held already |
| **On her skin:** where, how many, how big | the text may only rub what is there. One dab less in the picture is one line less in the text |
| **Her hands:** what each one does, what the edge cuts off | the first movement starts from exactly this pose. A hand we do not see may bring something, a hand we see is empty |
| **Around her:** what stands there, which places are empty | an empty chest of drawers stays empty all the time |

Then go through the text line by line: **where is it at this second, and could it get there from this picture?** Where it does not fit, the text follows the picture. Her words stay, except where they would be untrue: when she says three dots and we see two, one of them has to change before the video, and the owner hears about it.

**Bethan, what went wrong:** the picture showed an empty chest of drawers. The text said "takes the tube from the chest of drawers". One frame later a tube stood there, and she turned far away from us to get it. **What it should have said:** "her free hand goes down below the picture and comes straight back up with the shut lilac tube".

## How the product comes in and goes out

Looked at in all 84 real talking reels, the moment itself eight times a second (`product.comes_in` in `reels.jsonl`). Five are left out: a head over pictures, or an AI advert.

| Of 79 | How it comes in |
|---|---|
| **38** | it is there from the first picture, nearly always in her hand |
| **25** | **a cut, and it is in her hand already.** Nobody sees her fetch it |
| **10** | in one piece, from outside the picture: 5 from the side, 5 from below |
| 1 | from a shelf we see, in a shop |
| 1 | not clear |
| 4 | no product in the first 20 seconds, or only patches that are on already |

**It never lay in the picture unseen before, and she never walks or turns far to get it.** Bringing it in takes **0.2 to 0.4 seconds**: one frame nothing, one frame a blurred thing at the edge, then it is there and still. In most of the ten she goes on talking and looks at us, only two look down at it. It stops beside her chin or in front of her chest.

| Of 20 | How it leaves |
|---|---|
| **17** | **at a cut.** She holds it, cut, both hands are on her face |
| 2 | to the side in 0.3 s, while the other hand goes on |
| 1 | her hand goes down, cut in the middle of the movement |

**Nobody puts it down carefully while we watch.** That is a dull step, and it is what our cuts are for.

**So we have three ways, and each needs its own words:**

1. **It is in the start picture.** Then `edit` in the plan says so and the picture is made with it. Never only in the text.
2. **At the small cut.** The first line after the cut has it in her hand: "the hand at the right side holds it shut and upright beside her chin". No sentence about fetching it. The same for taking it away: before the cut it is in her hand, after it both hands are empty.
3. **In one piece, from outside.** Which hand, from which edge, how fast, where it stops: "the hand at the right side drops below the picture and comes straight back up with the shut tube, quick, it stops beside her chin, her eyes stay on us". It needs a hand that is free in this second.

**How sure:** the counts are from real reels. With our video model the third way was right in Beth's reel (from below, about 0.6 s, a clean tube). **The second works, when the hand has left the picture before the cut.** Right with Eleni (29 December 2026): "this hand goes down out of the picture", cut, the hand at the left side holds the tin beside her chin. Wrong with Jada (1 January 2027): both empty hands were still in the picture, no line sent them away, the model made no cut, and from one picture to the next the bottle was in the empty hand. The owner: "her hands were empty and then suddenly the product appeared". So the hand gets its own line with its own second before the cut. Shortening a prompt? This line stays. `preflight.py` stops it. After the video: look at the hand in the ten pictures before the product is first seen.

## The state of things, in every small action

Three questions, answered each time, also when nothing changes:

1. **The pack:** out of the picture, or in which hand, shut or open, near what.
2. **Her skin:** what lies on her when this action is over: how much, where, how the edge looks. The colour only while it is really there, see "A coloured cream that has to go away".
3. **What each hand does.** A hand without a job gets one.

| | Not | But |
|---|---|---|
| **It has a place we can see** | "the tube lies on the chest of drawers", and in the start picture the chest of drawers is empty: one frame later the tube popped up there (Bethan) | what the text puts into the picture has to be in the start picture. No pack in the start picture means: it comes from a place we do **not** see, or at the cut. See above |
| **It comes in** | "she shows the tube" | "her right hand drops below the picture and comes straight back up with the shut tube, it stops beside her chin", or the cut and it is in her hand |
| **It is there** | "she holds it" | "upright in her right hand, her fingers at the lower end, the label to us, the other hand rests at her collar" |
| **It goes** | "the tube goes away and she pats her cheeks" | "her right hand lowers the tube below the picture and comes back empty." Next line: "both empty hands pat her cheeks" |
| **It changes** | "she rubs it in" | "the stripe breaks up into a thin pale film", then "only a soft shine is left" |
| **It is over** | "it's gone" while she still rubs | the cut, then "it's gone", with clean skin from the first moment |

After a cut the model starts again: say at once what is on her skin and what is in her hands.

## A coloured cream that has to go away

The owner saw it with Beth: she says "there, no green left", and green is on her jaw and beside her nose. Kate had the same. So we laid our four green videos beside their texts and measured the green on the face (share of the face, 2 to 3% at the start in all four):

| | Most green while she rubs | What our text said | Lines that name green, from the first stroke on | At the end of the rubbing |
|---|---|---|---|---|
| **Ellie** | 2.0%, then only less | "a thin pale green smear", then "only a thin natural shine" | 2 | cheeks clean |
| **Kate** | 3.3% | "a thin pale green smear", "gets thinner and thinner" | 5 | streaks, **clean after the cut** |
| **Morag** | 2.6% | "a long pale green streak towards each temple" | not counted | a faint line on her forehead |
| **Beth** | **6.2%, double** | "a **broad** pale green smear **from nose to ear, streaks clearly visible**", said twice | 8 of 9 | green on jaw and nose |

| **Bethan**, the first with the rules below | not measured | "a thin pale green film", "only a hint of colour", clean after the cut | 3 | cheeks nearly clean, **the dab on her forehead untouched, also after the cut** |

**What Bethan taught:** one line of two seconds had two jobs: "fingertips stroke the forehead dab apart, **then** come down and stroke once more over both cheeks". The model did the cheeks and skipped the forehead. The dab stayed for the whole rest, and the cut did not take it away, although the text said "her own even skin colour" there. So **the cut only hides what is nearly gone, it does not remove a dab that nobody rubbed.** With Kate it helped, with Bethan it did not.

**The model paints what stands there.** Our own rule "say after every action what lies on her skin" made us name green eight times. So for a colour that has to go away:

1. **Less after every stroke, never more.** "a thin pale green film" once, then "only a hint of colour", then "a soft shine". Never broad, thick, streaks, from nose to ear.
2. **Name the colour in 3 lines at most** from the first stroke on.
3. **At the end say what is there:** "her own even skin colour with a soft shine". Not "no green".
4. **The small cut comes right before the sentence that says it is gone. Only when the brand has confirmed that it really goes away like that.** The cut helps the video model, it may never promise more than the product does. Not confirmed: show what is known and let her say nothing about the rest. The new part starts with clean skin. While we watch, the model does not get everything away in time.
5. **She shows her cheek near only after this cut.** Before it, we see best what is left.
6. **Every dab gets its own line with its own two seconds:** first the forehead alone, then both cheeks together. Or no dab on the forehead at all: two cheeks are done in one stroke, and nothing can be forgotten.
7. "I push it until it's gone" is a plan and may stand in the rubbing. "There, it's gone" has to be true in the picture.

A clear oil needs none of this, and a mask that stays on may keep its colour.

**Beth's lines, and the same moments written better:**

| Second | What we wrote, green stayed | Better |
|---|---|---|
| 9 to 12 | "push in one long stroke to her ears. After it: a broad pale green smear on each cheek from nose to ear, streaks clearly visible" | "stroke outwards to her ears in one long push, the stripes break up under the fingers. After it: a thin pale green film, less than before" |
| 12 to 14.5 | "land on the smears and begin the same push. After it: thinner pale green smears" | "land on her cheeks again and stroke outwards once more. After it: only a hint of colour, most of it is in her skin" |
| 14.5 to 17 | "push outwards once more. After it: a faint green film with a few streaks low on both cheeks" | "stroke once more, a little lower. After it: a soft shine on both cheeks" |
| 17 to 20 | "go over the jaw streaks one last time. After it: all the cream worked in, no green" | "stroke along her jaw to below her ears. After it: a soft shine on cheeks and jaw" |
| **cut** | there was none here, it was at 12 s | **the small cut, right after "still slow"** |
| 20 to 22 | "There, no green left", she turns her cheek to us | the same words and the same turn, now after the cut: "on her skin: her own even skin colour with a soft shine" |

**How sure:** five videos, one product. The better lines made one video (Bethan): the cheeks got nearly clean and the green never grew, the forgotten forehead spoiled it.

## Words

- Say it in the positive: "her hands are empty", "locked view". A "no" only where it has proved itself: no music, no captions.
- The same thing always has the same name. Not tube, then cream, then product.
- Left and right as we see it in the picture, and always the hand on the side where the thing lies.
- Every sentence she says stands in the text once. Never repeat her words in a direction.
- A reference gets one job: "Use @Image1 as the first frame", "Use @Image2 only for the product".
- With a voice sample keep the words about her voice few: the makers of Muse say that the model follows the words and not the sample.

## What single takes taught us

**Both sides, two hands, one cut** (Tess, 27 December 2026). We wrote: one hand pulls the brush out, "this hand" does one eye, then "the same hand" the other eye. The model let the brush leave at the right side, brought it back at the left side 0.3 s later and did the same eye twice. **For each side say which hand of the picture holds the thing, and put a small cut between the two sides.** Repaired for nothing in the edit: a nearer view hides the jump, the second pass is turned round like in a mirror (`hflip` between two cuts), so it is the other eye. Only where no letters are in the picture, and the sound stays as it is.

**No list of loose facts in one line** (Leah, 27 December 2026). The last shot had 25 words: not a quick fix, the brand says so, one tube, three months, I've started, the name, find it below. The model swapped the words of two sentences: "one [brand] does three months, one tube, find it below". **Length alone is not the reason:** Bex said 58 words in one line and Ruth 38, both clean, but each was one train of thought. Leah had a list of loose facts that fit into each other's place ("one tube does", "[brand]"). Our best guess from one case, not proven. **So: loose facts are not lined up in one line, a number and the brand name do not stand close together, and the name with "find it below" gets its own shot.** What to do with such a take: listen again in three ways, end the reel in the pause before the mistake, name and link as text. The voice itself is not cut.

**The brand name needs time** (Eleni, 29 December 2026). "It's [brand]" came out as "It's" and another word that only sounds like the name. Our first guess was the "It's" in front of it. Wrong: Ellie said the same three words right. Measured in eight takes with three listening programs, words a second around the name:

| | Words a second | The first word of the name |
|---|---|---|
| Seven takes, name right | 2.4 to 3.5 | 0.36 to 0.52 s |
| Eleni, name wrong | **4.2** | **0.30 s** |

**Why she hurried:** a video ends on its last second, whatever happens before. Brushing took 7.1 s and not the 6.4 we had written. So 21 words had to fit into 4.1 s (5 a second), then the name into 1.8 s. The model does not read letter by letter, it makes the sound that usually comes, and a name nobody knows breaks first. One wrong take: a strong hint, no proof.

**So:** 1. the shot with the name lasts 3 s or more and has **2.7 to 3.2 words a second: 9 words in 3 s, 11 in 3.6 s.** Less is wrong too: Jada had 7 words in 3.8 s and the order "slowly, every syllable", said 2.2 words a second after 3.4 in the rest, and the owner heard it at once ("looked too slow, why?"). Write "in her ordinary pace", never "slowly". 2. A job of the hands gets the time it really took last time, not the time we wish. 3. The shot before the name is not full. 4. `preflight.py` stops a hurried name before we pay, `takewords.py` stops a wrong one after it. 5. Said wrong anyway: the reel ends before it, name and "link below" as text, or a new ending of 4 s with her own voice as @Audio1.

## What may never be left out

Learned on 1 January 2027 from three videos with a prompt that had to be cut to 2,000 characters. Face, room, voice and words were as good as with the long one. What was left out of the text was lost, or changed in the middle:

| Left out | What happened |
|---|---|
| a small gold nose ring, it was only in the first picture | there for two shots, gone from the third one to the end |
| "ribbed cap, solid white bottle, not see-through" | frosted glass in one shot, solid white in the other, and small letters that were not the same |
| what the free hand does while the dropper is held | for 0.2 s her fingers held the glass tip |
| "she still holds it" when the dropper leaves | she let it fall |
| her hands go down out of the picture before the cut | no cut, the bottle jumped into an empty hand |
| that she talks **in the applying line itself** | lips shut while her voice goes on, in one video for 13 seconds |

**So each prompt has:** everything small that she wears · what the pack is made of, its cap, and that it is the same one in every shot · a job for each hand in the first second after a cut · who holds a thing until it is out of the picture · in every shot that she speaks on camera, or that her voice is laid over and her lips stay shut.

**The next video had these lines** (not the last one), and nothing jumped, nothing fell, one bottle to the end. A movement that shows the meaning of a word came exactly on that word ("goes apart and stops on the word long").

## What the makers of HappyWan say

From their guide, read on 1 January 2027: [Alibaba Cloud, prompt guide](https://www.alibabacloud.com/help/en/model-studio/happywan-video-generation-prompt-guide). `fill` writes it like this already. **Their words, not our experience yet.**

| They say | In our prompt |
|---|---|
| Each picture gets its job in a sentence: "Use @Image1 as the first frame", and what to keep or to ignore | PERSON and PACK in `common.json` |
| Somebody speaks on camera: who + says + how, then the line in quotation marks. A voice that lies over the picture has to be named as one | the last line of every shot |
| Times for each part, down to 0.1 s, one right after the other without a gap | `SHOT 2 \| 3.8-8.4s`, `- 3.8 to 5.0 s: ...` |
| **Too little in a part: the model improvises. Too much: it hurries, speaks faster, leaves out actions or words** | 3.1 to 3.7 words a second, one job for each line |
| Before each cut compare the two sides: where she is, where she looks, **who holds what** | one line sends the hands out, CONTINUITY |
| What shall not be there is said plainly: "no subtitles, no background music" | SOUND |
| Spoken words in " ", sounds in { }, a sigh or a laugh in < > | we only use " " |

## Not tried yet, worth a test

- **Two parts of about 12 s** instead of one of 24 s, joined at our one small cut. The price is the same, and a repair costs half.
- **A picture of the state after rubbing** as one more reference, so that "clean" looks clean.
- **Fewer "no" and "not".** Our prompts have 20 to 29 of them, the takes with 2 to 4 (Leah, Claire, Rosie) were among the loved ones. That is a hint, not a proof: they were different in many other things too.

**A test is only fair like this:** the same first picture, the same words, one difference, at least two takes of each, mistakes counted by the same list.
