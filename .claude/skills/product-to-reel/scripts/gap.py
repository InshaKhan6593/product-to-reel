"""Too little known about a kind of product? Find real reels, look at them, keep HOW they do it. Never their words.

  python gap.py count "<product>" --for body --pack "tube"                       free: how many real openings do we have for this kind?
  python gap.py search <folder> --words "hand cream routine" "dry hands" [--each 15] [--only tiktok instagram pinterest]      the price only. --pay runs it on Apify (your own key in .env)
  python gap.py board  <folder>                                                  free: loads the videos, boards with 0, 0.5, 1, 2, 3 s of each, most seen first
  python gap.py draft  <folder> 3 8 15 --kind hands-feet                         free: two pictures a second of the chosen ones, and drafts.json to fill in
  python gap.py add    <folder>                                                  free: checks the drafts and puts them into catalogue.jsonl, where start.py finds them

For study only: the videos stay in the folder, no creator's picture, voice, name or words go anywhere. Real people only, adults only, no AI videos."""
import argparse, json, math, re, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse
import made, start
HERE = Path(__file__).resolve().parent; CAT = made.grow("catalogue.jsonl"); THEIRS = made.grow("their_words.json"); MY = "N" if CAT.parent == made.REF else "M"      # M: added in a working folder, never the number of a line of the skill
TIKTOK = "deepmine/tiktok-search-api"; PRICE = {"tiktok": (0, .00015), "instagram": (0, .00065), "pinterest": (.005, .00265)}      # start and one video, free plan, looked up 1 January 2027
ASK = {"sees": "the first picture in our own words: how near, hands, eyes, mouth, place. No text that stands on it", "without": "true when the product is not in the first picture", "at": "second in which the product is first seen", "question": "what does one want to know after one second?", "why": "why does somebody stay? The reason, not the topic",
       "how": "what kind of opening, two or three words", "told": "talks to the phone / voice laid over, lips shut / text only", "acting": "how she behaves in the first ten seconds: where her eyes go, what her hands do by the way, how quick, what she does NOT do", "build": "how the script is built, step by step, without one of its sentences: 'says the doubt, shows the hand, gives one number'"}
load = lambda p: json.loads(Path(p).read_text("utf-8")); save = lambda p, x: Path(p).write_text(json.dumps(x, ensure_ascii=False, indent=1), "utf-8")


def count(a): print(start.enough(a.place, f"{a.product} {a.pack}")[1])


def search(a):
    d = Path(a.folder); cost = {s: len(a.words) * (PRICE[s][0] + a.each * PRICE[s][1]) for s in a.only}
    print(f"{len(a.words)} searches, up to {a.each} videos each: " + ", ".join(f"{s} ${c:.3f}" for s, c in cost.items()) + f". Together at most ${sum(cost.values()):.2f}")
    if not a.pay: return print("Nothing spent. Say the price, wait for the yes, then --pay")
    d.mkdir(parents=True, exist_ok=True); save(d / "tiktok_input.json", {"keywords": a.words, "maxVideosPerKeyword": a.each, "includeTranscripts": True, "includePhotoPosts": False, "uniqueAuthors": True, "minPlays": 15000})
    R = {"tiktok": ["apify.py", TIKTOK, d / "tiktok_input.json", d / "tiktok.json", round(cost.get("tiktok", 0) * 1.1 + .002, 4)], "instagram": ["inspire.py", "reels", d / "instagram", "--words", *a.words, "--each", a.each, "--all", "--pay"], "pinterest": ["inspire.py", "search", d / "pinterest", "--words", *a.words, "--max", a.each * len(a.words), "--pay"]}
    def one(s): r = subprocess.run([sys.executable, str(HERE / R[s][0]), *map(str, R[s][1:])], capture_output=True, text=True, encoding="utf-8", errors="replace"); return s, (r.stdout or r.stderr).strip()[-300:]
    with ThreadPoolExecutor(3) as ex: [print(f"{s}: {t}", flush=True) for s, t in ex.map(one, a.only)]


