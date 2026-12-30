"""The library of real reels: study one, store it in the same form as all others, find the right ones, and remember what our own ads used. Free, on this computer.

STUDY   python reels.py look <video.mp4> <folder>          boards of the whole reel with her words, the cuts, the pace, and draft.json to fill in
        python reels.py near <video.mp4> <folder> 5.2      12 pictures close together around one second (how does the pack come in, what happens at a cut)
STORE   python reels.py add <folder>/draft.json            checks the form, gives the next number, writes it into references/reels.jsonl
                                 [--plays 120000 --likes 3400 --followers 21000]   if they are public
                                 [--new-reason]             the reason to stay is one we did not have yet
                                 [--other-reel]             it looks like one we have, but it is another reel
        python reels.py check [--repair]                   is every line of the data in the same form? --repair takes category and names from the tree again
USE     python reels.py find "brow lamination" [--n 6]     which kind of product is it, and the reels that help: the same product first, then the same place and job,
                                                           then the same pack or tool, for the hands. Any name works, also one from a shop page
        python reels.py find --where lips --job cares --out jar    nobody knows the name? Look at the product and say it in these words
                                 [--on brush] [--see "hairs stand up"] [--move pats] [--why change]
        python reels.py categories [--short]               the whole tree, what we have in it and what is too thin
        python reels.py sort <list.csv> [--text title]     puts a list of videos into the categories by their titles, writes <list>_sorted.csv
        python reels.py newkind "nail polish" --category Nails --where nails --job colours --also "nail varnish, gel polish"      a product the tree does not know
        python reels.py words                              the words the data uses for place, job, pack, tool, move, and what we see
        python reels.py reasons                            what people reacted to, counted again from the data
OURS    python reels.py log "<ad>" --product "..." --why change --picture "first picture" --hands "hand job" [--owner "their words"]
        python reels.py ours                               what our last ads used, and what we did not use lately

Our own ads are remembered in campaigns/ads.csv in the working folder. How to read a reel and how to decide with the data: references/recipes.md
The videos are for study only. No name, no link and none of her sentences go into the data."""
import argparse, csv, json, os, re, statistics, subprocess, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

import sorting as G

HERE = Path(__file__).resolve().parent
DATA = Path(os.environ.get("REELS_DATA", HERE.parent / "references/reels.jsonl"))       # another file only for tests
ADS = Path("campaigns/ads.csv")
FORM = {"id": None, "products": [], "voice": "", "hook": {"first_picture": "", "opening": ""}, "why_we_stay": "", "hands": "",
        "product": {"role": "", "comes_in": "", "at_second": None}, "proof": "", "end": "", "feels_real": "",
        "pace": {"changes_in_10_s": None, "longest_piece_s": None, "words_a_second": None, "first_hand_on_face_s": None},
        "reaction": {"likes_per_100_plays": None, "plays_per_follower": None, "looks_like_bought_views": False}}
MAY_BE_EMPTY = {"products", "end", "product.at_second", "pace.words_a_second", "pace.first_hand_on_face_s", "reaction.likes_per_100_plays", "reaction.plays_per_follower"}
CHOICES = ("voice", "hook.opening", "why_we_stay", "product.role", "product.comes_in", "end")             # the same word for the same thing, or nobody can search


def load():
    return [json.loads(line) for line in DATA.read_text(encoding="utf-8").splitlines() if line.strip()] if DATA.exists() else []


def flat(r, before=""):
    out = {}
    for k, v in r.items():
        out |= flat(v, f"{before}{k}.") if isinstance(v, dict) else {before + k: v}
    return out


def plain(text): return re.findall(r"[a-z0-9']+", str(text).lower().replace("\u2019", "'"))


