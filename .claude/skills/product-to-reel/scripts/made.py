"""What did we make already? One folder for each video: its data, its first frame, her face, six frames. Free, no internet.

  python made.py sync                          finds every job (values.json) and brings the folder made/ up to date. start, fill and check do this by themselves
  python made.py list [--product "name"]       all videos in short, the newest first
  python made.py show <id>                     everything about one
  python made.py check <job>/values.json       script, opening, face, clothes and room against all earlier videos. STOP = change it before anything is paid
  python made.py word <id> yes|no "her words"  what the client or owner said about it
  python made.py drop <id>                     a plan that will not be made: its opening is free again
  python made.py add card.json                 a video without values.json (older, or made elsewhere)
  python made.py page                          made/INDEX.html, all videos with pictures, to open and look at

made/<date>_<product>_<title>/card.json is the only memory: nothing is written down twice. What counts as a repeat: references/memory.md"""
import argparse, hashlib, html, json, os, re, sys
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path
HERE = Path(__file__).resolve().parent; REF = HERE.parent / "references"; LIB = HERE.parent / "prompts"; MADE = Path("made")
SKIP = {"made", "node_modules", "_old", "share", "skill-tests", "__pycache__", "library", "analysis", "videos"}
SMALL = set("a an and the i i'm i've i'll it it's its is are was be been to of in on at so but or no not don't do does that that's this these those my me you your we she her with for from as just now then there here what when if up out off can have has had get got go going one two all any very really quite bit like well okay oh yes".split())
HARD = [(r"(?:strong|straight|square|broad|sharp|narrow|angular) (?:jaw|chin)", "a small round chin, a soft rounded jaw"), (r"cheekbones?", "soft full cheeks, high round cheeks"), (r"\blong(?:ish)? (?:narrow |oval |thin )?face|\bnarrow face|\bgaunt|\bhollow", "a soft oval face, a round face"),
        (r"(?:crooked|bent|hooked|bony|sharp) nose|\bbump\b", "a slightly long nose with a round tip, a broad soft nose"), (r"\bthin (?:upper |lower )?lips?\b", "natural lips in their own pale rose colour"), (r"deep-set|heavy lids|tired lids|tired eyes|hooded|eye bags|bags under", "the colour of her eyes and one calm word, 'relaxed lids'"),
        (r"\b(?:uneven|lopsided|asymmetric\w*|imperfect) (?:face|eyes|features)", "one small mark of her own: a mole, freckles, a gap in the fringe"), (r"\b(?:bushy|thick|fluffy) brows|\bbrows (?:strong|bushy|thick)", "natural brows with a little skin between the hairs")]
def norm(t): return re.findall(r"[a-z0-9']+", str(t).lower().replace("\u2019", "'"))
def slug(t): return "-".join(re.findall(r"[a-z0-9]+", str(t).lower()))[:34].strip("-")
def pieces(t, n=4): w = norm(t); return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1) if len(set(w[i:i + n]) - SMALL) > 1}
def share(a, b): return len(a & b) / max(1, min(len(a), len(b)))
def near(a, b): x, y = set(norm(a)) - SMALL, set(norm(b)) - SMALL; return len(x & y) / max(1, min(len(x), len(y)))
def first(t): return re.split(r"(?<=[.?!])\s", str(t).strip())[0]
def mark(p): return hashlib.sha1(p.encode()).hexdigest()[:10]
def own(): f = REF / "used_before.json"; return {k: set(v) for k, v in json.loads(f.read_text("utf-8")).items() if isinstance(v, list)} if f.exists() else {}
def grow(name):
    """where new knowledge is written. In the folder where the skill itself is looked after (it has client/) into the skill, everywhere else into the working folder: then the next version of the skill can be loaded without a conflict"""
    return REF / name if (HERE.parent / "client").exists() else Path("campaigns/_research") / name
def known(name):
    """all lines of a .jsonl: those of the skill and those one has added oneself"""
    return [json.loads(l) for f in dict.fromkeys((REF / name, grow(name))) if f.exists() for l in f.read_text("utf-8").splitlines() if l.strip()]
