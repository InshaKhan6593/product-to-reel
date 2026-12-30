"""Turns a finished talking take into an edited reel: title, captions, special words and zooms, each one with a reason. The sound is copied untouched. Free.
Why and when: references/editing.md. Styles: stack, candy, colour_key, glow (from the most watched reels), quiet_serif, big_sister, one_word, two_fonts, white_box, handwritten. native = the plain letters of the app itself, from ads that have run for months.

  python edit_reel.py plan <folder> --style two_fonts --title "how to actually|USE FACE CREAM" --strong "words she says" --show "words" --new "words" --word "verdict:sticky" --word "name:Brand Name" --pack 15.4-18
        finds the words in words.json, decides times, sizes and places, writes edit.json. --strong, --show, --new, --word may come several times
  python edit_reel.py make <folder>/edit.json        makes the video and a board, warns about text on her face or hands
  python edit_reel.py try  <folder> --title "..."    the same plan in every style as one picture, to choose
  python edit_reel.py end  <folder> --to 17.9        only cuts the end, nothing is added

The folder holds take.mp4 and words.json (takewords.py). Reasons for a zoom: new (a new point, after a full sentence), strong (the strong word, in the middle of the sentence), show (skin or product), back, cover (hides a mistake of the take).
Reasons for a special word: verdict, name, problem, number, how."""
import argparse, json, re, subprocess, sys
from pathlib import Path
import cv2, numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from reel_text import H, W, block, put, size
WHITE = "#ffffff"; ZOOM = {"new": 1.12, "strong": 1.2, "show": 1.28, "back": 1.0, "cover": 1.35}; WHY = ("verdict", "name", "problem", "number", "how")

# ---------- the ten styles, taken from real reels (editing.md)
def quiet_case(L):
    """Lines in capitals become normal letters: only two_fonts wants capitals, in a serif or a handwriting they look loud or cannot be read"""
    return [re.sub(r"\bi\b", "I", t.lower()) if t.isupper() and len(t) > 2 else t for t in L]
MEANING = {"verdict": "#ffe94a", "name": "#ffe94a", "problem": "#ff5a4f", "number": "#58b7ff", "how": "#3cf25c"}      # colour_key: the colour says what kind of word it is
def deep(c, k=.38): return "#" + "".join(f"{int(int(c[i:i + 2], 16) * k):02x}" for i in (1, 3, 5))
def title(style, L, accent):
    if style == "native": return block(tuple((t, "cleanbold", int(min(66, 900 / (.56 * max(map(len, L))))), WHITE, -.012, 4) for t in L), 1.2, .55, 5)      # like typed in the app: white, thin dark edge, no design
    L = L if style in ("two_fonts", "colour_key") else quiet_case(L)
    if style == "stack":                                                              # huge serif lines, one under the other, from the left. The last one in colour
        n, m = len(L), max(map(len, L)); s = int(min(214, 900 / (.375 * m))); return block(tuple((t, "serif", s, accent if i == n - 1 and n != 2 else "#fbf1d6", -.02, 0) for i, t in enumerate(L)), .80, .75, 15, align="left", fat=2)
    if style == "candy":                                                              # fat slanted serif in the colour of the pack with a deep edge
        m = max(map(len, L)); s = int(min(196, 860 / (.40 * m))); return block(tuple((t, "serifitalic", s, accent, -.012, 11) for t in L), .80, .9, 5, tint=deep(accent), fat=3)
    if style == "colour_key":
        m = max(map(len, L)); s = int(min(112, 900 / (.60 * m))); return block(tuple((t, "bold", s, "#ffe94a" if i == len(L) - 1 else WHITE, 0, 7) for i, t in enumerate(L)), 1.02, .6, 6)
    if style == "glow":
        m = max(map(len, L)); s = int(min(168, 900 / (.385 * m))); return block(tuple((t, "serif", s, WHITE if i % 2 == 0 else accent, -.015, 0) for i, t in enumerate(L)), .84, .95, 13, tint=deep(accent, .25), fat=1)
    n = len(L); long = max(map(len, L)); fit = lambda s, per: int(min(s, 940 / (per * long)))
    if style == "quiet_serif": return block(tuple((t, "serif", fit(136, .40), WHITE, -.012, 0) for t in L), .82, .8, 11)
    if style == "big_sister": return block(tuple((t, "bold", fit(98, .56), WHITE, 0, 0) for t in L), 1.0, .55, 11)
    if style == "two_fonts": return block(((L[0], "italic", 66, WHITE, 0, 3),) + tuple((t.upper(), "bold", fit(116, .64), accent if i == n - 2 and n > 2 else WHITE, 0, 4) for i, t in enumerate(L[1:])), .88, .5, 10)
    if style == "white_box": return block(tuple((t, "cleanbold", fit(54, .56), "#111111", 0, 0) for t in L), 1.55, 0, 1, WHITE)
    if style == "handwritten": return block(tuple((t, "script", fit(205, .36), "#fbf3df", 0, 0) for t in L), .84, 1.0, 7)
    return block(tuple((t, "round", fit(64, .60), WHITE, -.02, 0) for t in L), 1.15, .55, 8)                                # one_word: small title