def faults(r, spoken=(), known=None, new_reason=False, other_reel=False):
    """What stops this line from going into the data, and what is only worth a second look."""
    stop, look, f, form = [], [], flat(r), flat(FORM)
    stop += [f"field missing: {k}" for k in form if k not in f] + [f"field nobody knows: {k}" for k in f if k not in form]
    stop += [f"still empty: {k}" for k, v in f.items() if k in form and k not in MAY_BE_EMPTY | {"id"} and v in ("", None)]
    wrong, new = G.product_faults(r, G.book(), known or ()); stop += wrong; look += new
    runs = {tuple(spoken[i:i + 5]) for i in range(len(spoken) - 4)}
    for k, v in f.items():
        if not isinstance(v, str): continue
        if re.search(r"https?:|www\.|@\w", v): stop.append(f"{k}: a link or a name. The data has none")
        w = plain(v)
        if hit := next((w[i:i + 5] for i in range(len(w) - 4) if tuple(w[i:i + 5]) in runs), None): stop.append(f"{k}: her own words, '{' '.join(hit)}'. Say it in yours")
    if known and not stop:
        near = lambda q, k, d: abs((q["pace"][k] or 0) - (r["pace"][k] or 0)) <= d
        if twin := [q["id"] for q in known if q["why_we_stay"] == r["why_we_stay"] and near(q, "words_a_second", .1) and near(q, "changes_in_10_s", .4) and near(q, "longest_piece_s", .3) and {p["kind"] for p in q["products"]} & {p["kind"] for p in r["products"]}]:
            (look if other_reel else stop).append(f"very close to {', '.join(twin)}. Compare with: find {twin[0]}. Really another reel? Then --other-reel")
    for k in CHOICES if known else ():
        have = Counter(flat(x).get(k) for x in known)
        if f.get(k) and f[k] not in have:
            text = f"{k}: '{f[k]}' is new. So far: " + ", ".join(str(a) for a, _ in have.most_common())
            if k == "why_we_stay" and not new_reason: stop.append(text + ". Really new? Then --new-reason, and give it a recipe in recipes.md")
            else: look.append(text)
    return stop, look


# ---------- study

def listen(video):
    """Her words with times, the whole reel."""
    import numpy as np, torch
    if torch.cuda.is_available():
        lib = str(Path(torch.__file__).parent / "lib"); os.environ["PATH"] = lib + os.pathsep + os.environ["PATH"]
        if hasattr(os, "add_dll_directory"): os.add_dll_directory(lib)
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg", "-v", "error", "-t", "180", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "pipe:1"], capture_output=True).stdout
    sound = np.frombuffer(raw, np.float32)
    if len(sound) < 16000: return []
    make = lambda here: WhisperModel("small", device="cuda" if torch.cuda.is_available() else "cpu", compute_type="int8", local_files_only=here)
    try: model = make(True)                    # already on this computer: works without internet
    except Exception: model = make(False)      # the first time it is downloaded
    found, _ = model.transcribe(sound, word_timestamps=True, vad_filter=True, condition_on_previous_text=False, beam_size=1, temperature=0.0)
    return [(w.word.strip(), round(float(w.start), 2), round(float(w.end), 2)) for s in found if s.no_speech_prob < .6 for w in s.words or []]


def pace(cuts, seconds, words, hand):
    """The same way of counting as for the first reels: cuts in the first 30 s, words in the first 45 s."""
    end = min(30, seconds); c = [t for t in cuts if t < end]; e = [0, *c, end]; w = [x for x in words if x[1] < 45]
    return {"changes_in_10_s": round(len(c) / end * 10, 1), "longest_piece_s": round(max(b - a for a, b in zip(e, e[1:])), 1),
            "words_a_second": round(len(w) / max(1, w[-1][2] - w[0][1]), 1) if len(w) > 5 else None, "first_hand_on_face_s": hand}


def lips(video, words):
    """How often her lips open and close in a second while we hear words, the middle of six pieces of 2.5 s. Checked by eye on 26 December 2026: talking 1.6 to 3, a voice laid over 0 to 0.5. In between: some of both, look at her mouth."""
    import cv2, learn, mediapipe as mp
    V, B = mp.tasks.vision, mp.tasks.BaseOptions; face = V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=B(model_asset_buffer=(learn.MODELS / "face.task").read_bytes()), num_faces=1))
    cap = cv2.VideoCapture(str(video)); fps = cap.get(5) or 30; step = max(1, round(fps / 14)); found = []
    for q in (.04, .2, .36, .52, .68, .84) if words else ():
        cap.set(cv2.CAP_PROP_POS_MSEC, 1000 * words[int(len(words) * q)][1]); S = []
        for i in range(int(2.5 * fps)):
            if not cap.grab(): break
            if i % step: continue
            g = cap.retrieve()[1]; h, w = g.shape[:2]; g = cv2.resize(g, (360, int(360 * h / w)), interpolation=cv2.INTER_AREA); r = face.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(g, cv2.COLOR_BGR2RGB))).face_landmarks
            if r: at = lambda k: (r[0][k].x * 360, r[0][k].y * g.shape[0]); far = lambda a, b: ((at(a)[0] - at(b)[0]) ** 2 + (at(a)[1] - at(b)[1]) ** 2) ** .5; S.append(far(13, 14) / max(1, far(10, 152)))
        if len(S) < 22: continue                                   # her face is not in this piece
        n, open_, low, high = 0, False, S[0], S[0]
        for x in S:                                                # one opening: the lips part by more than 1.2% of her face, and close again
            if open_: high = max(high, x); (low, open_) = (x, False) if high - x > .012 else (low, open_)
            else:
                low = min(low, x)
                if x - low > .012: open_, high, n = True, x, n + 1
        found.append(n / (len(S) * step / fps))
    return round(statistics.median(found), 1) if found else None