def rows(d):
    """every video we found, one form for all sources"""
    pick = lambda r, *k: next((r[x] for x in k if r.get(x) not in (None, "")), None); out = []
    if (d / "tiktok.json").exists():
        for r in load(d / "tiktok.json"):
            if r.get("isAiGenerated") or r.get("noResults") or r.get("isPhotoPost"): continue
            s = r.get("stats") or {}; u = pick(r, "url", "videoUrl", "webVideoUrl", "postUrl", "shareUrl"); i = str(pick(r, "id", "videoId") or (re.findall(r"/video/(\d+)", str(u)) or [""])[0]); t = pick(r, "transcript", "transcriptText", "subtitles")
            if i: out.append(dict(id="t" + i, page=u, file=d / "videos" / f"t{i}.mp4", views=pick(r, "plays", "views", "playCount", "viewCount") or s.get("playCount") or 0, words=t.get("text", "") if isinstance(t, dict) else t or ""))
    if (d / "instagram/reels.json").exists():
        for r in load(d / "instagram/reels.json"): out.append(dict(id="i" + r["shortCode"], page=r.get("reelUrl"), file=next(iter((d / "instagram/videos").glob(f"*__{r['shortCode']}.mp4")), d / "-"), views=r.get("plays") or r.get("views") or 0, words=r.get("transcript") or ""))
    if (d / "pinterest/inspiration/pins.json").exists():
        for r in load(d / "pinterest/inspiration/pins.json"): out.append(dict(id="p" + str(r["pin"]), page=r.get("source"), file=d / "pinterest/inspiration/videos" / f"{r['n']:03d}.mp4", views=r.get("likes") or 0, words="", pin=r))
    for f in sorted((d / "own").glob("*.mp4")): out.append(dict(id="o" + f.stem[:30], page=None, file=f, views=0, words=""))      # links the owner sent
    return sorted(out, key=lambda r: -(r["views"] or 0))


def fetch(r, d):
    if r["file"].exists(): return True
    if r["id"][0] == "p": import inspire; return bool(inspire.fetch(d / "pinterest/inspiration", r["pin"]))
    if r["id"][0] == "t" and (urlparse(str(r["page"])).hostname or "").endswith("tiktok.com"):
        r["file"].parent.mkdir(exist_ok=True)
        try: subprocess.run(["yt-dlp", "-q", "--no-warnings", "--no-playlist", "-f", "b[height<=1300]/b", "-o", str(r["file"]), r["page"]], capture_output=True, timeout=120, stdin=subprocess.DEVNULL)
        except FileNotFoundError: sys.exit("yt-dlp is missing, it loads the TikTok videos: pip install yt-dlp")
        except subprocess.TimeoutExpired: return False      # a video that needs two minutes is left out
    return r["file"].exists()


def strip(f, times, head, w=150):
    import cv2, inspire, numpy as np
    c = cv2.VideoCapture(str(f)); g = [inspire.frame(c, t, w) for t in times]; c.release()
    if not g[0][1]: return None
    p = np.hstack([x for x, _ in g]); b = np.full((24, p.shape[1], 3), 25, np.uint8); cv2.putText(b, head, (6, 17), 0, .5, (230, 230, 230), 1, cv2.LINE_AA); return cv2.copyMakeBorder(np.vstack([b, p]), 2, 6, 3, 3, cv2.BORDER_CONSTANT, value=(70, 70, 70))


def board(a):
    import cv2, numpy as np
    d = Path(a.folder); R = rows(d)[:a.max]
    with ThreadPoolExecutor(6) as ex: ok = list(ex.map(lambda r: fetch(r, d), R))
    G, I = [], []
    for r, o in zip(R, ok):
        if o and (s := strip(r["file"], (0, .5, 1, 2, 3), f"{len(I) + 1}   {r['views'] / 1e6:.2f} million   {len(str(r['words']).split())} words")) is not None: G.append(s); I.append({k: str(v) if k == "file" else v for k, v in r.items() if k != "pin"})
    if not G: sys.exit("no video could be loaded. Your own ones go into " + (d / "own").as_posix())
    save(d / "index.json", I)
    for k in range(0, len(G), 12): part = G[k:k + 12]; part += [np.zeros_like(G[0])] * (-len(part) % 3); cv2.imwrite(str(d / f"board_{k // 12 + 1}.jpg"), np.vstack([np.hstack(part[i:i + 3]) for i in range(0, len(part), 3)]), [1, 86])
    print(f"{len(G)} of {len(R)} videos on {math.ceil(len(G) / 12)} boards in {d.as_posix()}. Look at every board. Leave out AI videos, studio films, glam make-up, before and after, and everybody who could be under 18. Then: gap.py draft {d.as_posix()} <numbers> --kind <kind>")


