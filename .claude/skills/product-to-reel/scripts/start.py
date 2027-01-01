"""The start of every new advert. Looks at the product, at everything we made, and into the catalogue of real reels and adverts, then lays an empty plan for this advert. Free.

  python start.py "Brand product name" --for face --pack "dropper bottle" --folder campaigns/<brand>/<idea>
        --for      eyes | face | lashes | brows | lips | sun | body          where it goes
        --pack     tube, jar, dropper, stick, brush ...: says which ready prompts show the same kind of hands, to read as a pattern
        --voice    live | laid-over         she talks to us, or her own voice lies over the picture while her hands work
        --age      "50-65"                  when the product or the buyers say so
        --woman    new | <id from women/women.json>      without it: a ready woman who was not used yet, when one fits
        --near     her ready picture is cut nearer (her face fills the frame), nothing is painted new
        --again    draws other sparks

It decides nothing. It shows what was there, so that the new one is new, and draws sparks by chance (one fact drawn by chance, where she comes from, her age, a room), because
whoever reads the same pages has the same first idea. Opening, script, moves and face are written new, out of the product. How: references/memory.md"""
import argparse, json, random, re, shutil, sys
from pathlib import Path
import made, prompts
REF = made.REF; CARDS = json.loads((REF / "cards.json").read_text("utf-8")); rnd = random.SystemRandom(); LINES = made.known
KIND = {"eyes": ["eyes"], "lashes": ["lashes"], "brows": ["brows"], "lips": ["lips"], "sun": ["sun"], "body": ["body", "shave", "tan", "hands-feet"], "face": ["creams", "serums", "masks", "cleansers", "spots", "toners-peels", "firm skin", "face"]}
HELP = {"title": "product, then a short name for the idea", "obvious": "the idea everybody has first with this product. It is taken", "heart": "drawn by chance, keep it. Worded wrongly? Correct it in product.md and here, the fact stays. Only a buyer says it? Then she tells it as her own habit, never as what the brand says. The opening and the reason to watch come out of this fact, the others only help", "beside": "the only other facts for the script, besides what it is for, its name and what nobody may miss (sun cream, a warning). Not a row of everything that is true", "chosen_start": "a question that may open the heart up. It does not fit? Leave it standing and go on without it",
        "learned_from": "the number of one real opening, and why it holds people, if that is true for this product too. The reason, never the picture", "hook": "what kind | picture asks \"...?\" | words ask \"...?\" | answer at 9 s (hooks.md)",
        "acting": "two or three sentences for the video prompt: her own way in this advert. Where her eyes go, what her hands do by the way, quick or slow, what she does not do. Taken from how the dealt reel behaves (acting_from), fitted to this woman. No joke and no gesture that belongs to that person (acting.md)",
        "cast": "one sentence: what does the product need on her, does one see it at once, why she (people.md)", "FACE": "her face in full sentences, written for this woman: people.md, 'Her face in words'", "SKIN_LOOK": "how made up is she, and her skin: people.md, 'How made up is she'", "HAIR": "one sentence. What did she do with it, and why today", "WHO": "age, face, eyes, hair in one line, the same words", "VOICE_IS": "age, city, accent, one word for the mood",
        "WHEN": "time of day and where", "CLOTHES": "what she would wear at this moment", "SMALL_THINGS": "jewellery and nails she chose herself", "WEARS": "the same in one line", "ROOM_AND_LIGHT": "where the light comes from, her face normally bright. Then the room with depth: something at her shoulder, something 2 m behind her, something further back (rooms.md, 'Depth')", "ROOM": "the same room in one line", "LIGHT": "the same light in one line",
        "LABEL": "every word on the front, each line in its own quotation marks", "PACK_IS": "ONE ...: what it is, colour, height and width in cm, how it opens, what comes out", "portrait": "her plain photo, made first and kept: one small thing with her eyes or head (looks just past the lens, thinks of the next word), mouth calm. No hands, no product, no pose", "cuts": "one line for each cut: {\"at\": 9.8, \"word\": \"on which word\", \"reason\": \"skip, new thought, pause out, home, show, next place or nearer\", \"why\": \"why here\"} (camera.md)", "outfit": "<id>, <colour>, because ... (outfit.py suggest)", "room": "<id>, because ... (rooms.md)", "not_more": "extra words for the negative prompt of her photo, for example mascara, lipstick when she is bare",
        "first_picture": "THE HOOK, always here, never only in edit. In this order: from where we see her and where her face is, both elbows and forearms, both hands with height and side, the job of the left one, the job of the right one, what stays free, eyes and mouth (hooks.md, 'The pose in words'). The product does not have to be there. If it is, it comes with the edit (hooks.md, 'From the product to the first picture')", "edit": "how the real product gets into this picture: which hand, how big against her face, what lies on her skin and where there is none. Empty when it is not in the first picture",
        "shots": "each: from, to, what, camera, moves [\"0.0 to 2.4 s: starts on @Image1. ...\"], says. As exact as the ready prompts: one job for each line, where the pack is, what lies on her skin (instructing.md, applying.md). 3.1 to 3.7 words a second. The spare second at the end is added by the tool", "continuity": "where the pack is in which seconds, open or shut, and what lies on her skin when"}