def boards(video, folder, words, cuts, step=.5, across=12, down=5):
    """Two pictures a second, 30 s on one board. Red line: a cut was just before this picture."""
    import cv2, numpy as np
    W, H, cap = 150, 266, cv2.VideoCapture(str(video)); fps = cap.get(5) or 30; total = int(cap.get(7)); want = {round(i * step * fps): i * step for i in range(int(total / fps / step) + 1)}; cells, i = [], 0
    while cap.grab():
        if i in want:
            t = want[i]; ok, f = cap.retrieve(); s = min(W / f.shape[1], H / f.shape[0]); g = cv2.resize(f, (int(f.shape[1] * s), int(f.shape[0] * s)), interpolation=cv2.INTER_AREA)
            box = np.zeros((H + 34, W, 3), np.uint8); y, x = (H - g.shape[0]) // 2, (W - g.shape[1]) // 2; box[y:y + g.shape[0], x:x + g.shape[1]] = g
            if any(t - step < c <= t for c in cuts): box[:H, :4] = (40, 40, 255)
            said = " ".join(w for w, a, _ in words if t <= a < t + step).encode("ascii", "ignore").decode()
            cv2.putText(box, f"{t:.1f}", (4, H + 13), 0, .38, (120, 230, 255), 1, cv2.LINE_AA); cv2.putText(box, said[:26], (4, H + 28), 0, .35, (255, 255, 255), 1, cv2.LINE_AA)
            cells.append(cv2.copyMakeBorder(box, 0, 3, 0, 2, cv2.BORDER_CONSTANT, value=(80, 80, 80)))
        i += 1
    made, size = [], across * down
    for n in range(0, len(cells), size):
        part = cells[n:n + size]; part += [np.zeros_like(part[0])] * (-len(part) % across); p = folder / f"board_{n // size + 1}.jpg"
        cv2.imwrite(str(p), np.vstack([np.hstack(part[k:k + across]) for k in range(0, len(part), across)]), [cv2.IMWRITE_JPEG_QUALITY, 86]); made.append(p.name)
    return made


def look(a):
    sys.path.insert(0, str(HERE)); import cuts as C, learn
    video, folder = Path(a.video), Path(a.folder); folder.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(2) as pool:                                   # three programs that do not need each other
        c, h = pool.submit(C.find_cuts, str(video)), pool.submit(learn.see, (str(video), [])); words = listen(video)
        (cut, seconds), hands = c.result(), h.result()
    cut = [float(t) for t in cut]; first = hands["apply_at"][0] if hands["apply_at"] else None
    move = lips(video, words); voice = "nobody talks" if len(words) < 12 else "" if move is None else "she talks" if move >= 1.5 else "laid over" if move < .7 else ""
    made = boards(video, folder, words, cut); (folder / "words.json").write_text(json.dumps(words, ensure_ascii=False), encoding="utf-8")
    lines, now = [], []
    for w in words:
        now.append(w)
        if w[0][-1:] in ".?!" or len(now) > 24: lines.append(f"{now[0][1]:6.1f}  " + " ".join(x[0] for x in now)); now = []
    if now: lines.append(f"{now[0][1]:6.1f}  " + " ".join(x[0] for x in now))
    (folder / "words.txt").write_text("\n".join(lines), encoding="utf-8")
    K = G.book(); sure, weak = G.scan(" ".join(w for w, _, _ in words) + " " + a.text.replace("#", " "), K); blank = {"where": [], "job": [], "out": [], "on": [], "move": [], "see": []}
    d = json.loads(json.dumps(FORM)); d["products"] = [G.fill({"kind": k, **blank}, K) for k, _ in sure.most_common()] or [{"kind": "", "category": "", **blank, "also": []}]; d["pace"] = pace(cut, seconds, words, first); d["voice"] = voice; f = folder / "draft.json"
    if f.exists(): old = json.loads(f.read_text(encoding="utf-8")); d = d | old | {"pace": d["pace"], "voice": old.get("voice") or voice}          # what was filled in by eye stays
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{seconds:.1f} s, {len(words)} words, cuts at {cut}\n{d['pace']}\nHer lips move {move} times a second: {d['voice'] or 'some of both or no face, look at her mouth yourself'}\nLook at {', '.join(made)}, read words.txt, then fill in {f}\n\nWords that the data already uses, take the same when it is the same thing:")
    R = load(); [print(f"  {k:18}", ", ".join(str(x) for x, _ in Counter(flat(r).get(k) for r in R).most_common())) for k in CHOICES]; vocabulary(a)
    print("\nShe NAMES these (or the text under the video does), they stand in the draft already with their category: " + (", ".join(sure) or "none") + (f". Perhaps also: {', '.join(weak)}" if weak else "") + "\nLook if it is true. Take out what is only mentioned in passing, and add every product she uses without naming it. Category, place, job and names fill themselves in from the kind.")


