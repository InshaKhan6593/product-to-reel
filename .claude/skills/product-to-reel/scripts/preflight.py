"""Reads a video prompt BEFORE we pay and stops the mistakes we already made. Free.   python preflight.py <PROMPT.md> ...
STOP = we paid for this mistake once, fix it first.  LOOK = check it by eye."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import re, sys
from pathlib import Path

# How long one step really took in our own videos (seconds), measured 25 Dec 2026 from the cuts. See references/applying.md
STEPS = [(r"pulls [^.]*\bring\b", 1.5, "ring off"), (r"take the [^.]*hoop out|earring out", 1.5, "earring off"), (r"clip shut|open the [^.]*clip", 1.5, "claw clip"), (r"pushes [^.]*towards the lens", 1.5, "show a pack"),
    (r"dip into|out of the jar", 1.4, "take some out of a jar"), (r"the same wide patch across the other cheek", 2.7, "clay on both cheeks"), (r"drag a wide thick patch|along her jaw", 1.6, "one patch of clay"), (r"whole forehead", 1.7, "forehead"),
    (r"wipes? [^.]*\bcloth\b", 2.1, "wipe with a cloth"), (r"drops? fall", 2.1, "serum drops"), (r"tube dents", 2.0, "cream out of a tube"), (r"rub her whole face", 2.5, "rub the whole face"), (r"press [^.]*both cheeks", 1.9, "press both cheeks"),
    (r"spatula[^.]*other cheek", 3.4, "balm on both cheeks with a spatula"), (r"pulls them apart", 3.3, "pull sticky palms apart"), (r"peels?\b", 2.7, "peel a patch"), (r"along her bottom lip", 1.5, "lip balm")]
def steps(text):
    found = [(s, n) for pat, s, n in STEPS if re.search(pat, text, re.I)]
    if any(n == "clay on both cheeks" for _, n in found): found = [f for f in found if f[1] != "one patch of clay"]
    return found

def dry_cheeks(lines):
    """Which cheek is rubbed although no product was put there? Goes through the steps in their order, sentence part by sentence part."""
    wet, last, bad = set(), None, []; opp = {"right": "left", "left": "right"}
    GOODS = r"\b(?:drops?|lines?|smears?|zigzag|blobs?|dots?|dabs|stripes?|cream|serum|oil|gel|jelly|balm|lotion|last bit|wet|film|patch|piece|shin(?:e|ing|y))\b"; HAND = r"strok|\brubs?\b|spread|press|glid|slid|smooth|massag|\blands?\b|goes over|hand goes|\blie on both\b"
    for a, b, y in lines:
        for part in re.split(r"[,.;]|\bthen\b", re.sub(r"[Tt]he (?:flat )?(?:hand|fingers|flat fingers of the hand) at the (?:right|left) side(?: of the picture)?|(?:other )?hand at the (?:right|left) side", "the hand", y)):
            both = re.search(r"\bboth (?:her )?cheeks|\beach cheek|\bher cheeks\b|\bcheeks\b", part, re.I); one = re.search(r"\bcheek(?:bone)?\b(?!s)", part, re.I)
            if both: at = {"right", "left"}
            elif one:
                m = re.search(r"cheek(?:bone)?[^,.;]{0,20}\b(right|left) side|\b(right|left)[- ](?:side )?cheek", part, re.I); side = (m[1] or m[2]).lower() if m else None
                if not side and re.search(r"other cheek", part, re.I): side = opp.get(last)
                side = side or last or "right"; at = {side}; last = side
            else: continue
            if re.search(GOODS, part, re.I) or (re.search(r"\b(?:lies?|falls?|sits?|sticks?)\b", part, re.I) and not re.search(r"\b(?:hands?|fingers?|fingertips?|palms?)\b", part, re.I)): wet |= at
            elif re.search(HAND, part, re.I) and wet: bad += [(a, y, s) for s in sorted(at - wet)]; wet |= at
    return bad

def check(path):
    raw = Path(path).read_text(encoding="utf-8"); m = re.search(r"```text\n(.*?)```", raw, re.S); t = m[1] if m else raw; out = []
    stop = lambda w, why: out.append(("STOP", w, why)); look = lambda w, why: out.append(("LOOK", w, why))
    said = re.findall(r'"([^"]+)"', t); body = re.sub(r'"[^"]*"', '""', t); low = re.sub(r"\b(?:not|no|without)(?: an?)? pump\w*|pump-free", "", body.lower()); total = re.search(r"(\d+) seconds", t)
    shots = [(float(a), float(b), x) for a, b, x in re.findall(r"(?:SHOT \d+|THE SHOT) \| ([\d.]+)-([\d.]+)s?[^\n]*\n(.*?)(?=\n(?:SHOT \d|THE SHOT|HOW SHE MOVES)|\Z)", t, re.S)]
    words = lambda s: len(re.findall(r"[A-Za-z']+", s)); quiet = "no talking" in low; edited = bool(re.search(r"^Edited on purpose: *yes", raw, re.M | re.I))
    over = bool(re.search(r"^Voice: *laid over", raw, re.M | re.I))          # body products: her lips stay shut, her own voice lies over the picture, both from the same take (owner, 26 Dec 2026, video.md)
    hush = re.search(r"^Quiet after: *([\d.]+)", raw, re.M); hush = float(hush[1]) if hush else None      # she says one sentence, then only her hands (R113, 27 Dec 2026)
    # time and words
    if not shots: stop("no shots found", "write SHOT 1 | 0.0-4.8s")
    late = 0; brand = (re.search(r'never mirrored: "([^"]+)"', t) or ["", ""])[1].lower().split()[:1]; before = 0      # the brand name needs time (Eleni, 29 Dec 2026: "a wrong name")
    for n, (a, b, x) in enumerate(shots, 1):
        for c, d, y in ([(float(c), float(d), y) for c, d, y in re.findall(r"- ([\d.]+) to ([\d.]+) s: ([^\n]+)", x)] or [(a, b, re.sub(r'"[^"]*"', "", x))]):
            need = steps(y); s = sum(v for v, _ in need)
            if s > d - c + .3: late += s - (d - c); stop(f"shot {n}, {c:g} to {d:g} s: needs about {s:.1f} s, has {d - c:.1f} s", "Nell: " + " + ".join(k for _, k in need) + ". The model gets late, skips steps and mixes the end")
        if quiet or (hush is not None and a >= hush - .05):
            if b - a < 1.45: stop(f"shot {n} is {b - a:.1f} s", "the model skips shots under 1.5 s. Make it calm and cut it shorter ourselves")
            if not re.search(r"\b(hands?|palms?|fingers?|fingertips?|thumb)\b", x): look(f"shot {n} does not say where her hands are", "the model forgets everything after a cut")
            if "no face in the picture" not in low and not re.search(r"\b(hair|clip)\b", x, re.I): look(f"shot {n} does not say how her hair is", "hair goes up and down in this routine")
            continue
        q = [s for s in re.findall(r'(?:says?|talking|keeps talking)[^"\n]*"([^"]+)"', x)]; w = sum(map(words, q)); d = b - a - ("Nothing new happens" in x)          # the spare second at the end is no empty time
        if not q and re.search(r"no words yet", x, re.I): stop(f"shot {n} has no words and is not about the product", "Reel A: the owner did not like the silent door scene. She talks from the first frame"); continue
        if not q: stop(f"shot {n} has no spoken line", "Beth: lips stayed shut when only the hands were described"); continue
        name = bool(brand) and any(re.search(rf"\b{re.escape(brand[0])}\b", s.lower()) for s in q)          # the name is said slowly, so its shot may be emptier
        if d > w / 3.5 + (1.9 if len(shots) == 1 or d > 7 else 1.4) + (.9 if name else 0): stop(f"shot {n}: {w} words in {d:.1f} s, too empty", f"Jess: 2.5 s with nothing to say. Give it about {w / 3.5 + 1:.1f} s")
        if d < w / (3.75 if d >= 7 else 4.1): stop(f"shot {n}: {w} words in {d:.1f} s, too full", "Dana: rushed voice. Morag, 26 Dec 2026: 94 words in 24 s, the model mixed up a sentence. Our good takes have 3.1 to 3.7 words a second")
        if brand and any(re.search(rf"\b{re.escape(brand[0])}\b", s.lower()) for s in q):
            if d < 4 and (d < 2.8 or w / d > 3.3): stop(f"shot {n} says the brand name: {w} words in {d:.1f} s, too little time for it", "Eleni: 7 words in 1.8 s, it came out as 'a wrong name'. Seven takes that say it right have 2.4 to 3.5 words a second around it. Give this shot 3 s or more and 7 words at most")
            elif w / d > 3.4: look(f"shot {n} says the brand name in {w / d:.1f} words a second", "a name that nobody knows breaks first when she hurries, see instructing.md")
            if re.search(r"^Written new", raw, re.M) and (w / d < 2.5 or re.search(r"every syllable|takes her time|\bslowly\b", x, re.I)): stop(f"shot {n} says the brand name: {w} words in {d:.1f} s, too slow", "Jada, owner, 1 January 2027: 'the way she spoke [brand] looked too slow, why?' 7 words in 3.8 s and 'every syllable', she said 2.2 words a second and the rest 3.4. Takes with a right name: 2.4 to 3.5. Plan 2.7 to 3.2 and write 'in her ordinary pace'")
            if before > 3.65: look(f"the shot before the brand name is full, {before:.1f} words a second", "Eleni: brushing took longer than planned, she hurried and the name paid for it")
        before = w / d
        if not re.search(r"\b(hands?|palms?|fingers?|fingertips?)\b", x): look(f"shot {n} does not say where her hands are", "the model forgets everything after a cut")
        if over:
            if not re.search(r"lips (?:stay|are|remain) (?:softly |calmly )?shut", x, re.I): stop(f"shot {n} does not say that her lips stay shut", "the voice is laid over. Without it she starts to talk in the middle, and half of it does not fit. Write: NAME's voice goes on talking over the picture, her lips stay shut: \"...\"")
        elif not re.search(r"mouth", x) : look(f"shot {n} does not mention her mouth", "say: her mouth clearly moving, never covered")
    for w in sorted(set(re.findall(r"\b(?:comes? home|coming home|front door|doorstep|slide off her shoulder|kicks? [^.]{0,20}shoes?|time on her phone)\b", " ".join(x for _, _, x in shots) or t, re.I))): stop(f'"{w}" does not promote the product', "Reel A, owner: do not copy such actions, also when the real reel has them")
    for n, (_, _, x) in enumerate(shots, 1):
        if re.search(r"towards the lens|nearly fills the picture", x) and re.search(r"\b(jar|tube|bottle|pack)\b", x):
            if not re.search(r"upright|straight at its side|the front of the|label", x): look(f"shot {n}: product close-up does not say which side we see", "Reel A: the lid was turned to us. Write: upright, at the height of the lens, we look straight at its side")
            if re.search(r"behind it [^.]*face|behind the (jar|tube|bottle)", x, re.I): look(f"shot {n}: her face behind the product", "Reel A: half a head in the picture. Only wall and clothes behind it")
    if shots and re.search(r"\b(jar|tube|bottle|pump|packs?|sheet)\b", re.sub(r"\bno (product|bottle|jar|tube|pack)s?\b", "", (re.search(r"- [\d.]+ to [\d.]+ s: ([^\n]+)", shots[0][2]) or [0, shots[0][2]])[1]), re.I): look("the product is in her hands on the first frame", "Owner, 25 Dec: only 19 of 63 real talking reels start like that, stories 1 of 12. Fine only if the real reel does it, and not in every video")
    if re.search(r"\bred(der|ness)?\b[^.\n]{0,20}\b(nose|cheeks?|skin)|\bredness\b|blotchy", low): look("redness of her skin is written in the video prompt", "Holly: nose redder than all 31 real creators. The picture shows it already, leave it out")
    if len(re.findall(r"(eyes (are |go )?wide|wide eyes|big eyes)", low)) > 1: look("wide eyes more than once", "Holly: looked like a doll")
    first = " ".join(said_ for _, _, x in shots[:2] for said_ in re.findall(r'(?:says?|talking|keeps talking)[^"\n]*"([^"]+)"', x)); first = " ".join(first.split()[:14]).lower()
    if shots and not quiet and not re.search(r"skin|face|cream|serum|vitamin|clean|wash|balm|lotion|oil|patch|mask|lip|pore|spf|sun|routine|glow|product|bottle|jar|tube|dry|spot|make-?up|moistur", first): look("the first 14 words are not about skin or a product", "Niamh, owner: no one would stop. 15 of 15 talking pins do it in 3 s")
    if shots and not quiet and re.search(r"corners of her mouth|shoulder goes up|shrug|smil|grin|eyes go away|makes? a face|pose", " ".join([l for l in shots[-1][2].splitlines() if l.strip().startswith("- ")][-1:]), re.I): look("the last step is a face or a pose", "Claire, owner: the end looks weird. Her last word, then one quiet second, as she is, lips together (fill adds it)")
    act = " ".join(x for _, _, x in shots).lower()
    if "flip" in low and re.search(r"(hands?|fingers?|she) (turns?|twists?|rotates?|screws?) (it|the (tube|cap))\b", act): stop("a hand turns the tube or the cap, but it is a flip cap", "Rosie, owner: she rotated the cap. Write: fingers around the middle of the tube, nothing is twisted")
    if "flip" in low and re.search(r"\b(flips|opens)\b[^.]{0,30}\b(cap|lid)\b", act): look("she opens the flip cap in the picture", "Rosie: the cap came off. Pin 16 opens it below the picture, after the cut it is open. Real lids are joined by a hinge")
    if shots and re.search(r"(room|bedroom|bathroom)[^.\n]{0,40}much darker", low): look("the room is much darker than she is", "Niamh, owner: no depth. Pins: room light 49 of 100, ours 16. Three layers and a lit next room")
    for n, (a, b, x) in enumerate(shots, 1):
        if not quiet and b - a > 3.2 and re.search(r"\bhands?\b[^.]*\b(waits?|is open beside|stays? still|rests)\b|forgets it", x, re.I) and len(re.findall(r"- [\d.]+ to [\d.]+ s:", x)) < 2: look(f"shot {n}: a hand holds one pose for {b - a:.0f} s", "Niamh, owner: the hand pose lasts too long. Real: at most about 0.6 s. Write a new small hand action every 1.5 to 2.5 s, with times")
    if edited and shots and shots[0][1] - shots[0][0] > 3: look(f"the first picture stays {shots[0][1] - shots[0][0]:.1f} s", "Owner, 25 Dec: too ordinary. In 9 of 9 Pinterest skincare videos the picture changes in the first 3 s, ours had no change until 4.1 s. Cut earlier, or plan a closer view in edit_reel.py")
    # natural: one spot, one talk. 63 real talking reels, 25 Dec 2026, see references/unedited.md
    if shots and not quiet:
        near = [n for n, (_, _, x) in enumerate(shots, 1) if re.search(r"leaned in|leans in|fills (most|almost|nearly)|very close to the lens|little nearer|nearly fills", x, re.I)]
        cam = [(re.search(r"^CAMERA: *(.+)$", x, re.M) or [None, ""])[1].lower() for _, _, x in shots]
        kind = lambda c: "normal" if c.startswith("normal") else next((k for k, p in (("dropper", r"dropper|pipette"), ("skin only", r"only her (cheek|skin)|pores"), ("palm or hand", r"palm|back of her hand|on her hand"), ("into the jar", r"into the|look inside|open jar"), ("pack", r"\b(pack|bottle|tube|jar)\b[^.]*(close|lens|bigger)"), ("side face", r"from the side|side face"), ("near", r"very near|fills? the picture|right up close"), ("further", r"further|waist"), ("low", r"\blow\b")) if re.search(p, c)), "normal")
        V = [kind(c) for c in cam if c]; n = len(set(V)); inside = len(re.findall(r"leans? in|comes nearer|to the lens|turns her (head|cheek|face)", " ".join(x for _, _, x in shots), re.I))
        if not edited:        # owner, 25 Dec: purely talking, feels unedited, looks natural. Numbers from eight natural reels, see unedited.md
            long = max(b - a for a, b, _ in shots); close = [i + 1 for i, c in enumerate(cam) if c and kind(c) != "normal"]; J = " ".join(x for _, _, x in shots) + body
            if len(shots) > 3: stop(f"{len(shots) - 1} cuts", "Owner: must feel unedited. No cut or one, two at most, in the same view")
            elif len(shots) > 2: look("two cuts", "one is better. Is each of them leaving out something dull?")
            if close: stop(f"shot {', '.join(map(str, close))} is another view", "Owner: feels edited. She leans in or brings it to us herself, see camera.md")
            if shots[-1][1] >= 14 and long < 7: look(f"the longest piece is {long:.1f} s", "natural reels: about 10 s")
            if inside < 2: look(f"she comes near or turns {inside} times", "ours sat too still. At least two times in 18 s she leans in, turns or brings something to us, then sits back")
            if not over and not re.search(r"\bnods?\b", low): look("nothing says that her head nods with the words", "natural 14 degrees, ours 8")
            if not re.search(r"pressed record|one long take|single take", low): look("the first line does not say that it is one plain phone recording", "copy the first line from unedited.md")
            for i, (a, b, x) in enumerate(shots, 1):
                T = [(float(c), float(d)) for c, d in re.findall(r"- ([\d.]+) to ([\d.]+) s:", x)]; slow = [t for t in T if t[1] - t[0] > 2.7]
                if not T: look(f"shot {i} has no lines with times", "a long piece without them freezes. A line every 1.5 to 2.5 s")
                elif slow: look(f"shot {i}: one line lasts from {slow[0][0]:g} to {slow[0][1]:g} s", "Niamh: the hand waited. A new small action every 1.5 to 2.5 s")
            if re.search(r"\b(zooms? in|slow push[- ]in|(?:camera|lens) pushes|cut to|close-up of)\b", low): stop("a zoom or a close-up is asked for", "it must feel unedited")
        elif len(V) < len(shots): look(f"{len(shots) - len(V)} of {len(shots)} shots have no CAMERA line", "Owner, 25 Dec: variety of angles. Say how near, from where, what is sharp, what is not in the picture. See camera.md")
        elif n < 3 and len(shots) > 2: look(f"only {n} kinds of view: {', '.join(sorted(set(V)))}", "64 of 84 real reels change the view, 3 kinds in 20 s is the middle")
        elif n > 5: look(f"{n} kinds of view", "too restless. Real: normal view about 80% of the time")
        away = sum(b - a for (a, b, _), c in zip(shots, cam) if c and kind(c) != "normal")
        if edited and V and away > .5 * shots[-1][1]: look(f"{away:.1f} s of {shots[-1][1]:.0f} s are not the normal view", "come home to her face after each close view, or it feels like hard cuts")
        R = re.findall(r"^\|\s*([\d.]+)\s*s?\s*\|([^|]*)\|\s*(skip|new thought|pause out|home|show|next place|nearer)\s*\|([^|]*)\|", raw, re.M | re.I); want = [a for a, _, _ in shots[1:]]
        lost = [t for t in want if not any(abs(float(r[0]) - t) < .06 for r in R)]
        if lost: look(f"no reason written for the cut at {', '.join(f'{t:g} s' for t in lost)}", "Owner, 25 Dec: where to cut and why. Table 'Cut at, On the word, Reason, Why here' above the prompt, reasons in camera.md. No reason, no cut")
        for t, _, why, text in R:
            k = next((i for i, (a, _, _) in enumerate(shots) if abs(a - float(t)) < .06), None); why = why.lower()
            if k is None: look(f"the table has a cut at {t} s that is not in the prompt", "take it out of one of them"); continue
            if len(text.strip()) < 8: look(f"cut at {t} s: 'Why here' is empty", "if you cannot say why, take the cut out")
            if edited and k < len(cam) and cam[k]:
                v = kind(cam[k])
                if why == "home" and v != "normal": look(f"cut at {t} s goes home, but its CAMERA line says {v}", "home is the normal view on her face")
                if why in ("show", "nearer") and v == "normal": look(f"cut at {t} s should {'show something' if why == 'show' else 'come nearer'}, but its CAMERA line is the normal view", "choose a view in camera.md")
        far = [i for i in range(1, len(cam)) if cam[i] and cam[i - 1] and kind(cam[i]) != "normal" and kind(cam[i - 1]) != "normal"]
        if edited and len(far) > 1: look("several close views follow each other", "come home to her face in between, real ones do it in 76%")
        if len(V) == len(shots): print(f"  views: {' > '.join(V)}   moves inside a shot: {inside}")
        L = [" ".join(re.findall(r'(?:says?|talking|keeps talking)[^"\n]*"([^"]+)"', x)).strip() for _, _, x in shots]; W = re.findall(r"[a-z']+", " ".join(L).lower()); S = [len(s.split()) for s in re.split(r"[.?!]", " ".join(L)) if s.split()]
        if len(L) > 2 and sum(s[-1:] in ".?!" for s in L[:-1] if s) > .7 * (len(L) - 1): look("almost every cut comes after a finished line", "real: half of the cuts are in the middle of a sentence. Let one sentence run over the cut")
        fill = sum(w in {"like", "literally", "actually", "honestly", "okay", "ok", "so", "just", "basically", "um", "uh", "oh", "well", "anyway", "yeah", "right", "really"} for w in W)
        if W and 100 * fill / len(W) > 12: look(f"{100 * fill / len(W):.0f} fillers in 100 words", "real: 3 is normal, 11 in the most natural pin")
        if len(S) > 3 and sorted(S)[len(S) // 2] < 8.5: look(f"short sentences, middle {sorted(S)[len(S) // 2]} words", "real: 11. One joke after the other sounds like an advert")
    # patterns that repeat in 29 real reels, counted 25 Dec 2026, see references/applying.md
    if re.search(r"\b(jar|tube|bottle|brush|pack)\b", low):
        if not re.search(r"front to us|straight at its (?:side|front)|upright|bristles to us|label", low): look("no shot says that the front of the product faces us", "54 of 59 real product shots show the front or side, 0 show a closed lid")
        if not re.search(r"from above|lifts? [^.]*\blid\b|dropper|spatula|pump", low): look("no hand comes from above to open or use the product", "14 of 28 real reels: one hand holds, the other opens")
        if not re.search(r"open palm|flat palm|flat hand|into (?:the|her) palm|scoop|spatula|dents?|drops? fall|falls and|wet line|two fingers|lump|string|smear", low): look("no texture moment", "15 of 29 real reels show it going into the open hand")
    # an open pack needs a job. Owner, 26 Dec: she screwed at a bottle that was already open, the dropper was in her other hand
    lines = [(float(a), float(b), y) for _, _, x in shots for a, b, y in re.findall(r"- ([\d.]+) to ([\d.]+) s: ([^\n]+)", x)]; USE = r"drops? (?:land|fall|hang|sit)|squeez|onto her (?:cheek|skin|palm|hand)|dips? into|scoops?|upside down|taps? the (?:jelly|cream|gel)|draws? [^.]*\b(?:line|zigzag)|out of the open|\bball\b[^.]*\b(?:rolls?|lies on)\b"; OPEN = r"\bdropper\b|\bopen (?:bottle|jar|tube|pack)|(?:bottle|jar) is (?:already )?open|\bwithout (?:its |the )?(?:cap|lid)"
    for a, b, y in lines:
        for part in re.split(r"[.;]", y):
            if re.search(r"\b(?:hands?|palms?|fingers?)\b[^,]*\b(?:flies|comes|goes|reach(?:es)?|moves?|shoots?)\b[^,]*\b(?:forward|towards us|to(?:wards)? the lens|at the lens)\b", part, re.I) and not re.search(r"\b(?:tubes?|bottles?|jars?|packs?|dropper|box|cap|brush|roller|stick|patch|drops?|cream|serum|holds?)\b|\{", part, re.I): stop(f"{a:g} s: an empty hand comes to the lens", "Donna, owner, 27 Dec 2026: why was she doing that? A hand moves for the product or for the word she says, acting.md")
    # the pack was not there, and after a cut a hand simply holds it. Right in the brow video, where the hand had left the picture first. Wrong with Jada: both empty hands were still there, no cut was made, the bottle jumped into one (owner, 1 January 2027)
    first = next(((a, y) for a, _, y in lines if re.search(r"\b(?:bottle|jar|tube|tin|box|pack|dropper)\b", y, re.I)), None)
    if first and first[0] > .3 and re.search(r"(?:bottle|jar|tube|tin|box|pack|dropper)[^.;]{0,20}not in the picture until", raw, re.I) and re.search(r"after the cut[^.]*\bhold", first[1], re.I) and not re.search(r"comes? (?:straight )?(?:back )?(?:up|in)\b|brings?\b|from below|from outside", first[1], re.I) and not any(re.search(r"out of the picture", y, re.I) for a, _, y in lines if a < first[0]): stop(f"{first[0]:g} s: the pack is in her hand after the cut, but this hand never left the picture before it", "Jada, 1 January 2027: the bottle jumped into an empty hand. First a line of its own: 'this hand goes down out of the picture'. Or the pack is in the first picture already, or a hand brings it in (instructing.md, 'How the product comes in')")
    # a tiny tip at the lash line: 3 of 3 takes went across the lashes, one onto the eye (1 January 2027). Real women shut the eye
    TIP = lambda y: re.search(r"\b(?:brush|tip|wand|applicator|pen)\b", y, re.I) and re.search(r"lash line|roots? of[^.]*lashes|\blids?\b|eyelid", y, re.I) and re.search(r"\bdraws?\b|\bline\b|touches|goes along", y, re.I)
    for a, b, y in lines:
        if TIP(y) and not re.search(r"\bshuts? (?:this|the|her|one)[^.]*\beye|\beyes?\b[^.]*\b(?:completely|stays?|are|is) shut|\blids?\b[^.]*\bstays? shut", y, re.I): stop(f"{a:g} s: a tiny tip at her lashes, and the eye is not shut", "Martha, 1 January 2027: the brush went through the lashes and onto her eye. Eye completely shut, lid free, one stroke from the outside in, hand away, then the eye opens: applying.md, 'A tiny brush at the lash line'")
    for n, (a, b, x) in enumerate(shots, 1):
        if (no := re.search(r"\b(?:not|never) (?:on|in|at|near|over) (?:the |your |my )?\w+", " ".join(re.findall(r'"([^"]+)"', x)), re.I)):
            at = [y for _, _, y in re.findall(r"- ([\d.]+) to ([\d.]+) s: ([^\n]+)", x)]
            if any(TIP(y) for y in at): stop(f"shot {n}: she says '{no[0]}' while the tip is right there", "Martha: everybody looks, and the picture shows the opposite. She says it before or after, with the product on the back of her hand")
            elif any(re.search(r"strok|\brubs?\b|spread|\bdraws?\b|dabs?\b", y, re.I) for y in at): look(f"shot {n}: she says '{no[0]}' while her hand works", "does the picture show exactly that? If the place is small, say it before or after")
    for a, y, side in dry_cheeks(lines): stop(f"{a:g} s: a hand rubs the cheek at the {side} side, but nothing was put on it", "Bex, owner, 27 Dec 2026: drops on one cheek, and the hand started on the other one. Every place that is rubbed gets its own drop first, applying.md rule 6")
    out_at = next((a for a, _, y in lines if re.search(OPEN, y, re.I) and not re.search(r"are gone|is gone|no dropper", y, re.I)), None); use_at = next((a for a, _, y in lines if re.search(USE, y, re.I)), None)
    if out_at is not None and (use_at is None or use_at - out_at > 1.6): stop(f"the pack is open from {out_at:g} s on, but used " + (f"only at {use_at:g} s" if use_at is not None else "never"), "Fussy: with nothing to do her hands screwed at the open bottle. Real women: shut while she talks, open only for the drop. Shut before a cut, dropper already at her cheek after it")
    for a, b, y in lines:
        if re.search(r"hands? (?:both )?(?:move|talk|wave|play)s?\b[^.]*\b(?:words?|talk|along)", y, re.I) and re.search(r"\b(?:bottle|jar|tube|dropper|cap|lid|pack)\b", y, re.I) and re.search(OPEN, y, re.I): stop(f"{a:g} to {b:g} s: her hands hold an open pack and only 'move with her words'", "Fussy: the model fills the gap with screwing. Give each hand its own job, or let the pack be shut")
    for a, b, y in lines:
        if re.search(r"\b(?:tube|jar|bottle|pack)\b[^.]*\b(?:goes down|is put|puts?|out of the picture)\b", y, re.I) and re.search(r"both (?:flat )?hands", y, re.I): look(f"{a:g} to {b:g} s: the pack goes away and both hands work in the same line", "Queasy: she patted her face with the tube still in her hand. Give putting it away its own line and second, or let a cut do it")
    for n, (_, _, x) in enumerate(shots[:-1], 1):
        if re.search(r'"[^"]*\b(?:it\'s gone|all gone|just skin|clean now)\b[^"]*"', x, re.I) and re.search(RUB if "RUB" in dir() else r"strok|rubs?\b", x, re.I): look(f"shot {n}: she says that it is gone in the same piece in which she rubs it in", "Queasy: green streaks were still there. Say it after the cut")
    # the product is spread where it landed, without a cut in between. Owner, 26 Dec: she does not rub it in properly, see applying.md
    PUT = r"drops? (?:land|fall)|falls? (?:into|onto|on)|stripes? (?:on|across)|dots? (?:on|under)|smears?"; RUB = r"strok|rub\b|rubs|spread|slides?|taps?\b|tapping|pushes? (?:it|them|the)|draws? it out|massag"
    if shots and not quiet and any(re.search(PUT, y, re.I) for _, _, y in lines):
        for n, (a, b, x) in enumerate(shots, 1):
            Y = [(float(p), float(q), y) for p, q, y in re.findall(r"- ([\d.]+) to ([\d.]+) s: ([^\n]+)", x)]; put = next((k for k, l in enumerate(Y) if re.search(PUT, l[2], re.I)), None)
            if put is not None and n < len(shots) and not any(re.search(RUB, l[2], re.I) for l in Y[put:]): stop(f"cut at {b:g} s between the product and the first stroke", "Fussy: the drops were gone after the cut and she only held her cheeks. Drop, fingers and three strokes in one piece, applying.md")
        big = re.search(r"\b(?:fat|huge|big|large|thick|generous|round|whole)\b[^.\n]{0,30}\b(?:blob|dollop|lump|ball|dab|scoop)\b|(?:walnut|cherry|golf ball|gummy)", " ".join(l[2] for l in lines), re.I)
        if big: stop(f"'{big[0]}': too much product, and a fake shape", "Sulk, owner: the amount looks fake, too much. Real women: what sits on the tip of one finger, small uneven dabs, applying.md rule 7")
        # both sides get product before both hands rub. Owner, 26 Dec: she took it with one hand, put it on one cheek, and the other hand and cheek were wet by magic
        SHARE = r"other (?:cheek|side)|both cheeks at|each (?:cheek|side|hand)|cheeks at the same time|one on each|palms? (?:press|rub|meet)|between (?:her|the) (?:palms|hands|fingertips)|(?:splits?|apart|halves|half of it)|same (?:on|for) the (?:other|second)"
        one = next((k for k, l in enumerate(lines) if re.search(r"\b(?:blob|dots?|drops?|stripes?|cream|jelly|gel|serum|balm|lotion)\b[^.]*\b(?:on|onto|across|over)\b[^.]*\bcheek(?:bone)?\b(?!s)", l[2], re.I)), None)
        two = next((k for k, l in enumerate(lines) if one is not None and k >= one and re.search(r"both (?:her )?(?:flat )?(?:hands?|palms?)\b[^.]*\b(?:land|strok|rub|spread|press)", l[2], re.I)), None)
        if two is not None and not any(re.search(SHARE, l[2], re.I) for l in lines[:two]): stop(f"{lines[one][0]:g} s: product on one cheek only, at {lines[two][0]:g} s both hands rub both cheeks", "Sulk, owner: the second hand is dry and the second cheek is wet by magic. Real women: both sides get product first. Split it between both hands, or a dot on each cheek, applying.md")
        rub = sum(b - a for a, b, y in lines if re.search(RUB, y, re.I))
        if rub < 3: stop(f"only {rub:.1f} s in which something is stroked, spread or tapped", "real: 4 to 8 s, five to nine strokes. 'Presses' alone gives hands that lie still")
        elif rub < 4: look(f"{rub:.1f} s of spreading", "real: 4 to 8 s")
        if not re.search(r"lands? (?:flat |exactly |softly )?(?:on|beside|just (?:below|above))|on the (?:drops?|wet|smear|cream|dots?)", " ".join(l[2] for l in lines), re.I): look("nothing says where the fingers land", "Kayla: she rubbed her jaw, the drops were on the cheekbone")
        if not re.search(r"lifts?\b|again|once more|third time", " ".join(l[2] for l in lines), re.I): look("no second stroke", "say: they lift, land again and stroke once more")
        if not re.search(r"shine|smear|film|thinner|see-through", " ".join(l[2] for l in lines), re.I): look("nothing says what is left on the skin after a stroke", "drops, then a smear, then a thin shine")
    # Owner, 26 Dec: no one is going to stop here. hooks.md
    hook = re.search(r"^Hook: *(.+)$", raw, re.M); first_line = next((l[2] for l in lines if l[0] < 1.5), "")
    if shots and not quiet:
        if not hook: stop("no line 'Hook: <pattern> | picture asks \"...\" | words ask \"...\" | answer at <s>' above the prompt", "Fussy: she held a bottle and talked, nobody stops. Seven patterns and the stamp test in hooks.md")
        elif not re.search(r"picture asks.*\?.*words ask.*\?", hook[1], re.I): look("the hook line has no two questions", "what does the picture make me ask, what do the words make me ask")
        elif (m2 := re.search(r"answer at ([\d.]+)", hook[1])) and float(m2[1]) < 6 and re.search(r"what is that|riddle", hook[1], re.I): look(f"the answer comes at {m2[1]} s already", "a riddle is answered late. A doubt or a demonstration may be answered early (hooks.md)")
        if first_line and not re.search(PUT + r"|" + RUB + r"|\bruns?\b|drip|hangs?|peel|stretch|foam|smear|wet|shin[ey]|squash|pull", first_line, re.I): look("in the first 1.5 s nothing happens on her skin and nothing is about to happen", "strong reels 41%, weak ones 21%. A talker needs it even more")
    if shots and not quiet and re.search(r"\bopen (?:bottle|jar|tube)|(?:bottle|jar|tube)[^.]{0,40}\b(?:is|without its cap|already) ?open|without its cap", " ".join(l[2] for l in lines), re.I) and not re.search(r"dropper|\blid\b|spatula|\bcap (?:down|lies|closes)|\bcap of the (?:tube|bottle|jar) lies", " ".join(l[2] for l in lines), re.I): stop("an open pack, but its cap, lid or dropper is nowhere", "Owner, 26 Dec: where is the dropper? Show the dropper in use, or keep the pack shut or out of the picture")
    wear = re.search(r"^Outfit: *([a-z_]+)", raw, re.M)
    if shots and not quiet and not wear: look("no line 'Outfit: <id>, <colour>, because ...' above the prompt", "Owner, 25 Dec: the same repeated outfit every time. Ask outfit.py suggest, see outfits.md")
    elif wear:
        try:
            import csv; W = list(csv.DictReader(open("campaigns/wardrobe.csv", encoding="utf-8")))[-4:]; J = {o["id"]: o for o in __import__("json").loads((Path(__file__).resolve().parents[1] / "references/outfits.json").read_text(encoding="utf-8"))}; o = J.get(wear[1])
            if not o: look(f"outfit {wear[1]} is not in outfits.json", "add it there or choose another")
            elif sum(w["group"] == o["group"] and w["outfit"] != "" for w in W): look(f"{o['group']} again, it was worn in the last four videos", "choose another kind with outfit.py suggest")
        except FileNotFoundError: pass
    if shots and not quiet and not re.search(r"^Room: *[a-z_]+", raw, re.M): look("no line 'Room: <id>, because ...' above the prompt", "three of our women sat in the same dark room. Ask look.py suggest, see rooms.md")
    if late: stop(f"the whole video would be about {late:.1f} s late at the end", "take steps out or make it longer")
    if total and len(shots) > max(4, int(total[1]) / 2.05): stop(f"{len(shots)} shots in {total[1]} s", "Nell: 18 in 30 s was too many. At most 14 or 15 in 30 s")
    for (a, b, _), (c, d, _) in zip(shots, shots[1:]):
        if abs(b - c) > .05: stop(f"gap between shots at {b} and {c}", "times must join")
    if shots and total and abs(shots[-1][1] - float(total[1])) > .05: stop(f"shots end at {shots[-1][1]}, video is {total[1]} s", "times must match")
    # lines that cost us money
    for pat, w, why in [
        (r"only her [^.\n]*\bmoves?\b", '"only her ... moves"', "Holly: lips stayed shut for 9.5 s"), (r"sways? closer", '"sways closer and further"', "Jess slid towards the camera"),
        (r"words run into each other|\bquick, words", '"quick, words run into each other"', "Dana and Katrin: rushed, even voice"), (r"(over|onto|on) that cheek|one cheek only", '"that cheek"', "Jess: sunscreen on one side only"),
        (r"skin (is )?(a little |slightly )?(pink|red)\b", "pink or red skin after a product", "Katrin: eye looked sore"), (r"\b(the|a|her) phone (is|stands|leans|sits)\b", "a phone standing somewhere", "the model draws a phone"),
        (r"\b(pea|bead|dots?)\b", "dot, pea or bead", "Ellie: cream became perfect balls"), (r"\b(glowing|flawless|perfect|beautiful|gorgeous|dewy)\b", "a beauty word", "Imogen: the AI face"), (r"half of her (face|forehead|chin)", "half of her face finished, half bare", "nobody does that: both sides first, then the rest"), (r"copy the audio", '"copy the audio"', "Kayla and Beth: chunky voice"),
        (r"\bappears?\b", '"appears"', "it pops out of nowhere")]:
        if re.search(pat, low): stop(w, why)
    if re.search(r"\b(squeez\w+\b(?! her eyes| her cheeks)|pump(s|ed|ing)?\b(?! (standing|with)))", low) and not re.search(r"\bdents?\b|goes down|pushes? (the pump |it )?down|presses the (white )?pump|already in (her|the) palm|never touched", low): stop("something is squeezed or pumped, but nothing gives way", "Jess: cream flowed out of an unpressed tube. Write the thumb, the dent, and when it stops")
    each = [len(x.split()) for x in re.split(r"[.!?]+", " ".join(said)) if x.strip()]
    if len(each) > 3 and sum(each) / len(each) < 8: stop(f"her sentences have only {sum(each) / len(each):.1f} words, {sum(k <= 4 for k in each)} of {len(each)} have 4 or fewer", "KNEES, 27 Dec 2026: 3.6 words a sentence, the owner heard a robot. 120 real reels: 13.7, the voice the owner loved: 21")
    if any("..." in s or "\u2026" in s for s in said): stop('"..." in her words', "Dana test: half a second of silence")
    if any(re.search(r"\b(for months|for years|cleared|cured|healed|fixed my|removed my|changed my skin)\b", s, re.I) for s in said): stop("a claim she may not make", "no testimonials from an AI person")
    slow = [s for s in re.findall(r"\bslow\w*|\bstretch(?:es|ed) (?:the|one) \w+|\blazy|\bsleepy", low)]
    if len(slow) > 3: stop(f"{len(slow)} slow words", "Holly: 12 slow words, felt slow. At most one thing is slow")
    if quiet:
        if not re.search(r"(lips|mouth) (stays?|are|is) closed", low): stop("nothing says her mouth stays closed", "or she starts talking")
        if not re.search(r"sound:", low): stop("no SOUND line", "the real sounds are half of this style")
    if over:
        if m3 := re.search(r"lips and jaw move|lips (?:open and close|move)|mouth clearly moving|not a voice-?over|talks? (?:to us|to the camera|to a friend)", low): stop(f"'{m3[0]}', but the voice is laid over", "the model gets two orders and does a bit of each. Her lips stay shut, only the voice talks")
        if not re.search(r"same (?:woman|person)|her own voice|own voice", low): stop("nothing says that the voice is hers", "or a stranger speaks, like in an advert. Write: it is NAME's own voice, recorded later in the same room")
        if len(re.findall(r"looks? (?:up )?(?:at|to|into) (?:us|the lens|the camera)", low)) > 2: look("she looks at us more than twice", "R105 and R106: her eyes are on her own arm. Somebody who looks at us with shut lips while a voice talks looks strange")
        if re.search(r"\barm\b", low) and not re.search(r"other arm|both arms|other forearm", low): stop("only one arm gets lotion", "both sides, like on the face")
    for pat, w, why in [(r"most important thing", "no block THE MOST IMPORTANT THING", "it fixed the lips for Beth and Holly"), *([] if over else [(r"lips and jaw move|her lips open and close", "nothing says her lips move", "write: her lips and jaw move with every word")]),
        (r"same distance|nearer and (?:sits|goes|leans) back|^camera:|\ncamera:", "nothing about her distance", "start every shot with a CAMERA line, see camera.md"), (r"between the words|all the time", "no room sound in the pauses", "a pause becomes complete silence"), (r"continuity:", "no CONTINUITY line", "same woman, clothes, room, product count")]:
        if quiet and any(k in w for k in ("lips move", "MOST IMPORTANT", "pauses")): continue
        if not re.search(pat, low): stop(w, why)
    if "@audio1" in low:
        if "do not replay" not in low: stop("voice sample could be replayed", "write: Do not replay this recording")
    elif not quiet and not re.search(r"her voice[^.\n]*\b(old|accent)\b|accent", low): stop("no voice sample and no description of her voice", "write her age, accent and how the voice sounds")
    if re.search(r"nearly blank|flat (face|into the lens)|completely serious", low): look("a blank or flat face", "fine once, not in every shot. Holly's last line had shut lips")
    if re.search(r"\blike (a|an|runny|thick)\b", low): look("a comparison: " + ", ".join(sorted(set(re.findall(r"\blike (?:a|an|runny|thick) \w+", low)))[:4]), "Katrin: 'like a panda' was painted. Better: colour, thickness, how the edge fades")
    for w in re.findall(r'\b[Oo]n "([^"]{6,40})"[^."\n]*\b(?:hands?|fingers?|lift)', t): look(f'a direction quotes her words: "{w}"', "Reel A: she said these words one time too many. Write: in the middle of the line")
    if re.search(r"both (hands|palms|flat)", low) is None: look("both hands never work together", "things for the whole face: both sides, both hands")
    spoken = sum(words(s) for _, _, x in shots for s in re.findall(r'(?:says?|talking|keeps talking)[^"\n]*"([^"]+)"', x))
    print(f"\n{path}\n  {spoken} words, {len(shots)} shots" + (f", {total[1]} s" if total else "") + (", voice laid over" if over else ""))
    for k, w, why in out: print(f"  {k}  {w}\n        {why}")
    n = sum(k == "STOP" for k, _, _ in out); print("  READY TO SHOW" if not n else f"  NOT READY: {n} to fix"); return n
CASES = [(["a thick smear, wiped on without care, lies on her cheek at the right side of the picture. The flat fingers of one hand rub it from the nose to the ear", "flat fingers stroke over the cheek at the left side of the picture"], ["left"]),
    (["one drop falls on her cheek at the right side of the picture and one on her chin", "the flat hand at the right side of the picture lands on the drop on her cheek", "the same flat hand goes over her chin and to the other cheek"], ["left"]),
    (["one drop falls on her cheek", "both flat hands land on both cheeks and rub"], ["left"]), (["one drop on each cheek", "the hand at the right side lands on the drop on the cheek at the left side and spreads it", "it strokes the other cheek"], []),
    (["she looks at us", "the flat hand strokes her cheek, dry skin"], []), (["two small drops lie on the cheek at the left side", "flat fingertips press the drops on this cheek up to her ear"], [])]
if sys.argv[1:] == ["--test"]:          # the mistakes we paid for must be found, good texts must pass
    wrong = [(c, w, g) for c, w in CASES for g in [[s for _, _, s in dry_cheeks([(i, i + 1, y) for i, y in enumerate(c)])]] if g != w]; print("dry_cheeks:", "all right" if not wrong else wrong); sys.exit(bool(wrong))
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); sys.exit(1 if sum(check(p) for p in sys.argv[1:]) else 0)