def special(style, t, accent):
    s = lambda big, per: int(min(big, 800 / (per * max(4, len(t)))))        # narrower than the buttons of Instagram at the right side
    if style == "native": return block(((t, "cleanbold", s(66, .56), WHITE, -.012, 4),), 1, .55, 5)
    if style == "stack": return block(((t, "serif", s(190, .40), accent, -.02, 0),), 1, .75, 14, fat=2)
    if style == "candy": return block(((t, "serifitalic", s(184, .42), accent, -.01, 11),), 1, .9, 5, tint=deep(accent), fat=3)
    if style == "colour_key": return block(((t, "bold", s(128, .60), accent, 0, 8),), 1, .6, 7)
    if style == "glow": return block(((t, "serifitalic", s(176, .42), "#ffffff", 0, 0),), 1, 1.0, 16, tint=accent, fat=1)
    return {"quiet_serif": lambda: block(((t, "serifitalic", s(140, .40), "#fbf3df", 0, 0),), 1, .5, 10), "big_sister": lambda: block(((t, "bold", s(104, .56), accent, 0, 0),), 1, .6, 10), "one_word": lambda: block(((t, "serifitalic", s(168, .40), "#f7f0ae", 0, 0),), 1, .5, 9),
            "two_fonts": lambda: block(((t.upper(), "heavyitalic", s(138, .64), accent, 0, 4),), 1, .5, 10), "white_box": lambda: block(((t.upper(), "bold", s(80, .66), WHITE, .01, 0),), 1, 0, 1, accent), "handwritten": lambda: block(((t, "script", s(190, .36), "#f6ead4", 0, 0),), 1, .5, 11)}[style]()
def caption(style, words, now, accent, bright=False):
    """words: list of (text, coloured). now = number of the word she is saying"""
    if style == "glow": return block(((words[now][0].capitalize(), "serif", 104, WHITE, -.01, 0),), 1, 1.0, 14, tint=accent, fat=1)
    small = {"stack": ("cleanbold", 48, 0, 1), "candy": ("cleanbold", 48, 0, 2), "colour_key": ("cleanbold", 58, 0, 4), "quiet_serif": ("cleanbold", 44, 0, 2), "big_sister": ("cleanbold", 54, 0, 2), "two_fonts": ("cleanbold", 54, 0, 2), "handwritten": ("clean", 42, 0, 1), "native": ("cleanbold", 45, -.01, 3)}
    if style == "one_word": return block(((words[now][0], "round", 78, WHITE, -.035, 2 * bright),), 1, .8 if bright else .5, 8)
    f, s, k, o = small[style]; rows = [words]; n = lambda q: sum(len(x[0]) + 1 for x in q)
    if n(words) > 25 and len(words) > 3:                                            # two lines of about the same length, no word alone, no small word at the end of a line
        i = min(range(2, len(words) - 1), key=lambda i: abs(n(words[:i]) - n(words[i:])) + (5 if bare(words[i - 1][0]) in WEAK else 0)); rows = [words[:i], words[i:]]
    return block(tuple(tuple((t, f, s, accent if c else WHITE, k, o + bright) for t, c in r) for r in rows), 1.24, .85 if bright else .55, 7)
LOOK = {"stack": dict(anim="write", per=5), "candy": dict(anim="write", per=5), "colour_key": dict(anim="pop", per=4), "glow": dict(anim="still", per=1), "quiet_serif": dict(anim="still", per=9), "big_sister": dict(anim="still", per=4), "one_word": dict(anim="still", per=1), "two_fonts": dict(anim="still", per=4), "white_box": dict(anim="still", per=4), "handwritten": dict(anim="write", per=8), "native": dict(anim="still", per=8)}
FOR = {"stack": "a hook question, any age, looks like a magazine", "candy": "playful, a warning with a smile, pink packs", "colour_key": "how to, steps, facts, the clearest one", "glow": "one product, soft, pretty light", "quiet_serif": "women of 35 and more, serum, calm voice", "big_sister": "young, advice, a warning, a list", "one_word": "a fast opinion, one long take", "two_fonts": "a hook with a twist, humour", "white_box": "facts, order, how to, a brand that must be clear", "handwritten": "evening, slow, beautiful light", "native": "every advert, looks like typed in the app"}