def theirs(): return {m for f in dict.fromkeys((REF / "their_words.json", grow("their_words.json"))) if f.exists() for m in json.loads(f.read_text("utf-8"))}
def same_product(a, b):
    """the same brand with another serum is another product: what kind it is does not count as a match"""
    x, y = [set(norm(t)) - {"invented", "the", "by", "a", "serum", "cream", "oil", "mask", "balm", "gel", "lotion", "skincare", "face"} for t in (a, b)]; return bool(x and y) and len(x & y) / min(len(x), len(y)) >= .7
def said(v): return " ".join(str(s.get("says") or "").strip() for s in v["shots"]) if v.get("shots") else " ".join(str(v[k]).strip() for k in sorted((k for k in v if re.fullmatch(r"SAY_\d+", k)), key=lambda k: int(k[4:])) if v[k])
def product(v): return str(v.get("product") or " ".join(re.findall(r'"([^"]+)"', str(v.get("LABEL", "")))[:3]) or "?")
def pose(prompt):
    """the first picture of a ready prompt, in its words"""
    f = LIB / f"{prompt}.md"; m = re.search(r"\[\[FIRST_TOP\]\] (.*?) (?:\[\[FIRST_SKIN\]\]|\{SKIN)", f.read_text("utf-8"), re.S) if f.exists() else None; return m[1] if m else ""
def moves(v):
    """what hands and face do, all seconds in one text, without the times"""
    t = " ".join(m for s in v["shots"] for m in s.get("moves") or []) if v.get("shots") else ((LIB / f"{v.get('prompt')}.md").read_text("utf-8") if (LIB / f"{v.get('prompt')}.md").exists() else ""); t = t if v.get("shots") else " ".join(re.findall(r"^- .*$", t, re.M)); return re.sub(r"-? ?[\d.]+ to [\d.]+ s:|@Image\d", "", t)


def cards():
    out = []
    for f in sorted(MADE.glob("*/card.json"), reverse=True):
        try: out.append(json.loads(f.read_text("utf-8")))
        except ValueError: print(f"  LOOK  {f} is no correct JSON")
    return out
def save(c): d = MADE / c["id"]; d.mkdir(parents=True, exist_ok=True); (d / "card.json").write_text(json.dumps(c, ensure_ascii=False, indent=1), "utf-8")
def state(d): return next((s for s, names in (("made", ("final.mp4", "final_2.mp4")), ("filmed", ("take.mp4",)), ("picture", ("hook.png", "first_frame.png"))) if any((d / n).exists() for n in names)), "planned")


def frames(c, d, force=False):
    """first frame, face and six frames as small pictures. The first frame comes from the take, without letters on it"""
    import cv2, numpy as np
    o = MADE / c["id"]; o.mkdir(parents=True, exist_ok=True); small = lambda a, h: cv2.resize(a, (round(a.shape[1] * h / a.shape[0]), h), interpolation=cv2.INTER_AREA); put = lambda n, a: cv2.imencode(".jpg", a, [1, 84])[1].tofile(str(o / n))
    read = lambda p: cv2.imdecode(np.fromfile(str(p), np.uint8), 1); pick = lambda *n: next((d / x for x in n if (d / x).exists()), None); video = [Path(c["video"])] if c.get("video") and Path(c["video"]).exists() else []
    film = pick("final_2.mp4", "final.mp4", "take.mp4") or (video[0] if video else None); start = pick("take.mp4") or film; still = pick("hook.png", "first_frame.png")
    if start and (force or not (o / "hook.jpg").exists() or c["state"] != c.get("pictures_of")):
        v = cv2.VideoCapture(str(start)); ok, a = v.read(); v.release()
        if ok: put("hook.jpg", small(a, 720))
        v = cv2.VideoCapture(str(film)); n = int(v.get(7)); row = []
        for i in range(6):
            v.set(1, min(n - 1, int(n * (i + .5) / 6))); ok, a = v.read()
            if ok: row.append(small(a, 300))
        v.release()
        if row: put("strip.jpg", np.hstack([cv2.resize(a, (row[0].shape[1], 300)) for a in row]))
    elif still and not (o / "hook.jpg").exists(): put("hook.jpg", small(read(still), 720))
    face = pick("woman.png", "person.png")
    if face and not (o / "face.jpg").exists(): put("face.jpg", small(read(face), 480))
    c["pictures_of"] = c["state"]