def study(name):
    F = [*Path(".").glob("products/*/product.md"), *Path(".").glob("campaigns/*/product.md"), *Path(".").glob("*/campaigns/*/product.md")]
    words = lambda f: len(set(made.norm(name)) & set(made.norm(f.parent.name.replace("-", " ")))); G = [f for f in F if made.same_product(name, f.parent.name.replace("-", " "))]
    if G: return [f.as_posix() for f in G if words(f) == max(map(words, G))]      # a folder with only the brand in its name fits every product of this brand
    return [f.as_posix() for f in F if made.same_product(name, (f.read_text("utf-8", errors="replace").splitlines() or [""])[0].lstrip("# "))]


SAME = {"face": {"serums": "serum|ampoule|dropper|essence|face oil", "masks": "mask|clay", "cleansers": "cleans|wash|foam|make-up remover", "spots": "spot|patch", "toners-peels": "toner|peel|pads?\\b", "creams": "cream|moistur|balm|stick|lotion"},
        "body": {"hands-feet": "hand|foot|feet|heel|nail|cuticle", "shave": "shav|razor|wax|hair remov|ingrown", "tan": "\\btan", "body": "body|lotion|butter|scrub|oil|cream"}}
ENOUGH = 12      # our own number: every advert sees three of its kind and uses one of them up


def enough(place, text):
    """(openings of exactly this kind of product, the sentence about it)"""
    kinds = next(([k] for k, w in SAME.get(place, {}).items() if re.search(w, text, re.I)), [] if place in SAME else KIND[place]); S = [c for c in LINES("catalogue.jsonl") if c["kind"] in kinds]; n = len(S); name = " ".join(kinds) or "this kind"
    if n >= ENOUGH: return S, f"{n} real openings of this kind ({name}), {sum(bool(c.get('without')) for c in S)} of them without the product at the start. Enough"
    return S, f"TOO LITTLE: {n} real openings of this kind ({name}), {ENOUGH} would be good. First find real reels (inspiration.md, 'Too little for a product'): gap.py search <folder> --words \"...\" \"...\" shows the price. Say it, wait for the yes. They say no: go on with what other kinds do, and tell them so"


def real(place, A, text=""):
    """three of the same kind of product, two strong ones and one that fewer people saw, and one from another kind. Two of them or more start without the product. None that an earlier advert learned from"""
    C = LINES("catalogue.jsonl"); seen = " ".join(str(c.get("learned_from")) for c in A); C = [c for c in C if c["id"] not in seen]; own = [c for c in C if c["kind"] in KIND[place]]; ids = {c["id"] for c in enough(place, text)[0]}
    same = [c for c in own if c["id"] in ids]; near = [c for c in own if c not in same]; top = sorted(same, key=lambda c: c["rank"], reverse=True)[:16]; top += sorted(near, key=lambda c: c["rank"], reverse=True)[:max(0, 8 - len(top))]
    bare = [c for c in top if c.get("without")]; late = [c for c in same if c not in top]      # one of the three comes from outside the strongest 16, else new reels are hardly ever dealt (tried on 1 January 2027)
    out = rnd.sample(late, min(1, len(late))); need = max(0, 2 - sum(bool(c.get("without")) for c in out)); out += rnd.sample(bare, min(need, len(bare))); more = [c for c in top if c not in out]; out += rnd.sample(more, min(3 - len(out), len(more)))
    rest = [c for c in C if c not in own]; return out + rnd.sample(rest, min(4 - len(out), len(rest)))


