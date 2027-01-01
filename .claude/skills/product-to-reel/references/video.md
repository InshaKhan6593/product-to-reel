# Telling the video model what to do

**HappyWan on fal** (owner, 1 January 2027): `alibaba/happy-wan/reference-to-video`. `fill` writes the whole order into `VIDEO_JOB.json`, only the two picture links are put in: first picture, then product sheet. **Send exactly this order.** Without `resolution` the service makes 1080p for double the price, without `aspect_ratio` it guesses the format. It takes 2 to 45 s and 25,000 characters, so nothing of our prompt is left out. All settings stand in one place, `prompts/video_model.json`.

**We have not made a video with it yet.** Everything measured on these pages comes from Muse Video 2 (until 1 January 2027). The form of the prompt is the same, the makers of HappyWan describe it nearly word for word like ours (`instructing.md`, "What the makers of HappyWan say"). So look at the first takes twice as carefully: lips while she applies, hands after a cut, the label, the brand name. What is different is written here.

Describe her voice. **A new woman gets no voice sample,** only words about her voice. **A woman who comes back** gets her own untouched sound as `reference_audio_urls`, @Audio1: tried twice, it works (Holly, a new beginning for her take, and Ellie in a new room with her 14 s sample: "Yes, that's Ellie"). Never send the same job twice.

`prompts.py fill` puts the blocks below together from the plan in `values.json`. What you write are the shots: read two ready prompts first to see how exact they are (`prompt_library.md`).

## The blocks, in this order

1. **One line:** real front-camera phone video, length, vertical, who she is and what she is busy with, cuts at which seconds, "always the same place and the same light". **Then the feeling:** "as if she pressed record once. One phone that stands still, the same framing all the time. No zoom, no camera moves, no close-ups cut in." The whole first line is in `unedited.md`.
2. **THE MOST IMPORTANT THING:** she is talking all the time, one long run of talk that goes straight on over every cut, her lips open and close on every word, this is not a voice-over, she tells a friend, she is not presenting.
3. **HOW SHE SITS AND LOOKS:** body and face turned about twenty degrees to one side, head tipped a little, eyes on her hands or away most of the time. HER HANDS ARE NEVER STILL.
4. **REFERENCES:** "Use @Image1 as the first frame", with everything to keep. "Use @Image2 only for the product", the words on the label, "printed on it, they never change", "the same one in every shot".
5. **HOW SHE SPEAKS:** age, city, accent, one word for the mood, "quick ordinary chatting, thoughts joined with and and so, one or two very short stops when she looks at something, small ups and downs, no announcer voice, a bit loud, as if her friend is in the next room, the same loudness from the first word to the last". Quiet room sound under the voice all the time.
6. **SHOTS:** `SHOT 1 | 0.0-3.0s | name`, then **`CAMERA: ...`** (how near, from where, what is sharp, what is not in the picture), then lines `- 0.0 to 1.4 s: what each hand does`, then `NAME says on camera, her mouth clearly moving and never covered: "..."`. **This line stands in every shot, above all where her hands put the product on.** Said only once at the top, her lips stayed shut during the whole applying (Tamsin, in parts Jada, 1 January 2027).
7. **HOW SHE MOVES, LOOK, SOUND, CONTINUITY.**

## When the voice is laid over (body products)

The owner decided it on 26 December 2026 for body lotion, because all real reels we have that show it on the skin do it: her lips stay shut, her own voice tells it. The face talks live. Her voice laid over while she applies is right for the face too, when it is planned: `start.py --voice laid-over`, like the ready prompts `morning_steps` (proven) and `morning_drops`. What is wrong is half of each by chance.

**Picture and voice come out of one take.** The video model makes both, so nobody needs a second voice tool and nobody cuts or changes the sound. We know that it can: in a face reel her lips stayed shut for 9.5 s while her voice went on, there by mistake (Holly, 25 December 2026). On purpose it worked at the first try: lips shut in all 288 frames (Jo, 26 December 2026).

