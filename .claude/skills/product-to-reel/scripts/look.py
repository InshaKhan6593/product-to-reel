"""Who is she, where does she film and how is she styled? Writes the whole prompt for the picture of a new woman (Krea 3). Free.

  THE FORM THE OWNER APPROVED ON 26 DECEMBER 2026 ("yes she looks", "yes, like this"):
  python look.py write --who "white English woman of 38" --does "She strokes along her own forearm and looks down at it, lids half lowered, lips shut" \
        --hair "A dark green towel is wrapped round her wet hair" --wear "a cotton strap top" --light "<the SAY sentence of setting.py suggest>" [--when "in the evening"] [--face "..."] [--n 3]
        without --face it describes a different face for each of the n women
  python look.py check "<the prompt>"                            knows both forms, stops words that went wrong, says what is missing

  The older form, a calm woman who looks at us in even light (the parked app still uses it). Room, hair, nails, jewellery that we did not have lately:

  python look.py suggest --time evening --who "white British woman in her late 20s" --hair "dark blonde" --wear "a grey zip hoodie over a black top" [--n 3]
  python look.py check "<the prompt>"                            stops words that gave us bad skin, and says what is missing
  python look.py log <video name> <room id> <hair id>            after the owner said yes to the picture
  python look.py worn

The clothes come from outfit.py. Rooms and looks: references/rooms.json, why: references/rooms.md. The memory is campaigns/looks.csv in the working folder."""
import argparse, csv, json, random, re, sys
from datetime import date
from pathlib import Path
A = json.loads((Path(__file__).resolve().parents[1] / "references/rooms.json").read_text(encoding="utf-8")); F = Path("campaigns/looks.csv"); G = {r["id"]: r["group"] for r in A["rooms"]}
def worn(): return list(csv.DictReader(F.open(encoding="utf-8"))) if F.exists() else []
BAD = [(r"(?i)between two words|middle of a word|mid-?word|mouth (?:is |wide )?open|eyebrow (?:is )?(?:up|raised|high)|raised eyebrow|\bamused|surpris|shocked|funny|grimac|laughing", "comedy face (owner, 26 Dec 2026). Calm pose: lips just apart, brows level, see hooks.md"), (r"\bpores?\b|blemish|fine lines|wrinkl|age spots|sun spots|shadows under|eye bags", "Krea paints it thick: patches, tired skin. Write 'clear even skin'"), (r"\bblush\b|rosy|\bredness\b|pink (on|cheeks|nose)|flushed", "red cheeks. Leave cheeks out"), (r"lip balm|lip ?gloss|lipstick|satin .{0,8}lips|mascara|contour", "each named make-up item is painted thick. One short phrase is enough"),
       (r"empty wall above|\bdim\b|dark room|low[- ]contrast", "dark, green picture with too much ceiling"), (r"(bedside|table|wicker|floor|kitchen) lamp|lamp (right )?beside|brightest part", "two lights: yellow room, white face, she looks cut out. One light for face and room"), (r"very close to the camera|fills most of", "stretched face, big hand. Arm's length"), (r"\bmirror\b", "her back is missing in the mirror"), (r"family photo|photos? of|framed photo", "broken little faces in the frame"), (r"skincam_ugc", "word of the old trained model"), (r"\b(beautiful|gorgeous|stunning|flawless|perfect|pretty|influencer)\b", "no beauty words"), (r"phone (propped|standing|on the)", "a phone appears in the picture"), (r"\b(serum|cream jar|bottle in her hand|dropper)\b", "no product here, it comes with the Seedream edit")]
NEED = [(r"^An ordinary phone video", "the first sentence says what the picture is: 'An ordinary phone video that a skincare creator filmed of herself ...'"), (r"\bclear (even|healthy) skin", "'clear even skin'"), (r"make-up", "the short make-up phrase"), (r"in the same way", "one light: 'falls on her face and on the room in the same way'"), (r"Front camera", "where the camera is"), (r"No text", "'No text.'")]
NEG = "{light}people in the background, mirror, blotchy skin, red cheeks, deep wrinkles, heavy blush, false lashes, plastic skin, airbrushed, studio photo, showroom, {dark}{pack}phone, text, logo"
LIGHT = {"evening": "One warm ceiling light falls on her face and on the room in the same way, her skin has the same warm evening colour as the walls.", "day": "No lamp switched on. One soft daylight from a window in front of her falls on her face and on the room in the same way."}
# ---------- the approved form: her own face, colours that fade, a real light
FACE = {"shape": ["A short round face with full cheeks and a small round chin", "A heart-shaped face with wide cheekbones and a narrow chin", "A broad square face with soft cheeks", "A soft oval face with a rounded jaw and a small dimple in the chin", "A wide face with flat cheekbones and a short chin", "A narrow face with high cheekbones and a straight jaw", "A round face with a strong jaw and soft skin under the chin"],
        "nose": ["a short wide nose", "a straight nose with a soft round tip", "a strong slightly bent nose", "a small upturned nose", "a long straight nose", "a broad soft nose tip"],
        "eyes": ["hooded dark brown eyes", "dark grey-blue eyes", "very dark eyes set wide apart", "brown eyes with heavy lids", "deep-set dark blue eyes", "narrow dark hazel eyes", "large dark brown eyes with tired lids"],          # real ones are darker than ours were
        "brows": ["her own light brown brows", "straight dark brows", "thin arched brows", "thick straight brows", "pale brows, a bit untidy"],
        "lips": ["full lips in a quiet pink", "a wide mouth with a fuller lower lip", "small full lips in a dusty pink", "thin upper lip and soft full lower lip", "full lips in a brownish pink"]}