DARK = 32


def room_light(f):
    """how bright is the room around her, 0 to 100: the middle value of the upper edge and both sides"""
    try:
        import cv2, numpy as np
        a = cv2.imdecode(np.fromfile(str(f), np.uint8), 1); l = cv2.cvtColor(cv2.resize(a, (180, 320)), cv2.COLOR_BGR2LAB)[..., 0] / 2.55
        return round(float(np.median(np.concatenate([l[:60].ravel(), l[60:200, :28].ravel(), l[60:200, -28:].ravel()]))))
    except Exception: return None


def from_values(f, old=None):
    v = json.loads(f.read_text("utf-8")); d = f.parent; see = v.get("first_picture") or pose(v.get("prompt", ""))
    when = (old or {}).get("date") or date.fromtimestamp(next((d / n for n in ("take.mp4", "hook.png", "first_frame.png") if (d / n).exists()), f).stat().st_mtime).isoformat(); title = v.get("title") or d.name
    return {**(old or {}), "id": (old or {}).get("id") or f"{when}_{slug(product(v))}_{slug(title.split(',')[-1])}", "date": when, "job": d.as_posix(), "state": "dropped" if (old or {}).get("state") == "dropped" and state(d) == "planned" else state(d), "product": product(v), "title": title,
            "prompt": v.get("prompt"), "hook": {"see": see, "asks": v.get("hook", ""), "first_words": first(said(v))}, "moves": moves(v), "start_from": v.get("chosen_start", ""), "heart": v.get("heart", ""), "version_of": v.get("version_of", ""), "learned_from": v.get("learned_from", ""), "acting_from": v.get("acting_from", ""),
            "woman": {"name": v.get("NAME"), "face": v.get("FACE", ""), "hair": v.get("HAIR", ""), "picture": v.get("WOMAN_PICTURE", ""), "cast": v.get("cast", ""), "seed": v.get("SEED", "")}, "clothes": v.get("CLOTHES") or v.get("WEARS", ""), "room": v.get("ROOM", ""), "light": v.get("LIGHT", ""), "scene": v.get("scene") or {},
            "voice": v.get("VOICE_IS", ""), "script": said(v), "word": (old or {}).get("word", ""), "liked": (old or {}).get("liked"), "numbers": (old or {}).get("numbers", {})}


def sync(quiet=False):
    """every values.json in the working folder gets its card, and a card moves on when a picture or a video is there"""
    C = {c.get("job"): c for c in cards()}; new = 0
    for root, dirs, files in os.walk("."):
        dirs[:] = [x for x in dirs if x not in SKIP and not x.startswith(".")]
        if "values.json" not in files: continue
        f = Path(root) / "values.json"; job = f.parent.as_posix(); old = C.get(job)
        try: c = from_values(f, old)
        except (ValueError, KeyError) as e: print(f"  LOOK  {f}: {e}"); continue
        if not c["script"] and not old: continue
        if old != c: new += 1; frames(c, f.parent); save(c)
    for c in C.values():          # a plan whose folder is gone blocks nothing
        if c["state"] == "planned" and c.get("job") and not Path(c["job"]).exists(): c["state"] = "dropped"; save(c)
    if new and not quiet: print(f"made/: {new} cards new or changed")
    return cards()


def face_words(v):
    out = []
    for k in ("FACE", "WHO", "SKIN", "SKIN_AND_LASHES"):
        out += [f"{k}: '{m[0]}' makes her hard, old or crooked. Instead: {better}" for r, better in HARD if (m := re.search(r, str(v.get(k, "")), re.I))]
    return out