def draft(a):
    import cv2, numpy as np
    d = Path(a.folder); I = load(d / "index.json"); f = d / "drafts.json"; D = load(f) if f.exists() else {}
    for n in a.numbers:
        r = I[n - 1]; s = [strip(r["file"], [k + i * .5 for i in range(10)], f"{n}   from {k} s") for k in (0, 5)]; cv2.imwrite(str(d / f"look_{n:03d}.jpg"), np.vstack([x for x in s if x is not None]), [1, 88]); D.setdefault(str(n), {"kind": a.kind, **{k: "" for k in ASK}})
    save(f, D); print("\n".join(f"  {k}: {v}" for k, v in ASK.items())); print(f"Look at look_*.jpg, read the words in index.json once, then fill in {f.as_posix()} in your own words. Then: gap.py add {d.as_posix()}")


def add(a):
    d = Path(a.folder); I = load(d / "index.json"); D = load(d / "drafts.json"); K = made.known("catalogue.jsonl"); T = load(THEIRS) if THEIRS.exists() else []; bad, new, marks = [], [], set(T); have = {k.get("mark") for k in K}; nr = max([int(k["id"][1:]) for k in K if k["id"][0] == MY] or [0])
    for n, x in D.items():
        r = I[int(n) - 1]; empty = [k for k in ASK if x.get(k) in ("", None) and k != "at"]; m = made.mark(r["id"]); theirs = made.pieces(r["words"], 6); marks |= {made.mark(p) for p in made.pieces(r["words"], 5)}
        if empty: bad.append(f"{n}: empty: {', '.join(empty)}")
        if x.get("kind") not in {k for v in start.KIND.values() for k in v}: bad.append(f"{n}: kind '{x.get('kind')}' is not known")
        if (c := [k for k in ASK if made.pieces(x.get(k) or "", 6) & theirs]): bad.append(f"{n}: {', '.join(c)} has their own words in it. Write how it is done, not what they say")
        if m not in have: nr += 1; new.append({"id": f"{MY}{nr:03d}", "kind": x["kind"], "strong": f"{r['views'] / 1e6:.1f} million views" if r["views"] >= 1e5 else "views low or unknown", "rank": r["views"], **{k: x[k] for k in ASK if x.get(k) not in ("", None)}, "mark": m})
    if bad: sys.exit("Nothing added.\n" + "\n".join("  STOP  " + b for b in bad))
    CAT.parent.mkdir(parents=True, exist_ok=True)
    with CAT.open("a", encoding="utf-8", newline="\n") as o: o.write("".join(json.dumps(k, ensure_ascii=False) + "\n" for k in new))
    save(THEIRS, sorted(marks)); print(f"{len(new)} new, {len(D) - len(new)} were there. " + ", ".join(f"{k['id']} {k['kind']}" for k in new))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = p.add_subparsers(dest="do", required=True)
    q = s.add_parser("count"); q.add_argument("product"); q.add_argument("--for", dest="place", choices=start.KIND, default="face"); q.add_argument("--pack", default=""); q.set_defaults(f=count)
    q = s.add_parser("search"); q.add_argument("folder"); q.add_argument("--words", nargs="+", required=True); q.add_argument("--each", type=int, default=15); q.add_argument("--only", nargs="+", choices=PRICE, default=list(PRICE)); q.add_argument("--pay", action="store_true"); q.set_defaults(f=search)
    q = s.add_parser("board"); q.add_argument("folder"); q.add_argument("--max", type=int, default=72); q.set_defaults(f=board)
    q = s.add_parser("draft"); q.add_argument("folder"); q.add_argument("numbers", nargs="+", type=int); q.add_argument("--kind", required=True); q.set_defaults(f=draft)
    q = s.add_parser("add"); q.add_argument("folder"); q.set_defaults(f=add); a = p.parse_args(); a.f(a)
