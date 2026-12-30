# Telling the video model what to do

Muse Video 2 on fal: `meta/muse-video-2/reference-to-video`, 720p, 9:16, 4 to 30 s, $0.04 a second (a discount, look at the price each time). Inputs: `duration`, `resolution`, `aspect_ratio`, `reference_image_urls` in the order of the @Image numbers, `prompt`. Describe her voice. **A new woman gets no voice sample,** only words about her voice. **A woman who comes back** gets her own untouched sound as `reference_audio_urls`, @Audio1: tried twice, it works (Holly, a new beginning for her take, and Ellie in a new room with her 14 s sample: "Yes, that's Ellie"). It takes about 5 to 10 minutes. Never send the same job twice.

Start from a ready prompt (`prompt_library.md`). Only for a prompt written new: copy the block order from `examples/template_natural_take_and_edit.md`, then change woman, room, product and words.

## The blocks, in this order

1. **One line:** real front-camera phone video, length, vertical, who she is and what she is busy with, cuts at which seconds, "always the same place and the same light". **Then the feeling:** "as if she pressed record once. One phone that stands still, the same framing all the time. No zoom, no camera moves, no close-ups cut in." The whole first line is in `unedited.md`.
2. **THE MOST IMPORTANT THING:** she is talking all the time, one long run of talk that goes straight on over every cut, her lips open and close on every word, this is not a voice-over, she tells a friend, she is not presenting.
3. **HOW SHE SITS AND LOOKS:** body and face turned about twenty degrees to one side, head tipped a little, eyes on her hands or away most of the time. HER HANDS ARE NEVER STILL.
4. **REFERENCES:** @Image1 is the exact first frame, with everything to keep. @Image2 is the product sheet: "Take only the product from this picture", the words on the label, "printed on it, they never change".
5. **HOW SHE SPEAKS:** age, city, accent, one word for the mood, "quick ordinary chatting, thoughts joined with and and so, one or two very short stops when she looks at something, small ups and downs, no announcer voice, a bit loud, as if her friend is in the next room, the same loudness from the first word to the last". Quiet room sound under the voice all the time.
6. **SHOTS:** `SHOT 1 | 0.0-3.0s | name`, then **`CAMERA: ...`** (how near, from where, what is sharp, what is not in the picture), then lines `- 0.0 to 1.4 s: what each hand does`, then `NAME says, her mouth clearly moving and never covered: "..."`.
7. **HOW SHE MOVES, LOOK, SOUND, CONTINUITY.**

## When the voice is laid over (body products)

The owner decided it on 26 December 2026 for body lotion, because all real reels we have that show it on the skin do it: her lips stay shut, her own voice tells it. Everything for the face stays live talking, with one exception: the ready prompts `morning_steps` (proven) and `morning_drops`, where the hands work step by step near to the lens.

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

- About 3.5 words a second, 3 when both hands work. A shot is as long as its words or its hands, whichever takes longer. If words and hands do not fit, take words away.
- **One spare second at the end, always** (owner, 30 December 2026: "keep margin of 1 second, for example a video takes 24 seconds, keep the generation time 25"). Add up what words and hands need, then make the video one second longer, 29 + 1 at most. The last line of the last shot is this second: "24.0 to 25.0 s: her last word is over. Nothing new happens, she stays as she is and looks at us calmly, lips together", and she talks "until 24.0 s", not "until the last frame". **Why:** her hands often take longer than planned, but the video still ends on time, so the last sentence got squeezed (Eleni 0.7 s late, Gwen 2 s). Now the spare second gets squeezed. `prompts.py fill` adds it, `preflight.py` stops a prompt without it. It is no excuse for a tight plan: known times of the hands stay as they are. In the edit it is the calm end after her last word (`editing.md`, "The end"). Not tried in a video yet.
- No shot under 1.5 s. At most 14 steps in 30 s. A new hand action every 1 to 2 s.
- **A ready prompt keeps its own 2 to 5 cuts.** For a prompt written new: 0 to 2 cuts in 18 s, one piece lasts 8 to 10 s, one view. The model can do it: Niamh 10 s, Dana 10.8 s in one piece. Inside a piece a line with a time every 1.5 to 2.5 s (`unedited.md`).
- About 3.2 words a second is the middle of the natural ones, with one or two stops of half a second.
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

## Honest and allowed

**Words, titles and the picture itself are claims.** She may show it, say what it is, what is on the pack and what her hands do. How it looks on the skin has to be how the real product looks: if we do not know, we choose another demonstration. How it feels only if the brand says so. She never says that she has used it for weeks, that it healed or changed her skin, or that she is an expert. No before and after. Nothing bad about a real brand. Facts only from the pack or the client's page. The delivery note says that woman and film are made with AI, and that whoever posts it has to switch on the AI label of the platform. Rules differ for own posts and paid adverts and they change: look them up.