def near(a):
    import cv2, numpy as np
    cap = cv2.VideoCapture(a.video); Path(a.folder).mkdir(parents=True, exist_ok=True); row = []
    for j in range(12):
        t = max(0, a.second + (j - 6) * .125); cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, x = cap.read(); x = cv2.resize(x, (260, int(260 * x.shape[0] / x.shape[1]))) if ok else np.zeros((462, 260, 3), np.uint8)
        cv2.putText(x, f"{t:.2f}", (6, 24), 0, .7, (0, 0, 0), 4); cv2.putText(x, f"{t:.2f}", (6, 24), 0, .7, (120, 230, 255), 1, cv2.LINE_AA); row.append(x)
    h = min(x.shape[0] for x in row); row = [x[:h] for x in row]; p = Path(a.folder) / f"near_{a.second:g}.jpg"; cv2.imwrite(str(p), np.vstack([np.hstack(row[:6]), np.hstack(row[6:])]), [cv2.IMWRITE_JPEG_QUALITY, 88]); print(p)


# ---------- store

def add(a):
    f = Path(a.draft); r = json.loads(f.read_text(encoding="utf-8")); R = load(); w = f.parent / "words.json"; spoken = plain(" ".join(x[0] for x in json.loads(w.read_text(encoding="utf-8")))) if w.exists() else []
    if r.get("id"): sys.exit(f"This one is in the data already, as {r['id']}")
    r["products"] = [G.fill(p, G.book()) for p in r.get("products") or []]
    x = r.setdefault("reaction", dict(FORM["reaction"]))
    if a.likes is not None and a.plays: x["likes_per_100_plays"] = round(100 * a.likes / a.plays, 1)
    if a.plays and a.followers: x["plays_per_follower"] = round(a.plays / a.followers, 2)
    if x.get("likes_per_100_plays") is not None and x.get("plays_per_follower") is not None: x["looks_like_bought_views"] = x["likes_per_100_plays"] <= .5 and x["plays_per_follower"] > 10
    stop, see = faults(r, spoken, R, a.new_reason, a.other_reel); [print("  LOOK ", s) for s in see]
    if stop: print(*("  STOP  " + s for s in stop), sep="\n"); sys.exit(1)
    r["id"] = f"R{max((int(q['id'][1:]) for q in R), default=-1) + 1:02d}"; r = {k: r[k] for k in FORM}
    with DATA.open("a", encoding="utf-8", newline="\n") as o: o.write(json.dumps(r, ensure_ascii=False) + "\n")
    f.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{r['id']} is in the data, {len(R) + 1} reels now. Add {r['id']} to 'Seen in' of its recipe in references/recipes.md, with its 'feels real' if that is something new")