def check(path, quiet=False):
    """(stop, look) for one job, before anything is paid"""
    f = Path(path); v = json.loads(f.read_text("utf-8")); job = f.parent.as_posix(); job = job if job.startswith(".") else job; A = [c for c in sync(True) if Path(c.get("job") or "-").resolve() != f.parent.resolve() and c["state"] != "dropped"]
    mine = next((c for c in cards() if Path(c.get("job") or "-").resolve() == f.parent.resolve()), {}); stop, look = [], []; ver = v.get("version_of"); P = product(v); text = said(v); t4 = pieces(text); done = mine.get("state") in ("made", "filmed"); U = own()
    # 0. a new advert, or a version of one that works
    if ver:
        o = next((c for c in A if ver in c["id"]), None)
        if not o: stop.append(f"version_of: no video {ver}. made.py list shows all")
        elif not (o.get("liked") or o.get("numbers")): stop.append(f"'{o['title']}' has no yes and no numbers yet. Versions only of an advert that works (made.py word, or its numbers). Until then a completely new one")
        else: ver = o["id"]
    # 1. the words
    for c in A:
        if not c.get("script") or c["id"] == ver: continue
        s = share(t4, pieces(c["script"])); r = SequenceMatcher(None, " ".join(norm(first(text))), " ".join(norm(first(c["script"])))).ratio()
        if s >= .3: stop.append(f"{s:.0%} of the script stands in '{c['title']}' already. Write it new")
        elif s >= .15: look.append(f"{s:.0%} of the script is like '{c['title']}'")
        if r >= .72: stop.append(f"nearly the same first sentence as '{c['title']}': \"{first(c['script'])}\"")
    if t4 and not done and not ver and (s := len({mark(p) for p in t4} & U.get("script", set())) / len(t4)) >= .2: stop.append(f"{s:.0%} of the script is taken from an example in the skill. An example shows how it is built, the words come from this product")
    if text and not done and (s := len({mark(p) for p in pieces(text, 5)} & theirs())) >= 3: stop.append(f"{s} pieces of the script stand word for word in a real reel. We learn how they do it, the words are ours")
    # 2. the opening and the moves
    see = v.get("first_picture") or pose(v.get("prompt", ""))
    if not ver and not done:
        for c in A:
            if c["hook"]["see"] and (n := near(see, c["hook"]["see"])) >= .55: (stop if n >= .62 else look).append(f"the first picture is {'nearly the same as' if n >= .62 else 'a bit like'} in '{c['title']}'" + (" for this product" if same_product(c["product"], P) else ""))
            if v.get("shots") and c.get("moves") and (n := share(pieces(moves(v), 5), pieces(c["moves"], 5))) >= .25: (stop if n >= .45 else look).append(f"{n:.0%} of the moves are written like in '{c['title']}'")
        for f in LIB.glob("*.md"):
            if near(see, pose(f.stem)) >= .62: stop.append(f"the first picture is the one of the ready prompt {f.stem}. Write one that comes out of this product")
            if v.get("shots") and share(pieces(moves(v), 5), pieces(moves({"prompt": f.stem}), 5)) >= .45: stop.append(f"the moves are copied from the ready prompt {f.stem}")
        # where is the other hand? Left open, the picture model put a second arm in from the wrong side (1 January 2027)
        if (fp := str(v.get("first_picture") or "")) and re.search(r"\bhand\b|\bhands\b|finger", fp) and not re.search(r"other hand|both (?:her )?(?:own )?(?:flat )?(?:hands|palms)|no hands?\b|right hand.*left hand|left hand.*right hand|at the left side.*hand[^.]*at the right side|at the right side.*hand[^.]*at the left side", fp, re.I | re.S): stop.append("first_picture tells of one hand only. Say where the other one is: 'Her other hand is not in the picture'")
        # an arm one sees ends in a hand one sees. Tamsin: "her other arm hangs down, this hand is not in the picture", the arm was painted and ended in nothing (owner, 1 January 2027: "where is the second hand in the hook frame")
        if re.search(r"other arm", fp, re.I) and re.search(r"other hand[^.]*not in the picture", fp, re.I) and not re.search(r"other arm[^.]*not in the picture", fp, re.I): stop.append("first_picture shows her other arm but not its hand. Show the hand and say what it does, or the whole arm is not in the picture")
    # 3. the face
    stop += [] if done else face_words(v); W = v.get("WOMAN_PICTURE"); who = str(v.get("NAME", "")).lower()
    if W and not Path(W).exists(): stop.append(f"her picture is not there: {W}")
    for c in A:
        w = c.get("woman") or {}; other = not same_product(c["product"].split()[0], P.split()[0])
        if W and w.get("picture") and Path(w["picture"]).name == Path(W).name and other: stop.append(f"this woman speaks for another brand already: '{c['title']}'. One face, one brand")
        elif w.get("face") and w.get("name", "").lower() != who and share(pieces(v.get("FACE", ""), 3), pieces(w["face"], 3)) >= .5: stop.append(f"her face is described like {w['name']} in '{c['title']}'. It would be the same woman")
    if not W and not done and v.get("FACE") and (s := len({mark(p) for p in pieces(v["FACE"], 3)} & U.get("face", set())) / max(1, len(pieces(v["FACE"], 3)))) >= .4: stop.append("her face is taken from an example in the skill. start.py deals a new woman")
    if not ver and not done:
        for c in [c for c in A if same_product(c["product"], P)]:
            w = c.get("woman") or {}
            if who and str(w.get("name") or "").lower() == who or (W and w.get("picture") and Path(w["picture"]).name == Path(W).name): stop.append(f"the same woman as in '{c['title']}' for this product. A new advert has a new woman, a version may keep her (version_of)")
            if v.get("chosen_start") and c.get("start_from") == v["chosen_start"]: stop.append(f"the idea starts from the same question as '{c['title']}' ({v['chosen_start']})")
    if "catalogue" in v and not ver:
        L = str(v.get("learned_from", ""))
        if not any(i in L for i in v["catalogue"]) or len(L.split()) < 8: stop.append(("'learned_from' is empty." if not L.strip() else "'learned_from' names none of the dealt openings, or gives no reason.") + " Which of the dealt real openings (" + ", ".join(v["catalogue"]) + ") holds people for a reason that is true for this product too? Its number and the reason, in one sentence")
    if "acting_from" in v and not ver and not done:
        if len(str(v.get("acting", "")).split()) < 12: stop.append(f"'acting' is empty. How does she behave, learned from {v['acting_from']}? Without it every woman moves like the last one")
        if v["acting_from"] and v["acting_from"] in str(v.get("learned_from")): stop.append(f"opening and acting both come from {v['acting_from']}: that is a copy. Take one of them from another reel")
    # the light, measured and not believed: two thirds of our rooms were nearly black, real ones hardly ever (owner, 1 January 2027: "why same light and all I am getting")
    if W and Path(W).exists() and not ver and not done and (now := room_light(W)) is not None:
        last = [b for c in A[:8] if (b := room_light(MADE / c["id"] / "hook.jpg")) is not None][:4]; want = next((l["room"] for l in json.loads((REF / "cards.json").read_text("utf-8")).get("lights", []) if l["id"] == (v.get("scene") or {}).get("light")), None)
        if now < DARK and sum(b < DARK for b in last) >= 1: stop.append(f"again a dark room: {now} of 100, and {sum(b < DARK for b in last)} of our last {len(last)} were dark too. Real reels: 50. Another photo of her or another woman, in the light start.py has dealt")
        elif want and not want[0] - 12 <= now <= want[1] + 12: look.append(f"the room measures {now} of 100, the dealt light wanted {want[0]} to {want[1]}")
    # 4. clothes and room
    for k, name in (("clothes", "CLOTHES"), ("room", "ROOM")):
        new = v.get(name) or v.get("WEARS", "")
        for c in A[:4]:
            if new and c.get(k) and near(new, c[k]) >= .6: look.append(f"{k} nearly as in '{c['title']}', one of the last four: {c[k][:70]}")
    # the fact chance has drawn, and the ones everybody takes
    if v.get("heart") and not ver and not done:
        front = " ".join([str(v.get("first_picture", "")), " ".join(re.split(r"(?<=[.?!])\s", text)[:2]), str(v.get("hook", ""))])
        for x in v.get("taken") or []:
            if near(x, front) >= .4: stop.append(f"the opening is the one everybody would write: '{x[:90]}'. This advert grows out of: '{v['heart'][:90]}'")
        if text and near(v["heart"], text + " " + str(v.get("first_picture", ""))) < .15: look.append(f"does the advert still grow out of its heart? '{v['heart'][:110]}'")
        if v.get("drawn_woman") and v.get("WHO") and not any(w in " ".join(str(v.get(k, "")) for k in ("WHO", "VOICE_IS", "FACE")).lower() for w in re.findall(r"from ([\w ]+)", v["drawn_woman"].lower()) + [x.strip() for x in v["drawn_woman"].lower().split(",")[1:2]]): look.append(f"drawn was {v['drawn_woman']}. Another one only when the product needs it, and the reason stands in cast")
        if re.search(r"\b(?:hand|finger|palm)", str(v.get("edit", ""))) and not re.search(r"\b(?:hand|finger|palm)", str(v.get("first_picture", ""))): stop.append("the pose stands only in 'edit'. The whole hook belongs into first_picture, or nobody can compare it with earlier ones")
    # 5. the product
    here = [c for c in A if same_product(c["product"], P)]
    if "obvious" in v and not str(v["obvious"]).strip(): stop.append("'obvious' is empty. Write down the idea everybody has first with this product. It is not taken")
    if v.get("start_from") and v.get("chosen_start") not in [s["id"] for s in v["start_from"]]: stop.append("'chosen_start' is none of the dealt questions: " + ", ".join(s["id"] for s in v["start_from"]))
    if not quiet:
        print(f"{len(A)} earlier videos looked at, {len(here)} of them for this product" + (": " + "; ".join(c["title"] for c in here) if here else "")); [print("  STOP ", x) for x in dict.fromkeys(stop)]; [print("  LOOK ", x) for x in dict.fromkeys(look)]; print("NOT READY, nothing is paid yet" if stop else "GOOD AS A VERSION" if ver else "A NEW ADVERT: opening, idea, words and woman were not there before")
    return list(dict.fromkeys(stop)), list(dict.fromkeys(look))