def manner(R, A, voice):
    """how she behaves comes from another reel than the opening, any kind of product: two halves of two people are nobody's copy"""
    used = {c.get("acting_from") for c in A}; talk = lambda c: bool(re.search(r"\btalks?\b", str(c.get("told")), re.I)); nobody = re.compile(r"product or brand film|no face|only hands|music only", re.I); loud = re.compile(r"grin|fake|joke|cross-eyed|squash|eyes wide|jump|big smile|all teeth|tongue|grimace|scream|shout|dance|overdo|wink", re.I)      # no comedy faces (hooks.md)
    C = [c for c in LINES("catalogue.jsonl") if len(str(c.get("acting")).split()) >= 20 and not loud.search(c["acting"]) and not nobody.search(str(c.get("told"))) and c["id"] not in used and c["id"] not in {r["id"] for r in R} and talk(c) == (voice == "live")]
    return rnd.choice(C) if C else None


def facts(files):
    """the section 'Facts to start from' of the study: (facts one may draw, the two or three everybody would take)"""
    L = [m.strip() for f in files for s in re.findall(r"^## Facts to start from[^\n]*\n(.*?)(?=^## |\Z)", Path(f).read_text("utf-8", errors="replace"), re.M | re.S) for m in re.findall(r"^- (.+)$", s, re.M)]
    return [x for x in L if not x.startswith("TAKEN:")], [x[6:].strip() for x in L if x.startswith("TAKEN:")]


def patterns(pack, voice):
    """two ready prompts with the same kind of pack, proven ones first: to see how exact a working prompt is"""
    want = set(re.findall(r"[a-z]+", pack.lower())); R = []
    for f in sorted(made.LIB.glob("*.md")):
        h, p, extra, _ = prompts.load(f.stem); R.append((-len(want & set(h.get("pack", "").split())), ("laid over" in extra) != (voice == "laid-over"), not h["status"].startswith("proven"), f))
    return [r[3] for r in sorted(R, key=lambda r: r[:3])[:2]]


def scene(A):
    """home, light and view by chance, none of the last ones. Everything can be different: before 1 January 2027 two thirds of our women sat in the same dark room"""
    last = [c.get("scene") or {} for c in A if c.get("scene")]; few = lambda k, n: {s.get(k) for s in last[:n]}; pick = lambda L: rnd.choices(L, [x.get("weight", 1) for x in L])[0]
    home = pick([h for h in CARDS["homes"] if h["id"] not in few("home", 8)] or CARDS["homes"]); can = [l for l in CARDS["lights"] if l["id"] in home["lights"]]; light = pick([l for l in can if l["id"] not in few("light", 3)] or can)
    return {"home": home, "light": light, "view": pick([x for x in CARDS["views"] if x["id"] not in few("view", 4)])}


def nearer(src, dst):
    """her face fills the picture: cut out of her own photo"""
    import cv2, numpy as np, hookpose, mediapipe as mp
    a = cv2.imdecode(np.fromfile(str(src), np.uint8), 1); V = mp.tasks.vision; h, w = a.shape[:2]
    r = V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_buffer=(made.HERE / "models/face.task").read_bytes()))).detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(a, cv2.COLOR_BGR2RGB)))
    if not r.face_landmarks: shutil.copy(src, dst); return
    X = [p.x * w for p in r.face_landmarks[0]]; Y = [p.y * h for p in r.face_landmarks[0]]; W = min(w, (max(X) - min(X)) * 1.5); H = min(h, W * 16 / 9); x = min(max(0, (max(X) + min(X)) / 2 - W / 2), w - W); y = min(max(0, (max(Y) + min(Y)) / 2 - H * .48), h - H)
    cv2.imencode(".png", cv2.resize(a[int(y):int(y + H), int(x):int(x + W)], (768, 1344), interpolation=cv2.INTER_CUBIC))[1].tofile(str(dst))