def check(a):
    R = load(); A = G.ads(); K = G.book(); bad = 0
    if a.repair:
        for L, f in ((R, DATA), (A, G.ADS)):
            for x in L: x["products"] = [G.fill(p, K) for p in x["products"]]
            f.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in L), encoding="utf-8", newline="\n")
    for r in R:
        for s in faults(r)[0]: bad += 1; print(r.get("id"), s)
    for r in R + A:
        for s in G.product_faults(r, K)[0]: bad += 1; print(r.get("id"), s)
    for i, n in Counter(r.get("id") for r in R).items():
        if n > 1: bad += 1; print(i, "is there", n, "times")
    P = [p for r in R for p in r["products"]]; dark = Counter(f for p in P for f in G.FIELDS[:-1] if "unknown" in p[f]); print(f"{len(P)} products in them, {sum(map(G.used, P))} are put on, the others only shown. Unknown: " + ", ".join(f"{k} {n}" for k, n in dark.most_common()))
    print(f"{len(R)} reels and {len(A)} running ads, " + (f"{bad} faults" if bad else "all in the same form")); sys.exit(bool(bad))


# ---------- use

def liked(r): return r["reaction"]["likes_per_100_plays"]


def card(r, P=()):
    s = r["product"]["at_second"]; p = r["pace"]
    N = list(dict.fromkeys([q["kind"] for q in P] + [q["kind"] for q in r["products"]])); N = ", ".join(N[:4]) + (f" and {len(N) - 4} more" if len(N) > 4 else "") or "no product"
    print(f"\n{r['id']}  {N}  |  {r['why_we_stay']}  |  {r['voice']}  |  likes per 100 plays: {liked(r) if liked(r) is not None else 'not public'}", *G.show(P), sep="\n")
    print(f"  first picture  {r['hook']['first_picture']}  (opens with: {r['hook']['opening']})\n  hands          {r['hands']}\n  product        {r['product']['role']}, {r['product']['comes_in']}{f', at {s} s' if s is not None else ''}\n  proof, end     {r['proof']}  /  {r['end'] or 'end not known'}\n  feels real     {r['feels_real']}\n  pace           {p['changes_in_10_s']} changes in 10 s, longest piece {p['longest_piece_s']} s, {p['words_a_second']} words a second")