def page(A):
    e = lambda t: html.escape(str(t or "")); pic = lambda c, n: f'<img loading="lazy" src="{c["id"]}/{n}" alt="">' if (MADE / c["id"] / n).exists() else ""; P = sorted({c["product"] for c in A})
    row = lambda c: f'''<article data-p="{e(c["product"])}"><div class="pics">{pic(c, "hook.jpg") or '<div class="none">no picture yet</div>'}</div><div class="t"><h2>{e(c["title"])}</h2><p class="m"><b class="{e(c["state"])}">{e(c["state"])}</b> {e(c["date"])} · {e(c["product"])}</p><p class="q">“{e(c["hook"]["first_words"])}”</p><p><b>Woman:</b> {e((c.get("woman") or {}).get("name"))}</p>{f'<p class="w">They said: “{e(c["word"])}”</p>' if c.get("word") else ""}<details><summary>More</summary>{pic(c, "strip.jpg")}<p><b>First picture:</b> {e(c["hook"]["see"])}</p><p><b>She says:</b> {e(c["script"])}</p><p>{e((c.get("woman") or {}).get("face"))}</p><p>{e(c["clothes"])} · {e(c["room"])}</p><p class="m">{e(c.get("job"))}</p></details></div></article>'''
    (MADE / "INDEX.html").write_text(f'''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Our videos</title><style>:root{{--ink:#1d2320;--soft:#5d6862;--line:#dfe4df;--bg:#f6f8f5;--mark:#1f6b4f}}*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.45 system-ui,"Segoe UI",sans-serif}}header,main{{max-width:1240px;margin:auto;padding:20px}}h1{{margin:0 0 4px;font-size:30px}}select{{font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:#fff;max-width:100%}}main{{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px}}article{{background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}}.pics img{{width:100%;display:block;aspect-ratio:9/12;object-fit:cover;object-position:top}}.none{{aspect-ratio:9/12;display:grid;place-items:center;color:var(--soft);background:#eceeea}}.t{{padding:12px 14px}}h2{{font-size:17px;margin:0 0 4px}}p{{margin:6px 0;font-size:14.5px}}.m{{color:var(--soft);font-size:13px}}.m b{{text-transform:uppercase;font-size:11px;letter-spacing:.04em;color:#fff;background:var(--soft);padding:2px 7px;border-radius:99px}}.m b.made{{background:var(--mark)}}.q{{font-size:15.5px}}.w{{color:var(--mark)}}details img{{width:100%;border-radius:6px;margin-top:8px}}summary{{cursor:pointer;color:var(--mark);font-size:14px}}</style>
<header><h1>Our videos</h1><p class="m">{len(A)} in the memory, {sum(c["state"] == "made" for c in A)} finished. The skill looks here before it makes a new one.</p><select onchange="document.querySelectorAll('article').forEach(a=>a.hidden=this.value&&a.dataset.p!==this.value)"><option value="">All products</option>{"".join(f"<option>{e(p)}</option>" for p in P)}</select></header><main>{"".join(row(c) for c in A)}</main>''', "utf-8")
    print(f"made/INDEX.html, {len(A)} videos")