# ---------- where is her face, where are her hands
def people(src, end):
    """4 pictures a second: face with hair, and hands, as parts of the picture. Saved next to the take."""
    save = Path(src).with_suffix(".people.json")
    if save.exists() and save.stat().st_mtime > Path(src).stat().st_mtime: return json.loads(save.read_text())
    sys.modules.setdefault("tensorflow", None); sys.modules.setdefault("jax", None); import mediapipe as mp
    M = Path(__file__).resolve().parent / "models"; V, B = mp.tasks.vision, mp.tasks.BaseOptions; face = V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=B(model_asset_buffer=(M / "face.task").read_bytes()))); hand = V.HandLandmarker.create_from_options(V.HandLandmarkerOptions(base_options=B(model_asset_buffer=(M / "hand.task").read_bytes()), num_hands=2))
    c = cv2.VideoCapture(str(src)); fps = c.get(5); step = max(1, round(fps / 4)); i = 0; out = []
    while i < (end + 1) * fps and c.grab():
        if i % step == 0:
            x = c.retrieve()[1]; x = cv2.resize(x, (360, 640), interpolation=cv2.INTER_AREA); im = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(x, cv2.COLOR_BGR2RGB)); f = face.detect(im).face_landmarks; box = lambda L: [round(float(v), 3) for v in (min(p.x for p in L), min(p.y for p in L), max(p.x for p in L), max(p.y for p in L))]
            out.append(dict(t=round(i / fps, 2), face=box(f[0]) if f else None, hands=[box(h) for h in hand.detect(im).hand_landmarks]))
        i += 1
    save.write_text(json.dumps(out)); return out
def window(p, P, z, a, b):
    """Middle of the closer view between a and b: her eyes stay in the upper third, her hair is not cut off, on "show" her hand is inside too."""
    Q = [q for q in P if a - .1 <= q["t"] <= b + .1 and q["face"]] or [q for q in P if q["face"]]
    if not Q: return .5, .42
    f = np.median([q["face"] for q in Q], 0); x0, y0, x1, y1 = f; tall = y1 - y0; cx = (x0 + x1) / 2; top = max(0, y0 - .52 * tall); v = 1 / z; cy = min(max(top + v / 2 - .02, (y0 + y1) / 2 + .10 * v), max(v / 2, top + v / 2)) if p != "show" else max(top + v / 2 - .02, (y0 + y1) / 2 + .10 * v)
    if p == "show":
        h = [k for q in Q for k in q["hands"]]
        if h: k = np.median(h, 0); cx = .6 * cx + .4 * (k[0] + k[2]) / 2; cy = .6 * cy + .4 * (k[1] + k[3]) / 2
    if top + v / 2 < cy and p != "show": cy = min(cy, top + v / 2 + .03)
    return round(float(np.clip(cx, v / 2, 1 - v / 2)), 3), round(float(np.clip(cy, v / 2, 1 - v / 2)), 3)
def seen(box, z, x, y):
    """A place of the take as we see it in the closer view"""
    v = 1 / z; X, Y = np.clip(x, v / 2, 1 - v / 2) - v / 2, np.clip(y, v / 2, 1 - v / 2) - v / 2; return (box[0] - X) * z, (box[1] - Y) * z, (box[2] - X) * z, (box[3] - Y) * z
def zoom_at(Z, t): return [z for z in Z if z["at"] <= t + 1e-6][-1]

# ---------- planning
bare = lambda s: re.sub(r"[^a-z0-9%' ]", "", s.lower()).strip()
SIDE = {"left": (.64, .36), "right": (.36, .36), "bottom": (.5, .36)}                 # where the closer view looks, away from the mistake
def find(words, phrase, after=0):
    q = bare(phrase).split(); w = [bare(x["w"]) for x in words]
    for i in range(len(w) - len(q) + 1):
        if w[i:i + len(q)] == q and words[i]["s"] >= after: return i, i + len(q) - 1
    sys.exit(f'"{phrase}" was not found in her words: {" ".join(x["w"] for x in words)}')