def find(a):
    """The kind first, then the reels: the same product, the same place and job, the same pack or tool."""
    R, A = load(), G.ads(); text = " ".join(a.words); own = {f: getattr(a, f) for f in ("where", "job", "out", "on", "move", "see") if getattr(a, f)}; why = lambda r: not a.why or r["why_we_stay"] == a.why
    if text.upper() in {r["id"] for r in R}: return card(*next((r, r["products"]) for r in R if r["id"] == text.upper()))
    if not text and not own: F = sorted(filter(why, R), key=lambda r: -(liked(r) or -1)); print(f"{len(F)} reels" + (f", the first {a.n}" if len(F) > a.n else "")); return [card(r) for r in F[:a.n]]
    K = G.book(R + A); u = G.understand(text, K) if text else {"kinds": [], "where": [], "by": "your words", "read": {}, "left": [], "rest": []}; have = {f: {x for r in R + A for p in r["products"] for x in p[f]} | ({x for v in K.values() for x in v[f]} if f in ("where", "job") else set()) for f in own}
    if bad := [f"--{f} {v}: nobody uses this word. The words: {', '.join(sorted(have[f]))}" for f, v in own.items() if v not in have[f]]: sys.exit("\n".join(bad))
    ok = lambda p: all(v in p[f] for f, v in own.items())
    if not own and not a.why and "routine" in G.words(text) and (u["by"] in ("nothing", "too many", "place") or not u["kinds"]):          # a routine is no product but several, one after the other
        STEPS = ["Cleansers", "Exfoliators & peels", "Toners & mists", "Serums", "Eye care", "Moisturisers", "Sun care"]; steps = lambda r: [c for c in dict.fromkeys(p["category"] for p in r["products"] if G.used(p))]; area = next((c["area"] for c in G.tree()["categories"] if set(G.words(c["area"])) <= set(G.words(text))), "Skincare"); mine = {c["category"] for c in G.tree()["categories"] if c["area"] == area}; T = [r for r in R if r["why_we_stay"] == "routine" and len(mine & set(steps(r))) > 1]
        print("A routine is no category, it is several products one after the other" + (f": {' > '.join(STEPS)}" if area == "Skincare" else "") + f". Each of them has its own reels, ask for the product too.\n{len(T)} reels where the routine is the reason to stay, the best liked first" + (f", the first {a.n}" if len(T) > a.n else ""))
        return [print(f"{r['id']}  {' > '.join(steps(r))}  |  {r['voice']}  |  likes per 100 plays: {liked(r) if liked(r) is not None else 'not public'}\n    {r['hands']}") for r in sorted(T, key=lambda r: -(liked(r) or -1))[:a.n]]
    if u["by"] == "too many" and not own: print(f"'{text}' can be many things: " + "; ".join(f"{k} ({K[k]['where'][0]})" for k in u["kinds"]) + ". Say which one, or add --where"); return
    if text and u["by"] == "nothing" and not own:                          # no product, maybe a word from the descriptions: shine, basket, towel
        T = [r for r in R if why(r) and all(w.lower() in json.dumps({**r, "products": [{k: v for k, v in p.items() if k != "also"} for p in r["products"]]}, ensure_ascii=False).lower() for w in a.words)]
        if T: print(f"Not a product we know. {len(T)} reels have it in their description" + (f", the first {a.n}" if len(T) > a.n else "")); return [card(r) for r in sorted(T, key=lambda r: -(liked(r) or -1))[:a.n]]
        print(f"I DO NOT KNOW '{text}'. Do not guess and do not take just any reel. Look at the product, then ask again in these words, for example: find --where lips --job cares --out jar"); return vocabulary(a)
    where = [own["where"]] if "where" in own else u["where"]; jobs = [own["job"]] if "job" in own else [j for k in u["kinds"] for j in K[k]["job"]]
    print(f"{text or 'Your words'}: " + ("; ".join(f"{K[k]['area']} > {K[k]['category']} > {k}" for k in u["kinds"]) if u["kinds"] else "no kind with this name yet") + f"  |  goes on: {', '.join(where) or 'say it with --where'}  |  job: {', '.join(dict.fromkeys(jobs)) or 'say it with --job'}  |  known by: {u['by']}")
    for x, y in u["read"].items(): print(f"  read '{x}' as '{y}'")
    if u["left"]: print(f"  words I do not know: {', '.join(u['left'])}. A brand? Fine. Or does one of them say what the product is? Then say it with --where, --job, --out")
    pack = {o for v in K.values() for o in v["out"] if set(G.words(o)) & set(u["rest"])}
    if pack: print(f"  The name says how it comes out: {', '.join(sorted(pack))}. Reels with such a pack come first.")
    for w in u["rest"] if not pack else (): print(f"  '{w}' was not used. We know it from: {', '.join(sorted(k for k, v in K.items() if any(w in n for n in v['names'])))}")
    if u["by"] == "place" and "job" not in own: print("  Only the place is clear. Its job decides which reels help. For this place we have: " + "; ".join(f"{k} ({', '.join(v['job'])})" for k, v in K.items() if set(where) & v["places"]))
    seen, steps = set(), []
    if u["kinds"]: steps.append(("THE SAME PRODUCT", lambda p: p["kind"] in u["kinds"] and ok(p)))
    if where: steps.append(("THE SAME PLACE" + (" AND JOB" if jobs else ""), lambda p: set(where) & set(p["where"]) and (not jobs or set(jobs) & set(p["job"])) and ok(p)))
    elif own: steps.append(("WHAT YOU ASKED FOR", ok))
    if pages := list(dict.fromkeys(filter(None, (G.page(K[k]["category"]) for k in u["kinds"])))): print("  What to show and what the hands do: references/" + "  and  ".join(pages))
    if u["kinds"] and not any(p["kind"] in u["kinds"] for x in R + A for p in x["products"]): print("  WE HAVE NO REEL AND NO AD WITH IT YET. Below is only what comes nearest.")
    like = G.profile(R + A, u["kinds"], K) if u["kinds"] else {f: {v} for f, v in own.items()}
    main = lambda f: own.get(f) or next((x for x, _ in sum((K[k][f] for k in u["kinds"]), Counter()).most_common() if x not in ("unknown", "not put on", "fingertips", "both hands", "one hand", "its own tip", "back of the hand")), None)
    out, on = main("out"), main("on"); left, good = a.n, 0
    near = {K[k]["area"] for k in u["kinds"]}
    if near and not any(test(p) for _, test in steps for r in R for p in r["products"]): steps.append((f"THE NEAREST WE HAVE, ALSO FROM {', '.join(near).upper()}", lambda p: p["kind"] in K and K[p["kind"]]["area"] in near and set(p["job"]) & set(jobs)))
    if out or on: steps.append((f"OTHER PRODUCTS, ONLY FOR THE HANDS ({', '.join(x for x in (out, on) if x)})", lambda p: (out in p["out"] or on in p["on"]) and "unknown" not in p["where"]))
    for n, (title, test) in enumerate(steps):
        F = [(r, P) for r, P in G.pick(R, test, like, pack) if r["id"] not in seen and why(r)]; put = [x for x in F if any(map(G.used, x[1]))]; big = [x for x in put if G.about(x[0])]; seen |= {r["id"] for r, _ in F}
        if title.startswith("OTHER"):
            if good >= 5: break
            F = put
        else: good += len(big)
        if not F: continue
        print(f"\n=== {title}: {len(F)} reels" + (f", {len(put)} show how it is put on, {len(big)} of them are really about it" if not title.startswith("OTHER") else "") + (f", the first {left}" if len(F) > left else "")); [card(r, P) for r, P in F[:left]]; left -= min(left, len(F))
        if left <= 0 and good >= 5: break
        left = max(left, 2)
    if not seen: print("\nNothing near. How does it come out and what is it put on with? Ask again with --out or --on, for example: find --out \"brush in the lid\"")
    if good < 5: print(f"\nTOO THIN, only a hint: {good} reels are really about such a product and show how it is put on. Say so to the user, and look at running ads of this kind first (research.md).")
    B = [(r, P) for r, P in G.pick(A, lambda p: (p["kind"] in u["kinds"]) if u["kinds"] else set(where) & set(p["where"]) and (not jobs or set(jobs) & set(p["job"]))) if not r.get("same_ad_as")]
    if B: print(f"\n=== RUNNING ADS OF THIS KIND: {len(B)}, the longest first"); [print(f"{r['id']}  {r['days']} days  {', '.join(dict.fromkeys(p['kind'] for p in r['products']))}  |  {', '.join(P[0]['move'])}  |  we see: {', '.join(P[0]['see'])}" + (f"  |  {r['shows']}" if r.get("shows") else f"  |  {r['product_percent']} % of the words about the product")) for r, P in sorted(B, key=lambda x: -x[0]["days"])]