FADE = "Her forehead and chin are paler, her cheeks and nose a little warmer, the colours fade softly into each other."
NEG_NEW = "studio photo, showroom, plants, books, picture frames, overexposed, porcelain skin, airbrushed, sharp lashes, forehead lines, raised eyebrows, big smile, wide eyes, light green eyes, looking at the camera, lamp, light bulb, mirror, bottle, jar, tube, phone, text, logo"
NEW = r"^A paused frame of an ordinary phone video"
BAD_NEW = [(r"\b(?:weak|dim|faint)\b[^.]*\blight\b|light is (?:weak|dim|faint)|in the shade\b(?! and clearly)|nothing (?:in the picture )?is bright", "Krea takes it literally, the picture gets almost black. Her face is normally bright, only the room is dark"), (r"(?:light|lamp|bulb) (?:stands|is standing|hangs|sits) (?:right )?(?:in front|before|beside)", "a lamp that is named gets painted. Write that the light comes from the front and that the lamp is not in the picture"),
           (r"\bgolden\b", "the walls get orange. Write 'a quiet yellow brown, not orange'"), (r"clear,? (?:even|healthy)|even skin|one (?:warm )?(?:pinkish )?colour", "one coat of paint. Real cheeks and nose are redder than the forehead"), (r"\bin the same way\b|same light everywhere", "even light is what made our women look AI"), (r"looks? (?:steadily |straight )?(?:into|at) (?:the camera|us|the lens)(?<!not look at the camera)", "she is busy and looks at what she does"),
           (r"\bpores?\b|wrinkl|blemish|\bmatte\b|\bsheen\b|\bglow(?:ing|y)? skin|\bdewy\b", "words about the skin never helped. It is the light and the colour"), (r"\b(beautiful|gorgeous|stunning|flawless|perfect|pretty|influencer)\b", "no beauty words"), (r"skincam_ugc", "word of the old trained model"), (r"\b(?:bottle|jar|tube|dropper)\b", "no pack here, it comes with the Seedream edit or in the video")]
NEED_NEW = [(r"does not look at the camera", "'she is busy and does not look at the camera'"), (r"(?i)forehead and chin are paler", "the colours of her face: '" + FADE + "'"), (r"(?i)\bface\b[^.]*\b(?:cheek|chin|jaw)", "the shape of her face in words, or Krea paints the same woman again"), (r"(?i)\bnose\b[^.]*\beyes\b|\beyes\b[^.]*\bnose\b", "her nose and the colour of her eyes"), (r"normally bright|clearly visible", "that her face is normally bright"), (r"Front camera", "where the camera is"), (r"No text", "'No text.'")]
def face(rnd, used):
    out = [next((w for w in rnd.sample(FACE[k], len(FACE[k])) if w not in used), FACE[k][0]) for k in FACE]; used.update(out); return f"{out[0]}, {out[1]}, {out[2]}, {out[3]}, {out[4]} only a little darker than her skin."
def write(a):
    rnd, used, dot = random.Random(a.again * 7 + len(worn())), set(), lambda x: x.strip().rstrip(".") + "."
    for i in range(1 if a.face else a.n):
        t = f"A paused frame of an ordinary phone video that a woman films of herself at home {a.when}, she is busy and does not look at the camera. A {a.who.strip()}, well rested, she looks after herself. {dot(a.does)} {dot(a.face) if a.face else face(rnd, used)} {FADE} {dot(a.makeup)} {dot(a.hair)} She wears {dot(a.wear)} {dot(a.light)} Front camera at arm's length, a little below her eyes, {a.frame}. Soft compressed phone video, details a little smeared. No text."
        print(f"{i + 1}.\n{t}\n   NEGATIVE: {NEG_NEW}"); check(argparse.Namespace(prompt=t)); print()