| Where | Write |
|---|---|
| above the prompt | `Voice: laid over, in the same take.` Then `preflight.py` checks the other way round |
| THE MOST IMPORTANT THING | the voice is laid over the picture. NAME's lips stay shut from the first frame to the last, calm and relaxed, she is busy with her arms. It is NAME's own voice, recorded later in the same room, one long run of talk that goes straight on over the cut. Nobody speaks in the picture |
| instead of HOW SHE SPEAKS | HOW THE VOICE SOUNDS: age, accent, mood, as if she tells it to a friend on the phone |
| under every shot | `NAME's voice goes on talking over the picture, her lips stay shut: "..."` |
| SOUND | her own voice close and calm, under it soft strokes on skin and the room, all the time |

- **Leave out** everything that makes her speak: "lips and jaw move", "mouth clearly moving", "this is not a voice-over", "her head nods with the words". Two orders give half of each.
- **Eyes on her own arm.** She looks at us at most twice, on the sentence that counts. Shut lips and a long look into the lens feel strange.
- **Picture and word meet on purpose:** she says "two strokes later it's just shine" while the second stroke happens. That is the strength of this form, so plan the seconds from the words.
- **Whole, flowing sentences.** Real women have about 14 words in a sentence, the voice the owner loved 21. Counting and scraps ("One. All the way up.") come out as a robot. Never write "short gaps between the sentences" or "few words".
- **Not faster than 3.75 words a second,** although real ones reach 5. Above that our model mixes up words.
- After the take: `reels.py look take.mp4 <folder>` says how often her lips move. Under 0.7 a second is right.

**When she counts or names a step, count her hands** (first laid-over video, 26 December 2026: she said two and stroked three times). Write the number as a fact ("exactly two strokes on this arm"), and say where the hand is in between ("the hand waits at the edge of the picture"). A hand that comes back too early strokes again. Give the first word a third of a second of quiet before it, a word at 0.0 s comes out unclear.

**With shut lips the picture can be repaired for free, the voice stays untouched:** look a little longer at one place, leave out a move, let the step nearer cover the join. Keep the length, so every word stays where it was. Do it only so that the picture shows what the product really does, never to make it look better than it is.

## Numbers

**Last known prices, looked up on 1 January 2027. Ask the service with exactly your order before you name one:**

| | Price |
|---|---|
| Video, HappyWan, 720p | $0.05 a second with the discount of this day, 25 s are $1.25. Without it $0.10, 25 s are $2.50. Nobody says how long the discount lasts |
| A new woman, Krea 3 | $0.03 |
| One edit, Seedream 5.5 | $0.042 with one picture, $0.054 with two |
| **An advert with a new woman** | **about $1.35, without the discount about $2.60** |

This is the only place with prices. Other pages point here.

- **3.1 to 3.7 words a second,** in the applying nearer to 3.1, with one or two stops of half a second. More than 3.75 is stopped. The shot with the brand name 2.7 to 3.2. A shot is as long as its words or its hands, whichever takes longer. One spare second comes after the last word, `fill` adds it. If words and hands do not fit, take words away.
- No shot under 1.5 s, whole seconds for the whole video. At most 14 steps in 30 s. A new hand action every 1 to 2 s.
- **Cuts:** the approved videos have 2 to 5 in 24 s, each with a reason. With no reason 0 to 2 in 18 s, one piece lasts 8 to 10 s, one view. The model can do it: Niamh 10 s, Dana 10.8 s in one piece. Inside a piece a line with a time every 1.5 to 2.5 s (`unedited.md`).
- 18 and 25 seconds both worked on the first try. 22 to 28 leaves room for the product facts.
- **What must happen at the very end needs its own time:** first her last words, then a line of its own, "only after her last word it falls", at least 1.5 s. In the jelly reel it fell before she had spoken.
- **The model copies the texture on the product sheet one to one,** shape and size. Look at the sheet as if it already lay on her cheek.

## Putting the product on

**The whole page `applying.md` is about this.** In short: product, fingers and three strokes in one piece without a cut, the fingers land on the product, and we say what is left after each stroke.