def vocabulary(a):
    R = load() + G.ads()
    for f in G.FIELDS[:-1]: print(f"  --{f:6}", ", ".join(f"{x} {n}" for x, n in Counter(x for r in R for p in r["products"] for x in p[f]).most_common()))


def categories(a): G.table(load(), G.ads(), a.short)


def sort(a):
    """A list of new videos: which category does each one belong to? From its title, so only as good as the title."""
    f = Path(a.list); L = list(csv.DictReader(f.open(encoding="utf-8-sig"))); K = G.book(); N = Counter(); out = []
    if not L or a.text not in L[0]: sys.exit(f"no column '{a.text}'. The columns: {', '.join(L[0]) if L else 'the list is empty'}")
    for x in L:
        sure, weak = G.scan(x[a.text], K); k = list(sure) or list(weak); c = list(dict.fromkeys(K[i]["category"] for i in k)); N.update(c[:1] or ["not said in the title"]); out.append({**x, "category": c[0] if c else "", "kinds": ", ".join(k), "sure": "yes" if sure else "perhaps" if weak else ""})
    o = f.with_name(f.stem + "_sorted.csv")
    with o.open("w", newline="", encoding="utf-8") as w: d = csv.DictWriter(w, list(out[0])); d.writeheader(); d.writerows(out)
    print(f"{len(L)} videos"); [print(f"  {n:5}  {c}") for c, n in N.most_common()]; print("written:", o, "\nThe title says what a video is about, not what the hands do. Look at a video before it goes into the data.")


def newkind(a):
    t = G.tree(); C = {c["category"].lower(): c for c in t["categories"]}; K = G.book(); u = G.understand(a.name, K)
    if a.name in K: sys.exit(f"{a.name} is in the tree already: {K[a.name]['area']} > {K[a.name]['category']}")
    if u["by"] == "name" and not a.sure: sys.exit(f"'{a.name}' is understood already as {', '.join(u['kinds'])}. Really another product? Then --sure")
    if a.category.lower() not in C: sys.exit(f"no category '{a.category}'. The categories: {', '.join(c['category'] for c in t['categories'])}")
    cut = lambda s: [x.strip() for x in s.split(",") if x.strip()]; C[a.category.lower()]["kinds"].append({"kind": a.name, "where": cut(a.where), "job": cut(a.job), "also": cut(a.also)}); G.save_tree(t); print(f"{a.name} is in the tree now, under {C[a.category.lower()]['area']} > {C[a.category.lower()]['category']}")