def check(a):
    if re.search(NEW, a.prompt.strip()):
        stop = [f"'{m[0]}': {why}" for r, why in BAD_NEW if (m := re.search(r, a.prompt.replace("does not look at the camera", ""), re.I))]; miss = [w for r, w in NEED_NEW if not re.search(r, a.prompt)]
        [print("  STOP ", s) for s in stop]; [print("  MISSING ", s) for s in miss]; print("  NOT READY" if stop or miss else "  READY"); return not (stop or miss)
    stop = [f"'{m[0]}': {why}" for r, why in BAD if (m := re.search(r, a.prompt, re.I))]; look = [w for r, w in NEED if not re.search(r, a.prompt)]
    [print("  STOP ", s) for s in stop]; [print("  MISSING ", s) for s in look]; print("  NOT READY" if stop or look else "  READY"); return not (stop or look)
def full(a, r, h, face, nails, jewel, thing):
    ev = a.time == "evening"; when = " in the evening" if ev else ""
    return f"An ordinary phone video that a skincare creator filmed of herself at home{when}, a quiet still moment just before she speaks. Her face is relaxed and calm, her brows are level, her lips are just a little apart, she looks steadily into the camera. A {a.who} with {h['words'].format(col=a.hair)}, {face}. She wears {a.wear}, {jewel}, {nails}, {thing}. She films herself {r['words']}. {LIGHT['evening' if ev else 'day']} Front camera at arm's length, a little below her eyes, her face in the upper middle of the frame. Soft phone video with natural colours. No text."
def suggest(a):
    W = worn(); last = [w["group"] for w in W[-2:]]; used = [w["room"] for w in W[-10:]]; hair = [w["hair"] for w in W[-6:]]; rnd = random.Random(len(W) * 13 + a.again); count = lambda g: sum(w["group"] == g for w in W[-12:]); R = [r for r in A["rooms"] if a.time in r["times"] and r["id"] not in used and r["group"] not in last]; rnd.shuffle(R); R.sort(key=lambda r: count(r["group"])); got, seen = [], set()
    for r in R + R:
        if len(got) < a.n and r not in got and (r["group"] not in seen or len(seen) == len({x["group"] for x in R})): got.append(r); seen.add(r["group"])
    H = [h for h in A["hair"] if h["id"] not in hair]; rnd.shuffle(H)
    for i, r in enumerate(got): h = H[i % len(H)]; t = full(a, r, h, *(rnd.choice(A[k]) for k in ("face", "nails", "jewel", "thing"))); print(f"{i + 1}. {r['id']} + {h['id']}\n   {t}\n   NEGATIVE: " + NEG.format(light="glowing table lamp, daylight on her face, orange walls, " if a.time == "evening" else "open mouth, raised eyebrow, surprised face, funny face, grimace, frown, wide eyes, big smile, teeth, lamp light, yellow walls, ", dark="" if a.time == "evening" else "dark room, green tint, ", pack="" if "bottle" in t else "bottle, jar, tube, "))
def log(a):
    if a.room not in G: sys.exit("unknown room: " + a.room)
    new = not F.exists(); F.parent.mkdir(parents=True, exist_ok=True)
    with F.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new: w.writerow(["date", "video", "room", "group", "hair"])
        w.writerow([date.today().isoformat(), a.video, a.room, G[a.room], a.hairid])
    show(a)
def show(a):
    from collections import Counter
    W = worn(); [print(f"  {w['video']:18} {w['group']:12} {w['room']:18} {w['hair']}") for w in W[-12:]]; c = Counter(w["group"] for w in W[-10:]).most_common(1)
    if c and c[0][1] > 3: print(f"REPEATS: {c[0][0]} {c[0][1]} times in the last {min(10, len(W))}. Real creators: no place above 20%")
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = p.add_subparsers(dest="do", required=True)
    q = s.add_parser("suggest"); q.add_argument("--time", default="evening", choices=["morning", "day", "evening"]); q.add_argument("--hair", default="brown"); q.add_argument("--who", default="white British woman in her late 20s"); q.add_argument("--wear", default="[clothes from outfit.py]"); q.add_argument("--n", type=int, default=3); q.add_argument("--again", type=int, default=0); q.set_defaults(f=suggest)
    q = s.add_parser("write"); [q.add_argument(x, required=True) for x in ("--who", "--does", "--hair", "--wear", "--light")]; q.add_argument("--when", default="in the evening"); q.add_argument("--makeup", default="Light everyday make-up that is a few hours old"); q.add_argument("--frame", default="from the chest up"); q.add_argument("--face"); q.add_argument("--n", type=int, default=3); q.add_argument("--again", type=int, default=0); q.set_defaults(f=write)
    q = s.add_parser("check"); q.add_argument("prompt"); q.set_defaults(f=check); q = s.add_parser("log"); q.add_argument("video"); q.add_argument("room"); q.add_argument("hairid"); q.set_defaults(f=log); q = s.add_parser("worn"); q.set_defaults(f=show); a = p.parse_args(); a.f(a)