- **Both sides first, then both hands rub.** Nobody finishes one cheek and leaves the other.
- The pack is put away in a cut, so that both hands are free. Say where it is in every shot.
- **The life of a pack, like real women do it:** *shut* while she talks and shows it, *open* only for the moment it is used, the drop comes within a second, then it is *shut or gone*. It is never open for no reason, and an open bottle is never waved around.
- **Never open a pack in the picture.** Shut before the cut. After the cut it is open and the dropper is **already at her cheek**, not somewhere in the air. A flip cap has a hinge, nobody twists it.
- **Say where the cap is in every shot,** and that the other hand does not touch the neck: "The bottle stays shut, nothing is turned or opened, her two hands do not meet." Without it the model screws, because that is what hands usually do with a bottle and a cap.
- **Two things that belong together need two jobs.** Never "both hands move with her words" while they hold a bottle and its cap.
- Something is pressed: say which finger, what dents or goes down, and when it stops.
- **Dropper (worked with Kayla):** "Her fingers hold the dropper by its rubber top just above the cheek at the right side of the picture. She squeezes the rubber top, three thin clear drops land on her cheekbone and run down in uneven wet lines." In the same shot, without a cut: the hand with the dropper goes down, the fingertips of the other hand land on the wet lines and push them back up, three strokes. Then a flat palm presses. (Kayla had a cut there, `applying.md` says why not to do that again.)
- Ask for little: thin, soft edges, see-through. Say it again after the cut: what is on her skin, where, how much.
- Rubbing gets 4 s or more. Her mouth stays free: "both hands come from the sides, elbows out".
- After it the skin has a moving shine: "as she turns, the light catches a small part of the curved cheek".

## Words that cost us money

| Not | But |
|---|---|
| "only her hands move" | Her lips stay shut. "Her lips and jaw move with every word" |
| "the phone stands on the table" | It paints a phone. "Filmed from low and close, no zoom, no camera moves" |
| "full normal volume" | Too quiet. "A bit loud, as if her friend is in the next room" |
| "her hand waits" | It freezes for 8 s. A new small action with times |
| "red cheeks, pink skin after it" | Sore, looks like AI |
| "like a panda", "like water" | It paints the comparison. Colour, thickness, how the edge fades |
| "..." in her words | A hole of silence |
| A smile, shrug or look as the last step | She talks and works, her hands finish about one second after the last word, the edit stops there |
| Words of her line quoted in a stage direction | She says them twice. "In the middle of the line" |
| "holds the open bottle, the other hand holds the dropper, both hands move with her words" | She screwed at the open bottle for 1.5 s, the cap in her other hand. Bottle shut, one free hand that talks |
| A thing on the other side of the table | Her arm crosses the picture. Take the hand of that side |

`python <skill>/scripts/preflight.py PROMPT.md` finds most of these. STOP must be fixed, LOOK is for your eyes.

## Making one part new

Planned on 26 December 2026, not tried yet, so say that. Find two quiet places in the sound before and after the mistake, so that no word is cut. The first picture of the new part is a sharp frame of the take right there. Write a prompt for this part only, with the same woman, room and light, and give her own untouched sound as @Audio1 ("only how her voice sounds, do not replay this recording"). Join picture and sound at the quiet places without changing the sound, then plan the edit again. If the mistake is only that words and picture do not fit, first try whether a big word on the screen makes a joke of it, that is free (she said "still not falling" while it fell, and a big "it fell." made it funny).

## Honest and allowed

**Words, titles and the picture itself are claims.** She may show it, say what it is, what is on the pack and what her hands do. How it looks on the skin has to be how the real product looks: if we do not know, we choose another demonstration. How it feels only if the brand says so. She never says that she has used it for weeks, that it healed or changed her skin, or that she is an expert. No before and after. Nothing bad about a real brand. Facts only from the pack or the client's page. The delivery note says that woman and film are made with AI, and that whoever posts it has to switch on the AI label of the platform. Rules differ for own posts and paid adverts and they change: look them up.
