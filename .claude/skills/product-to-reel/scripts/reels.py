"""The library of real reels: study one, store it in the same form as all others, find the right ones, and remember what our own ads used. Free, on this computer.

STUDY   python reels.py look <video.mp4> <folder>          boards of the whole reel with her words, the cuts, the pace, and draft.json to fill in
        python reels.py near <video.mp4> <folder> 5.2      12 pictures close together around one second (how does the pack come in, what happens at a cut)
STORE   python reels.py add <folder>/draft.json            checks the form, gives the next number, writes it into reels.jsonl
                                 [--plays 120000 --likes 3400 --followers 21000]   if they are public
                                 [--new-reason]             the reason to stay is one we did not have yet
                                 [--other-reel]             it looks like one we have, but it is another reel
        python reels.py check                              is every line of the data in the same form?
USE     python reels.py find serum [--why change] [--n 8]  the lines that fit, short, best liked first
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

HERE = Path(__file__).resolve().parent
import made
DATA = Path(os.environ.get("REELS_DATA", HERE.parent / "references/reels.jsonl"))       # another file only for tests
MINE = DATA if "REELS_DATA" in os.environ else made.grow("reels.jsonl"); LETTER = "R" if MINE == DATA or MINE.parent == made.REF else "M"      # a partner's own reels stay in his working folder, M01, M02 ...
ADS = Path("campaigns/ads.csv")
FORM = {"id": None, "product_kind": "", "voice": "", "hook": {"first_picture": "", "opening": ""}, "why_we_stay": "", "hands": "",
        "product": {"role": "", "comes_in": "", "at_second": None}, "proof": "", "end": "", "feels_real": "",
        "pace": {"changes_in_10_s": None, "longest_piece_s": None, "words_a_second": None, "first_hand_on_face_s": None},
        "reaction": {"likes_per_100_plays": None, "plays_per_follower": None, "looks_like_bought_views": False}}
MAY_BE_EMPTY = {"end", "product.at_second", "pace.words_a_second", "pace.first_hand_on_face_s", "reaction.likes_per_100_plays", "reaction.plays_per_follower"}
CHOICES = ("voice", "hook.opening", "why_we_stay", "product.role", "product.comes_in", "end")             # the same word for the same thing, or nobody can search


def load():
    return [json.loads(line) for f in dict.fromkeys((DATA.resolve(), MINE.resolve())) if f.exists() for line in f.read_text(encoding="utf-8").splitlines() if line.strip()]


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
    runs = {tuple(spoken[i:i + 5]) for i in range(len(spoken) - 4)}
    for k, v in f.items():
        if not isinstance(v, str): continue
        if re.search(r"https?:|www\.|@\w", v): stop.append(f"{k}: a link or a name. The data has none")
        w = plain(v)
        if hit := next((w[i:i + 5] for i in range(len(w) - 4) if tuple(w[i:i + 5]) in runs), None): stop.append(f"{k}: her own words, '{' '.join(hit)}'. Say it in yours")
    if known and not stop:
        near = lambda q, k, d: abs((q["pace"][k] or 0) - (r["pace"][k] or 0)) <= d
        if twin := [q["id"] for q in known if q["why_we_stay"] == r["why_we_stay"] and near(q, "words_a_second", .1) and near(q, "changes_in_10_s", .4) and near(q, "longest_piece_s", .3) and set(plain(q["product_kind"])) & set(plain(r["product_kind"]))]:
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
    move = lips(video, words); voice = "" if move is None else "she talks" if move >= 1.5 else "laid over" if move < .7 else ""
    made = boards(video, folder, words, cut); (folder / "words.json").write_text(json.dumps(words, ensure_ascii=False), encoding="utf-8")
    lines, now = [], []
    for w in words:
        now.append(w)
        if w[0][-1:] in ".?!" or len(now) > 24: lines.append(f"{now[0][1]:6.1f}  " + " ".join(x[0] for x in now)); now = []
    if now: lines.append(f"{now[0][1]:6.1f}  " + " ".join(x[0] for x in now))
    (folder / "words.txt").write_text("\n".join(lines), encoding="utf-8")
    d = json.loads(json.dumps(FORM)); d["pace"] = pace(cut, seconds, words, first); d["voice"] = voice; f = folder / "draft.json"
    if f.exists(): old = json.loads(f.read_text(encoding="utf-8")); d = d | old | {"pace": d["pace"], "voice": old.get("voice") or voice}          # what was filled in by eye stays
    f.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{seconds:.1f} s, {len(words)} words, cuts at {cut}\n{d['pace']}\nHer lips move {move} times a second: {d['voice'] or 'some of both or no face, look at her mouth yourself'}\nLook at {', '.join(made)}, read words.txt, then fill in {f}\n\nWords that the data already uses, take the same when it is the same thing:")
    R = load(); [print(f"  {k:18}", ", ".join(str(x) for x, _ in Counter(flat(r).get(k) for r in R).most_common())) for k in CHOICES]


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
    x = r.setdefault("reaction", dict(FORM["reaction"]))
    if a.likes is not None and a.plays: x["likes_per_100_plays"] = round(100 * a.likes / a.plays, 1)
    if a.plays and a.followers: x["plays_per_follower"] = round(a.plays / a.followers, 2)
    if x.get("likes_per_100_plays") is not None and x.get("plays_per_follower") is not None: x["looks_like_bought_views"] = x["likes_per_100_plays"] <= .5 and x["plays_per_follower"] > 10
    stop, see = faults(r, spoken, R, a.new_reason, a.other_reel); [print("  LOOK ", s) for s in see]
    if stop: print(*("  STOP  " + s for s in stop), sep="\n"); sys.exit(1)
    r["id"] = f"{LETTER}{max((int(q['id'][1:]) for q in R if q['id'][0] == LETTER), default=-1) + 1:02d}"; r = {k: r[k] for k in FORM}
    MINE.parent.mkdir(parents=True, exist_ok=True)
    with MINE.open("a", encoding="utf-8", newline="\n") as o: o.write(json.dumps(r, ensure_ascii=False) + "\n")
    f.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{r['id']} is in the data, {len(R) + 1} reels now." + (f" Add {r['id']} to 'Seen in' of its recipe in references/recipes.md, with its 'feels real' if that is something new" if LETTER == "R" else f" It stays in {MINE.as_posix()}"))


def check(a):
    R = load(); bad = 0
    for r in R:
        for s in faults(r)[0]: bad += 1; print(r.get("id"), s)
    for i, n in Counter(r.get("id") for r in R).items():
        if n > 1: bad += 1; print(i, "is there", n, "times")
    print(f"{len(R)} reels, " + (f"{bad} faults" if bad else "all in the same form")); sys.exit(bool(bad))


# ---------- use

def liked(r): return r["reaction"]["likes_per_100_plays"]


def find(a):
    R = [r for r in load() if (not a.why or r["why_we_stay"] == a.why) and all(w.lower() in json.dumps(r, ensure_ascii=False).lower() for w in a.words)]
    R.sort(key=lambda r: -(liked(r) if liked(r) is not None else -1)); print(len(R), "reels fit" + (f", the first {a.n}" if len(R) > a.n else "")); p = lambda r: r["pace"]
    if not R: print("No reel with that yet. Look for the reason to stay instead (--why), or for what we see: shine, dabs, foam, peel. A reason works for many products.\nProducts in the data:", ", ".join(k for k, _ in Counter(w for r in load() for w in r["product_kind"].split(", ")).most_common()))
    for r in R[:a.n]:
        s = r["product"]["at_second"]; print(f"\n{r['id']}  {r['product_kind']}  |  {r['why_we_stay']}  |  {r['voice']}  |  likes per 100 plays: {liked(r) if liked(r) is not None else 'not public'}\n  first picture  {r['hook']['first_picture']}  (opens with: {r['hook']['opening']})\n  hands          {r['hands']}\n  product        {r['product']['role']}, {r['product']['comes_in']}{f', at {s} s' if s is not None else ''}\n  proof, end     {r['proof']}  /  {r['end'] or 'end not known'}\n  feels real     {r['feels_real']}\n  pace           {p(r)['changes_in_10_s']} changes in 10 s, longest piece {p(r)['longest_piece_s']} s, {p(r)['words_a_second']} words a second")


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
    q = s.add_parser("look"); q.add_argument("video"); q.add_argument("folder"); q.set_defaults(f=look)
    q = s.add_parser("near"); q.add_argument("video"); q.add_argument("folder"); q.add_argument("second", type=float); q.set_defaults(f=near)
    q = s.add_parser("add"); q.add_argument("draft"); [q.add_argument(x, type=int) for x in ("--plays", "--likes", "--followers")]; q.add_argument("--new-reason", action="store_true"); q.add_argument("--other-reel", action="store_true"); q.set_defaults(f=add)
    q = s.add_parser("find"); q.add_argument("words", nargs="*"); q.add_argument("--why"); q.add_argument("--n", type=int, default=8); q.set_defaults(f=find)
    q = s.add_parser("log"); q.add_argument("ad"); [q.add_argument(x, default="") for x in ("--product", "--why", "--picture", "--hands", "--owner")]; q.set_defaults(f=log)
    for n, g in (("check", check), ("reasons", reasons), ("ours", ours)): s.add_parser(n).set_defaults(f=g)
    a = p.parse_args(); a.f(a)