def reasons(a):
    G = {}; [G.setdefault(r["why_we_stay"], []).append(r) for r in load()]; mid = lambda v: f"{statistics.median(v):.1f}" if v else "-"; rows = []
    for k, L in G.items():
        K = [r for r in L if liked(r) is not None]; rows.append((statistics.median([liked(r) for r in K]) if K else -1, k, len(L), len(K), mid([r["pace"]["changes_in_10_s"] for r in L]), mid([r["pace"]["words_a_second"] for r in L if r["pace"]["words_a_second"]])))
    print(f"{'why we stay':18}{'reels':>6}{'with likes':>12}{'likes per 100':>15}{'changes in 10 s':>17}{'words a second':>16}"); [print(f"{k:18}{n:6}{m:12}{(f'{s:.1f}' if s >= 0 else '-'):>15}{c:>17}{w:>16}") for s, k, n, m, c, w in sorted(rows, reverse=True)]
    print("\nSmall groups and different creators: a direction, not a rule. Real numbers from the client's own accounts count more.")


# ---------- ours

from different import COLS, made, save          # one memory for both tools, the whole card of an ad is in it


def log(a):
    A = made(); old = next((x for x in A if x["ad"] == a.ad), None); new = {"product": a.product, "why_we_stay": a.why, "first_picture": a.picture, "hands": a.hands, "owner": a.owner}
    if old: old.update({k: v for k, v in new.items() if v})
    else:
        if miss := [k for k in COLS[2:6] if not new[k]]: sys.exit("a new ad needs: " + ", ".join(miss))
        A.append({**{k: "" for k in COLS}, "date": date.today().isoformat(), "ad": a.ad, **{k: v or "" for k, v in new.items()}})
    save(A); ours(a)


def ours(a):
    A = made(); print(len(A), "ads of ours so far" + ("" if A else ". Nothing to avoid yet"))
    for x in A[-8:]: print(f"\n  {x['date']}  {x['ad']}  ({x['product']})\n    we stay because: {x['why_we_stay']}\n    first picture:   {x['first_picture']}\n    hands:           {x['hands']}" + (f"\n    the owner:       {x['owner']}" if x["owner"] else ""))
    if A: last = [x["why_we_stay"] for x in A[-4:]]; print("\nUsed in the last four:", ", ".join(dict.fromkeys(last)) + ".\nNot used by us yet:", ", ".join(k for k, _ in Counter(r["why_we_stay"] for r in load()).most_common() if k not in {x["why_we_stay"] for x in A}))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = p.add_subparsers(dest="do", required=True)
    q = s.add_parser("look"); q.add_argument("video"); q.add_argument("folder"); q.add_argument("--text", default="", help="the text under the video, it often names the product when she does not"); q.set_defaults(f=look)
    q = s.add_parser("near"); q.add_argument("video"); q.add_argument("folder"); q.add_argument("second", type=float); q.set_defaults(f=near)
    q = s.add_parser("add"); q.add_argument("draft"); [q.add_argument(x, type=int) for x in ("--plays", "--likes", "--followers")]; q.add_argument("--new-reason", action="store_true"); q.add_argument("--other-reel", action="store_true"); q.set_defaults(f=add)
    q = s.add_parser("find"); q.add_argument("words", nargs="*"); [q.add_argument("--" + x) for x in ("why", "where", "job", "out", "on", "move", "see")]; q.add_argument("--n", type=int, default=6); q.set_defaults(f=find)
    q = s.add_parser("log"); q.add_argument("ad"); [q.add_argument(x, default="") for x in ("--product", "--why", "--picture", "--hands", "--owner")]; q.set_defaults(f=log)
    for n, g in (("check", check), ("reasons", reasons), ("ours", ours), ("words", vocabulary)): s.add_parser(n).set_defaults(f=g)
    s.choices["check"].add_argument("--repair", action="store_true")
    q = s.add_parser("categories"); q.add_argument("--short", action="store_true"); q.set_defaults(f=categories)
    q = s.add_parser("sort"); q.add_argument("list"); q.add_argument("--text", default="title"); q.set_defaults(f=sort)
    q = s.add_parser("newkind"); q.add_argument("name"); [q.add_argument("--" + x, required=x != "also", default="") for x in ("category", "where", "job", "also")]; q.add_argument("--sure", action="store_true"); q.set_defaults(f=newkind)
    a = p.parse_args(); a.f(a)