def main():
    sys.stdout.reconfigure(encoding="utf-8"); p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = p.add_subparsers(dest="do", required=True)
    s.add_parser("sync"); s.add_parser("page"); q = s.add_parser("list"); q.add_argument("--product", default=""); q = s.add_parser("show"); q.add_argument("id"); q = s.add_parser("check"); q.add_argument("values"); q = s.add_parser("drop"); q.add_argument("id"); q = s.add_parser("add"); q.add_argument("card"); q = s.add_parser("word"); q.add_argument("id"); q.add_argument("liked", choices=["yes", "no"]); q.add_argument("words"); a = p.parse_args()
    if a.do == "check": sys.exit(1 if check(a.values)[0] else 0)
    if a.do == "add":
        for c in (lambda d: d if isinstance(d, list) else [d])(json.loads(Path(a.card).read_text("utf-8"))):
            c = {"state": "made", "prompt": None, "woman": {}, "clothes": "", "room": "", "light": "", "voice": "", "script": "", "word": "", "liked": None, "numbers": {}, "job": "", "version_of": "", "title": c["product"], **c}; c["hook"] = {"see": "", "asks": "", "first_words": first(c["script"]), **c.get("hook", {})}
            c.setdefault("id", f"{c['date']}_{slug(c['product'])}_{slug(c['title'])}"); frames(c, Path(c["job"] or "-"), True); save(c); print("added", c["id"])
        return
    A = sync()
    if a.do == "list":
        A = [c for c in A if not a.product or same_product(c["product"], a.product)]
        for c in A: print(f"{c['date']}  {c['state']:8} {c['product'][:30]:31}{str((c.get('woman') or {}).get('name'))[:9]:10}{c['id']}" + (f"\n{'':20}we see: {c['hook']['see'][:150]}" if c["hook"]["see"] else "") + (f"\n{'':20}they said: \"{c['word'][:100]}\"" if c.get("word") else ""))
        print(f"{len(A)} videos" if A else "nothing made yet" + (f" for {a.product}" if a.product else ""))
    elif a.do == "page": page(A)
    elif a.do in ("show", "drop", "word"):
        c = next((c for c in A if a.id in c["id"]), None)
        if not c: sys.exit(f"no video {a.id}. made.py list shows all")
        if a.do == "drop": c["state"] = "dropped"
        if a.do == "word": c.update(liked=a.liked == "yes", word=a.words)
        if a.do != "show": save(c)
        print(json.dumps(c, ensure_ascii=False, indent=1))


if __name__ == "__main__": main()