def plan(folder, a):
    d = Path(folder); src = d / "take.mp4"; words = json.loads((d / "words.json").read_text(encoding="utf-8")); c = cv2.VideoCapture(str(src)); long = c.get(7) / c.get(5); end = round(min(long, a.to or words[-1]["e"] + .35), 2); P = people(src, end)
    import cuts as C
    own = [round(t, 2) for t in C.find_cuts(str(src))[0] if t < end]; starts = [0] + [i + 1 for i, w in enumerate(words[:-1]) if w["w"][-1] in ".?!"]; nxt = lambda t: min([words[i]["s"] for i in starts if words[i]["s"] > t + .3] + [end]); Z = [dict(at=0, zoom=1.0, why="back", word="start")]
    def step(i, why):
        t = max(0, words[i]["s"] - .07); k = next((o for o in own if -.3 < o - t < (.8 if why == "new" else .3)), None); return dict(at=round(k if k is not None else t, 2), zoom=ZOOM[why], why=why, word=words[i]["w"])
    for ph in a.new: Z.append(step(find(words, ph)[0], "new"))
    for ph in a.strong:
        i, j = find(words, ph); Z.append(step(i, "strong")); n = j - i + 1
        if a.ladder and n >= 3:                                                      # three small steps, one on each word: 1.1, 1.2, 1.3
            Z[-1]["zoom"] = 1.1; Z += [step(i + (n - 1) // 2 or i + 1, "strong") | {"zoom": 1.2}, step(j, "strong") | {"zoom": 1.3}]
    for ph in a.show: Z.append(step(find(words, ph)[0], "show"))
    Z.sort(key=lambda z: z["at"]); full = []
    for k, z in enumerate(Z):                                                        # back with the next sentence, or with a cut of the take
        full.append(z); later = Z[k + 1]["at"] if k + 1 < len(Z) else end
        if z["zoom"] == 1: continue
        back = min([o for o in own if o > z["at"] + .3] + [nxt(z["at"]) - .07 if z["why"] != "show" else max(nxt(z["at"]) - .07, z["at"] + 1.2)])
        if back < later - .5 and back < end - .8: full.append(dict(at=round(back, 2), zoom=1.0, why="back", word=""))
    k = 1
    while k < len(full):                                                             # a view that lasts under half a second flickers, except the three small steps
        stay = (full[k + 1]["at"] if k + 1 < len(full) else end) - full[k]["at"]
        if stay < .5 and not (a.ladder and full[k]["why"] == "strong"): print(f"  left out: {full[k]['why']} zoom at {full[k]['at']} s would last only {stay:.1f} s"); full.pop(k)
        elif full[k]["zoom"] == full[k - 1]["zoom"] == 1: full.pop(k)
        else: k += 1
    for q in a.cover:                                                                # hides a mistake of the take: 23.1-24.7:left = what is at the left side goes out of the picture
        t, _, side = q.partition(":"); u, v = (float(x) for x in t.split("-")); near = lambda t: next((o for o in own if abs(o - t) < .3), t); u, v = near(u), min(near(v), end)
        if side not in SIDE or v - u < .5: sys.exit(f"cover {q}: write from-to:left, right or bottom, at least half a second")
        before = zoom_at(full, u); full = [z for z in full if not u - .5 < z["at"] < v + .3 or z["at"] == 0 and u > .5]; full.append(dict(at=round(u, 2), zoom=1.4, why="cover", word=side))
        if v < end - .5 and not any(v - .01 <= z["at"] < v + .8 for z in full): full.append(dict(at=round(v, 2), zoom=1.0, why="back", word=""))
        full.sort(key=lambda z: z["at"])
    for z in full:
        if z["why"] == "cover": z["x"], z["y"] = SIDE[z["word"]]
    for k, z in [(k, z) for k, z in enumerate(full) if z["why"] != "cover"]: z["x"], z["y"] = window(z["why"], P, z["zoom"], z["at"], full[k + 1]["at"] if k + 1 < len(full) else end)
    keys = []
    for q in a.word:
        why, _, ph = q.partition(":"); ph, _, show = ph.partition("="); i, j = find(words, ph)
        if why not in WHY: sys.exit(f"{why} is no reason for a special word. Reasons: {', '.join(WHY)}")
        keys.append({"from": words[i]["s"], "to": round(min(max(words[j]["e"] + .2, words[i]["s"] + .75), end), 2), "text": show or re.sub(r"[.,!]$", "", " ".join(w["w"] for w in words[i:j + 1])), "why": why, "words": [i, j]})
    T = [t for t in a.title.split("|") if t]; change = [z["at"] for z in full[1:]] + own; stop = min([t for t in change if 2.6 <= t <= 4.6] or [min([w["e"] + .1 for w in words if w["w"][-1] in ".?!" and w["e"] > 2.4] + [3.6])]); stop = min(stop, 4.6)
    if a.title_to: stop = min(a.title_to, end)                                         # adverts that run for months keep it for 5 to 13 s
    p = dict(source="take.mp4", words="words.json", out="final.mp4", to=end, style=a.style, accent=a.accent, title=T, title_to=round(stop, 2) if T else 0, captions=not a.no_captions, special=keys, zooms=full, quiet=[], pack=[[float(v) for v in k.split("-")] for k in a.pack])
    if a.title2:
        ph, _, t2 = a.title2.partition("="); i, _ = find(words, ph); p.update(title2=[t for t in t2.split("|") if t], title2_from=words[i]["s"], title2_to=round(min(words[i]["s"] + 3.4, end), 2))
    places(p, P); return p
def places(p, P):
    """Title above her hair if there is room, if not on her clothes. Captions on her clothes, always at the same height."""
    Z = p["zooms"]; F = lambda a, b: [seen(q["face"], *(zoom_at(Z, q["t"])[k] for k in ("zoom", "x", "y"))) for q in P if q["face"] and a <= q["t"] <= b]; chin = F(0, p["to"]); low = float(np.percentile([f[3] for f in chin], 80)) if chin else .5; p["caption_y"] = round(float(np.clip(low + .075, .60, .76)), 3)
    if p.get("title2"):
        h2 = size(title(p["style"], p["title2"], p["accent"]))[1]; f2 = F(p["title2_from"], p["title2_to"]); p["title2_y"] = round(float(np.clip(max((q[3] for q in f2), default=.5) + .07 + h2 / 2, .60, .80 - h2 / 2)), 3); p["title2_cap_y"] = round(p["title2_y"] - h2 / 2 - .032, 3)
    if p["title"]:
        h = size(title(p["style"], p["title"], p["accent"]))[1]; f = F(0, p["title_to"]); brow = float(np.percentile([q[1] for q in f], 20)) if f else .4        # may lie on her hair, never on her forehead
        if brow - .005 - h > .06 or p["style"] == "white_box": p["title_y"] = round(max(.062 + h / 2, min(brow - .005 - h / 2, .17)), 3)
        else: p["title_y"] = round(float(np.clip(max((q[3] for q in f), default=.5) + (.09 if p["style"] in ("stack", "candy", "colour_key", "glow") else .05) + h / 2, .60, .80 - h / 2)), 3)
        for k in [k for k in p["special"] if p["title_y"] > .5 and k["from"] < p["title_to"]]:
            p["special"].remove(k); print(f"  left out: special word \"{k['text']}\" at {k['from']} s, the title still stands there")
        if p["title_y"] > .5 and p["style"] in ("stack", "candy", "colour_key", "glow"): p["title_cap_y"] = round(p["title_y"] - h / 2 - .032, 3)      # title and captions at the same time, the small line stands above the big one
        elif p["style"] == "native" and p["title_y"] > .5: p["title_cap_y"] = round(min(p["title_y"] + h / 2 + .03, .785), 3)      # the captions run below the title
        elif p["title_y"] > .5: p["quiet"].append([0, p["title_to"]])                  # title and captions would stand in the same place

# ---------- pages of the captions
WEAK = set("a an the my your our his her their this that these those of for to in on at with and but or so if it's i i'm i'd we you it is are was not no very more than as from by its".split())
def split(c, per, far):
    """One thought into pages of about the same length. A page does not end with a small word: "Not great if | your skin gets | crossed easily" """
    n = len(c); L = [len(x["w"]) + 1 for x in c]; full = sum(L); k = max(1, -(-n // per), -(-full // far)); aim = full / k; best = {0: (0, [])}
    for b in range(1, n + 1):
        for a in range(max(0, b - per), b):
            if a not in best: continue
            z = sum(L[a:b]); cost = best[a][0] + ((z - aim) / 6) ** 2 + (30 if z > far + 1 and b - a > 1 else 0) + (3.5 if b < n and bare(c[b - 1]["w"]) in WEAK else 0) + (2 if b - a == 1 and n > 1 else 0)
            if b not in best or cost < best[b][0]: best[b] = (cost, best[a][1] + [c[a:b]])
    return best[n][1]
def pages(p, words, own):
    """Thoughts end at a full stop, a comma, a breath or a cut of the take. A word that stands there big is not repeated small."""
    per = LOOK[p["style"]]["per"]; words = [w for w in words if w["s"] < p["to"]]; big = p["special"]; named = {bare(x) for k in p["special"] if k["why"] == "name" for x in k["text"].split()}; T, cur = [], []
    for i, w in enumerate(words):
        inside = any(a <= w["s"] < b - .12 for a, b in p["quiet"]) or any(k["words"][0] <= i <= k["words"][1] for k in big); n = words[i + 1] if i + 1 < len(words) else None
        if not inside: cur.append(w)
        if cur and (inside or not n or w["w"][-1] in ".?!," or n["s"] - w["e"] > .35 or any(w["e"] - .1 < t <= n["s"] + .1 for t in own)): T.append(cur); cur = []
    out = [g for c in T for g in split(c, per, 20 if per <= 4 else 44)]; R = []
    for k, c in enumerate(out):
        s0 = c[0]["s"]; a = max([s0] + [q["to"] for q in big if q["from"] <= s0 < q["to"]] + [v for u, v in p["quiet"] if u <= s0 < v]); b = min([max(c[-1]["e"] + .3, a + .3), max(out[k + 1][0]["s"], a) if k + 1 < len(out) else p["to"], p["to"]] + [q["from"] for q in big if q["from"] > s0] + [h[0] for h in p["quiet"] if h[0] > s0]); b = min([b] + [z["at"] for z in p["zooms"] if max(a, c[-1]["e"] - .1) < z["at"] < b < z["at"] + .2])        # goes with the zoom, not after it
        if b - a >= .12: R.append((a, b, c, [(re.sub(r"[.,!]$", "", x["w"]), bare(x["w"]) in named) for x in c]))
    return R

# ---------- making it
def layers(p, words, own, bright=lambda t, y: False):
    """Everything that is on the picture: from, to, layer, x, y, how it comes in"""
    s, A = p["style"], p["accent"]; L = []; TT = [(0, p["title_to"], p.get("title_cap_y"))] + ([(p["title2_from"], p["title2_to"], p.get("title2_cap_y"))] if p.get("title2") else [])
    height = lambda a, b: next((y for u, v, y in TT if y and u <= a < v - .12), None) or below(a, b)
    below = lambda a, b: p.get("pack_y", .775) if any(a < v and b > u for u, v in p.get("pack", [])) else p["caption_y"]        # her pack is held up: text goes below the label
    if p["title"]: L.append(dict(a=0, b=p["title_to"], l=title(s, p["title"], A), y=p["title_y"], how=LOOK[s]["anim"], kind="title", slow=s == "handwritten"))
    if p.get("title2"): L.append(dict(a=p["title2_from"], b=p["title2_to"], l=title(s, p["title2"], A), y=p["title2_y"], how=LOOK[s]["anim"], kind="title"))
    for k in p["special"]: L.append(dict(a=k["from"], b=k["to"], l=special(s, k["text"], MEANING[k["why"]] if s == "colour_key" else A), y=k.get("y", height(k["from"], k["to"])), x=k.get("x", .5), how="write" if s in ("handwritten", "stack", "candy") else "still" if s in ("quiet_serif", "one_word") else "pop", kind="special"))
    if p["captions"]:
        for a, b, raw, ws in pages(p, words, own):
            if s in ("one_word", "white_box", "glow"):
                for i, w in enumerate(raw):
                    e = raw[i + 1]["s"] if i + 1 < len(raw) else b; y = height(a, b)
                    if e <= a: continue
                    if s in ("one_word", "glow"): L.append(dict(a=max(a, w["s"]), b=e, l=caption(s, ws, i, A, bright(w["s"], y)), y=y, how="still", kind="caption"))
                    else:
                        L.append(dict(a=max(a, w["s"]), b=e, l=boxed(ws, i, A), y=height(a, b), how="still", kind="caption"))
            else: L.append(dict(a=a, b=b, l=caption(s, ws, 0, A, bright(a, height(a, b))), y=height(a, b), how="still", kind="caption"))
    return L
def boxed(ws, now, accent):
    """capitals in a row, a box in the brand colour behind the word she says"""
    row = (tuple((t.upper(), "caps", 46, WHITE, .02, 2) for t, _ in ws),); rgb, al, R = block(row, 1, .5, 6); one = [block(((t.upper(), "caps", 46, WHITE, .02, 2),), 1, .5, 6)[2][0] for t, _ in ws]; gap = int(46 * .24); x = R[0][2] + sum(o[3] - o[2] + gap for o in one[:now]); w = one[now][3] - one[now][2]; y0, y1 = R[0][0] + 1, R[0][1] - 3
    m = np.zeros_like(al); cv2.rectangle(m, (x - 9, y0 + 4), (x + w + 9, y1), 1, -1); m = cv2.GaussianBlur(cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17))), (0, 0), .8)
    c = np.array([int(accent[k:k + 2], 16) for k in (5, 3, 1)], np.float32); letters = (rgb.min(2) > 150) * al; letters = letters[..., None]; rgb2 = rgb * (1 - m[..., None]) + (c * (1 - letters) + 255 * letters) * m[..., None]; return rgb2, np.maximum(al, m), R
def light(src, Z, fps):
    """Is the cloth behind the captions bright? Then white letters need a darker edge"""
    c = cv2.VideoCapture(str(src)); keep = {}
    def f(t, y):
        k = round(t * 2) / 2
        if k not in keep: c.set(1, round(k * fps)); ok, x = c.read(); keep[k] = cv2.cvtColor(cv2.resize(view(x, zoom_at(Z, k)), (108, 192)), cv2.COLOR_BGR2GRAY) if ok else np.zeros((192, 108), np.uint8)
        g = keep[k][int(y * 192) - 5:int(y * 192) + 5, 30:78]; return bool(g.size and g.mean() > 128)
    return f
def view(f, z):
    h, w = f.shape[:2]; s = max(W / w, H / h) * max(1.0, z["zoom"]); vw, vh = W / s, H / s; cx = float(np.clip(z.get("x", .5) * w, vw / 2, w - vw / 2)); cy = float(np.clip(z.get("y", .42) * h, vh / 2, h - vh / 2)); return cv2.warpAffine(f, np.float32([[s, 0, W / 2 - cx * s], [0, s, H / 2 - cy * s]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def draw(pic, L, t, fps):
    for q in L:
        if not q["a"] - 1e-6 <= t < q["b"]: continue
        n = round((t - q["a"]) * fps); al, sc, wi = 1.0, 1.0, None
        if q["how"] == "pop": sc = (.72, .95, 1.07, 1.03)[n] if n < 4 else 1.0
        if q["how"] == "write": wi = min(1, (t - q["a"] + .12) / ((.45 if q.get("slow") else .24) * len(q["l"][2])))
        put(pic, q["l"], q.get("x", .5), q["y"], al, sc, wi)
def make(path):
    path = Path(path); d = path.parent; import handlog
    log = handlog.filled(d)                                                          # nobody edits a take before her hands were looked at (owner, 26 Dec 2026)
    if log is None and (d / "report.json").exists(): log = [[], []]                  # in the app the checker agent has looked, its flags are in report.json
    if log is None: sys.exit(f"First look at her hands: python handlog.py {d}, then fill in hands.md")
    if log[0]: sys.exit("hands.md is not filled in for the seconds " + ", ".join(log[0]))
    for r in log[1]: print(f"  LOOK  second {r[0]}: {r[4]}")
    p = json.loads(path.read_text(encoding="utf-8")); src = d / p["source"]; out = d / p["out"]; c = cv2.VideoCapture(str(src)); fps = c.get(5); import cuts as C
    small = lambda x: cv2.cvtColor(cv2.resize(x, (180, 320), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(float); one, two = c.read()[1], c.read()[1]; c.set(1, 0); flash = one is not None and two is not None and np.abs(small(one) - small(two)).mean() > 15
    if flash: print("  the very first picture does not fit the second one (scrambled label, other pose): the second one is shown twice, the sound stays")      # 2 of 8 takes, 30 December 2026
    own = [t for t in C.find_cuts(str(src))[0] if .1 < t < p["to"]]; words = json.loads((d / p["words"]).read_text(encoding="utf-8")) if p.get("words") else []; Z = p.get("zooms") or [dict(at=0, zoom=1.0, why="back")]
    for z in Z[1:]:
        k = next((t for t in own if abs(t - z["at"]) < .13), z["at"]); z["at"] = (round(k * fps) - .5) / fps          # exactly on a cut of the take, or there is a flash
    L = layers(p, words, own, light(src, Z, fps)) if p.get("style") else []
    p["_d"] = str(d)
    if L: warn(p, dodge(p, L, people(src, p["to"])), people(src, p["to"]))
    tmp = out.with_suffix(".part.mp4"); shots = []; n = int(round(p["to"] * fps)); run = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "pipe:0", "-i", str(src), "-map", "0:v", "-map", "1:a?", "-t", f"{p['to']:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(tmp)], stdin=subprocess.PIPE)
    for k in range(n):
        ok, f = c.read(); t = k / fps
        if not ok: break
        if k == 0 and flash: f = two
        pic = view(f, zoom_at(Z, t)); draw(pic, L, t, fps); run.stdin.write(pic.tobytes())
        if k % max(1, round(fps / 2)) == 0: s = cv2.resize(pic, (180, 320), interpolation=cv2.INTER_AREA); cv2.putText(s, f"{t:.1f}", (4, 312), 0, .4, (0, 255, 255), 1); shots.append(s)
    run.stdin.close()
    if run.wait(): sys.exit("ffmpeg failed")
    tmp.replace(out); shots += [np.zeros_like(shots[0])] * (-len(shots) % 10); cv2.imwrite(str(out.with_suffix(".jpg")), np.vstack([np.hstack(shots[i:i + 10]) for i in range(0, len(shots), 10)]), [1, 88]); print(f"made {out}, {p['to']:.1f} s, and a board {out.with_suffix('.jpg').name}")
def covered(p, q, y, P):
    """How much of this text would lie on her face at this height, in the view that we see then"""
    w, h = size(q["l"]); X = q.get("x", .5); r = (X - w / 2, y - h / 2, X + w / 2, y + h / 2); Z = p["zooms"]; S = [x for x in P if q["a"] <= x["t"] < q["b"]] or [min(P, key=lambda x: abs(x["t"] - q["a"]))]; V = []
    for x in S:
        if x["face"]: b = seen(x["face"], *(zoom_at(Z, x["t"])[k] for k in ("zoom", "x", "y"))); V.append(max(0, min(r[2], b[2]) - max(r[0], b[0])) * max(0, min(r[3], b[3]) - max(r[1], b[1])) / max(1e-6, (r[2] - r[0]) * (r[3] - r[1])))
    return float(np.mean(V)) if V else 0.0
def dodge(p, L, P):
    """Captions stay at one height. Only when she leans in or a closer view hides something, one that would lie on her face goes lower, or to the top."""
    for q in L:
        if q["kind"] == "title" or p.get("hold") or covered(p, q, q["y"], P) <= .12: continue        # "hold": true in edit.json = the captions stay at one height, also in a very near view
        half = size(q["l"])[1] / 2; Y = [y for y in (.76, .78, .815 - half, .06 + half) if y + half <= .82 and y - half >= .055]; q["y"] = next((y for y in Y if covered(p, q, y, P) <= .12), min(Y + [q["y"]], key=lambda y: covered(p, q, y, P)))
    return L
def warn(p, L, P):
    """Rules that a program can check"""
    say = []; Z = p["zooms"]; n = sum(z["why"] != "back" for z in Z)
    for z in Z:
        if z["why"] not in ZOOM: say.append(f"the zoom at {z['at']} s has no reason (new, strong, show, back, cover). No reason, no zoom")
    if p["title"]:
        t = set(bare(" ".join(p["title"])).split()) - WEAK; f = json.loads((Path(p["_d"]) / p["words"]).read_text(encoding="utf-8"))[:9]
        if t and len(t & {bare(w["w"]) for w in f}) > .7 * len(t): say.append("the title says the same as her first words. The title is the topic, she tells the story")
    if n > p["to"] / 3: say.append(f"{n} zooms in {p['to']:.0f} s are too many. Real reels: about 2 to 4 in 20 s")
    if len(p["special"]) > p["to"] / 3: say.append(f"{len(p['special'])} special words. If many are special, none is. One every 3 to 5 s")
    for q in L:
        if q["kind"] == "caption" and q["b"] - q["a"] < .1: continue
        w, h = size(q["l"]); X = q.get("x", .5); r = (X - w / 2, q["y"] - h / 2, X + w / 2, q["y"] + h / 2); S = [x for x in P if q["a"] <= x["t"] < q["b"]] or [min(P, key=lambda x: abs(x["t"] - q["a"]))]; over = lambda b: max(0, min(r[2], b[2]) - max(r[0], b[0])) * max(0, min(r[3], b[3]) - max(r[1], b[1])) / max(1e-6, (r[2] - r[0]) * (r[3] - r[1]))
        v = lambda x, b: over(seen(b, *(zoom_at(Z, x["t"])[k] for k in ("zoom", "x", "y")))); f = float(np.mean([v(x, x["face"]) if x["face"] else 0 for x in S])); g = float(np.mean([max([v(x, b) for b in x["hands"]] + [0]) for x in S]))
        if f > .12: say.append(f"{q['kind']} at {q['a']:.1f} s lies on her face ({100 * f:.0f}%)")
        if g > .45 and q["kind"] != "caption": say.append(f"{q['kind']} at {q['a']:.1f} s lies on her hand or the product ({100 * g:.0f}%)")
        if r[0] < .03: say.append(f"{q['kind']} at {q['a']:.1f} s is too wide")
        if r[1] < .055 or r[3] > .82: say.append(f"{q['kind']} at {q['a']:.1f} s is under the buttons of Instagram")
    print("\n".join("  LOOK  " + s for s in dict.fromkeys(say)) or "  no warnings"); return say
def tryall(folder, a):
    """Every style at the same four moments: start, a caption, a special word, a zoom"""
    d = Path(folder); rows = []; import cuts as C
    for s in LOOK:
        a.style = s; p = plan(folder, a); words = json.loads((d / "words.json").read_text(encoding="utf-8")); own = C.find_cuts(str(d / "take.mp4"))[0]; c = cv2.VideoCapture(str(d / "take.mp4")); fps = c.get(5); L = layers(p, words, own, light(d / "take.mp4", p["zooms"], fps)); K = p["special"]; Q = [q for q in L if q["kind"] == "caption"]; zs = [z["at"] + .4 for z in p["zooms"] if z["zoom"] > 1]; mid = next((q["a"] + .12 for q in Q if q["a"] > p["title_to"]), 4); T = [.9, mid] + [k["from"] + .5 for k in K[:1]] + zs[:1]; S = []
        for t in (T + [p["to"] * .7, p["to"] * .85])[:4]: c.set(1, round(t * fps)); ok, f = c.read(); pic = view(f, zoom_at(p["zooms"], t)); draw(pic, L, t, fps); S.append(cv2.resize(pic, (270, 480), interpolation=cv2.INTER_AREA))
        r = np.hstack(S); b = np.full((44, r.shape[1], 3), 255, np.uint8); cv2.putText(b, f"{s.replace('_', ' ')}: {FOR[s]}", (8, 30), 0, .72, (30, 30, 30), 2, cv2.LINE_AA); rows.append(np.vstack([b, r]))
    o = d / "styles.jpg"; cv2.imwrite(str(o), np.vstack([np.hstack(rows[i:i + 2]) for i in range(0, len(rows) - 1, 2)]), [1, 86]); print("made", o)

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q.add_argument("do", choices=["plan", "make", "try", "end", "check"]); q.add_argument("path"); q.add_argument("--style", default="quiet_serif", choices=list(LOOK)); q.add_argument("--title", default=""); q.add_argument("--title2", default="", help="words she says=line|line, a second title from there on: the promise after the hook"); q.add_argument("--title-to", type=float, default=0, help="how long the title stays, adverts keep it 5 to 13 s"); q.add_argument("--accent", default="#ffe14d"); q.add_argument("--to", type=float)
    for k in ("strong", "show", "new", "word"): q.add_argument("--" + k, action="append", default=[])
    q.add_argument("--pack", action="append", default=[], help="19-22: she holds the pack up in these seconds, text goes below the label"); q.add_argument("--cover", action="append", default=[], help="23.1-24.7:left hides what is at the left side in these seconds"); q.add_argument("--ladder", action="store_true", help="a strong phrase of three words or more gets three small steps"); q.add_argument("--no-captions", action="store_true"); a = q.parse_args()
    if a.do == "make": make(a.path)
    elif a.do == "check":                                                            # the plan and its warnings without making the video
        d = Path(a.path); p = plan(a.path, a); (d / "edit.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8"); import cuts as C
        src = d / "take.mp4"; own = [t for t in C.find_cuts(str(src))[0] if t < p["to"]]; words = json.loads((d / "words.json").read_text(encoding="utf-8")); p["_d"] = str(d); Q = people(src, p["to"]); warn(p, dodge(p, layers(p, words, own, light(src, p["zooms"], cv2.VideoCapture(str(src)).get(5))), Q), Q); print("PLAN READY")
    elif a.do == "try": tryall(a.path, a)
    elif a.do == "end":
        f = Path(a.path) / "edit.json"; f.write_text(json.dumps(dict(source="take.mp4", out="final.mp4", to=a.to), indent=1), encoding="utf-8"); make(f)
    else:
        p = plan(a.path, a); f = Path(a.path) / "edit.json"; f.write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8"); print("wrote", f, f"\n  title until {p['title_to']} s at height {p.get('title_y', '-')}, captions at {p['caption_y']}"); [print(f"  {z['at']:5.2f} s  x{z['zoom']:<4} {z['why']:6} {z['word']}") for z in p["zooms"]]; [print(f"  {k['from']:5.2f} s  \"{k['text']}\" {k['why']}") for k in p["special"]]