def main():
    sys.stdout.reconfigure(encoding="utf-8"); p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("product"); p.add_argument("--for", dest="place", required=True, choices=list(KIND)); p.add_argument("--folder", required=True); p.add_argument("--pack", default=""); p.add_argument("--voice", default="live", choices=["live", "laid-over"]); p.add_argument("--age", default=""); p.add_argument("--woman", default=""); p.add_argument("--near", action="store_true"); p.add_argument("--again", action="store_true"); a = p.parse_args()
    d = Path(a.folder); f = d / "values.json"; A = [c for c in made.sync(True) if c["state"] != "dropped" and Path(c.get("job") or "-").resolve() != d.resolve()]
    if f.exists():
        o = json.loads(f.read_text("utf-8"))
        if made.said(o) or o.get("first_picture"): sys.exit(f"{f} has words already. Go on with it, or take another folder")
        if not a.again: sys.exit(f"{f} is there already. Go on with it, or --again draws other sparks")
    here = [c for c in A if made.same_product(c["product"], a.product)]; S = study(a.product)
    print(f"1. THE PRODUCT: {a.product}. " + ("studied: " + ", ".join(S) + ". Read it again now" if S else "NO STUDY FOUND. Stop here and study it first (SKILL.md, step 1). A hook that fits only this product comes out of its facts"))
    F1, taken = facts(S); had = {c.get("heart") for c in here}; F2 = [x for x in F1 if x not in had]
    if S and (len(F1) < 8 or not taken): sys.exit(f"\nSTOP  {S[0]} needs the section '## Facts to start from': at least 8 lines '- one fact, habit or sentence of a buyer', and before them the 2 or 3 that everybody would take first as '- TAKEN: ...'. There are {len(F1)} and {len(taken)}. Chance draws one, the advert grows out of it. Without this two people with the same product write the same advert (research.md, 'What comes out of it')")
    heart = rnd.choice(F2 or F1) if F1 else ""; beside = rnd.sample([x for x in F1 if x != heart], min(2, max(0, len(F1) - 1)))      # two newcomers told the same row of facts after different openings (1 January 2027)
    print(f"\n2. WHAT WE MADE: {len(A)} videos, {len(here)} for this product" + ("" if here or not A else ". The last ones, so that this one looks different:"))
    for c in here or A[:4]: print(f"   {c['date']} {c['title']}" + (f"\n      first picture: {c['hook']['see'][:190]}" if c["hook"]["see"] else "") + f"\n      first words: {c['hook']['first_words'][:130]}" + (f"\n      she: {(c.get('woman') or {}).get('name')}" if (c.get("woman") or {}).get("name") else "") + (f"\n      they said: {c['word'][:110]}" if c.get("word") else ""))
    words = f"{a.product} {a.pack}"; R = real(a.place, A, words); how = manner(R, A, a.voice); when = lambda c: ("no product in the first picture" + (f", it comes at {c['at']:g} s" if c.get("at") else "")) if c.get("without") else "product there from the start"; print("\n3. FROM THE CATALOGUE, real openings. Why do people stay there? The product may come later (hooks.md)\n   " + enough(a.place, words)[1] + "\n" + "\n".join(f"   {c['id']} ({c['kind']}, {c['strong']}; {when(c)}): {c['sees'][:260]}\n      {c['question'] or c['how']} {c['why'][:170]}" for c in R))
    if how: print(f"   HOW SHE BEHAVES, from another reel, {how['id']} ({how['kind']}, {how['strong']}): {how['acting']}" + (f"\n      how its script is built: {how['build']}" if how.get("build") else ""))
    used = {str(c.get("start_from")) for c in A[:9]}; Q = [s for s in CARDS["starts"] if s["id"] not in used]; Q = rnd.sample(Q or CARDS["starts"], 1); print(f"\n4. THE HEART, drawn by chance. This advert grows out of it: {heart or 'no study, so no fact yet'}\n   Beside it, also drawn: {' | '.join(beside) or '-'}. With what the product is for and its name that is enough, leave the other facts out\n   A question that may open it up, {Q[0]['id']}: {Q[0]['ask']}\n   Not for the opening, everybody takes them first: {' | '.join(taken) or '-'}\n   It cannot carry an advert, because nobody can see or say it? --again draws another one, twice at most. Not because another one is nicer")
    lo, hi = map(int, re.findall(r"\d+", a.age)) if a.age else rnd.choice([(26, 38), (39, 50), (51, 70)]); F = Path("women/women.json"); W = json.loads(F.read_text("utf-8")) if F.exists() else []; gone = {Path(str((c.get("woman") or {}).get("picture"))).stem for c in A}; old = lambda w: int(re.findall(r"\d+", w["id"])[-1]); w = next((w for w in W if w["id"] == a.woman), None)
    if a.woman not in ("", "new") and not w: sys.exit(f"no woman {a.woman} in women/women.json")
    dark = any((made.room_light(made.MADE / c["id"] / "hook.jpg") or 99) < made.DARK for c in A[:4]); free = [x for x in W if x["id"] not in gone and not (dark and (made.room_light(F.parent / f"{x['id']}.png") or 99) < made.DARK) and any(k in x["for"] for k in KIND[a.place]) and (F.parent / f"{x['id']}.png").exists() and (not a.age or lo <= old(x) <= hi)]; w = w or (rnd.choice(free) if free and not a.woman else None); d.mkdir(parents=True, exist_ok=True)
    v = {"prompt": "new", "product": a.product, "title": "", "voice": a.voice.replace("-", " "), "catalogue": [c["id"] for c in R], "learned_from": "", **({"acting_from": how["id"], "acting": ""} if how else {}), "heart": heart, "beside": beside, "taken": taken, "start_from": Q, "chosen_start": Q[0]["id"], "obvious": "", "hook": "", "cast": "", "NAME": ""}
    if w:
        pic = d / f"{w['id']}.png"; nearer(F.parent / f"{w['id']}.png", pic) if a.near else shutil.copy(F.parent / f"{w['id']}.png", pic); v.update(WOMAN_PICTURE=pic.as_posix()); print(f"\n5. THE WOMAN: {w['id']}, her picture is ready, so her face is already right. {w.get('note') or ''}\n   Look at it: does she fit this product and its buyer? No: --woman new, or another one from women/women.json")
    else:
        years = rnd.randint(lo, hi); g = rnd.choice(CARDS["from"]); v["drawn_woman"] = f"{g.get('looks') or 'a white woman'}, {g['from']}, {years}"; sc = scene(A); v["scene"] = {k: x["id"] for k, x in sc.items()}; print(f"\n5. THE WOMAN, sparks to write her from: {g.get('looks') or 'a white woman'}, {g['from']}, {years} years old, {g['accent']}, {rnd.choice(CARDS['temper'])}. \n   HER HOME, drawn: {sc['home']['say']}\n   THE LIGHT, drawn: {sc['light']['say']}\n   FROM WHERE WE SEE HER, drawn: {sc['view']['say']}\n   These three go into ROOM_AND_LIGHT, ROOM, LIGHT and portrait, in your own words, with two small things of hers. The picture is measured afterwards, a dark room again is stopped\n   Keep her as she is drawn. The product changes only what it needs on her (just washed skin, lashes, a dry heel) and an age no buyer has (people.md). More than that: write into cast why she cannot be the drawn one")
    print("\n6. READ AS A PATTERN, how exact a working prompt is. Write yours to the same standard, take nothing out of them:\n" + "\n".join(f"   {x.as_posix() if not x.is_relative_to(Path.cwd()) else x.relative_to(Path.cwd()).as_posix()}" for x in patterns(a.pack, a.voice)))
    for k in ("WHO", "VOICE_IS", *(() if w else ("FACE", "SKIN_LOOK", "HAIR", "WHEN", "portrait")), "CLOTHES", "SMALL_THINGS", "WEARS", *(() if w else ("ROOM_AND_LIGHT",)), "ROOM", "LIGHT", "LABEL", "PACK_IS", "first_picture", "edit", "outfit", "room", "not_more"): v[k] = ""
    v["shots"] = [{"from": 0.0, "to": None, "what": "", "camera": "as in @Image1.", "moves": [], "says": ""}]; v["cuts"] = []; v["continuity"] = ""; v["_help"] = {k: HELP[k] for k in v if k in HELP}
    if w: v["_help"]["WHO ROOM LIGHT"] = "look at her picture and write what is there, the video keeps it"
    f.write_text(json.dumps(v, ensure_ascii=False, indent=1), "utf-8")
    print(f"\n{f.as_posix()} is the empty plan. Write in this order: what the heart means for a buyer, obvious, learned_from, then the script (shots: says), then first_picture, then the moves.\nThen: python prompts.py fill {f.as_posix()}")


if __name__ == "__main__": main()
