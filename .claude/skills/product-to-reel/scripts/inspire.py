"""Pinterest inspiration for one product. Product words in, numbered board of real videos out.

  python <skill>/scripts/inspire.py search campaigns/<name> --words "serum ugc video" "dropper serum" [--country GB] [--max 60]
        shows the price only. Add --pay to run it on Apify (hard cost cap, your own Apify key in .env)
  python <skill>/scripts/inspire.py board  campaigns/<name>             free: downloads the videos, makes board_1.jpg, board_2.jpg ...
  python <skill>/scripts/inspire.py study  campaigns/<name> 4 17 23     free: words, cuts, every half second of the chosen ones
  python <skill>/scripts/inspire.py reels  <folder> --words "chatty grwm skincare" "applying serum talking" --each 14      Instagram, the best source for talkers. Price only, --pay runs it

Each strip on the board: first frame, then 0.5, 1, 2, 3 s. That is the hook, the part that decides if somebody stops.
For study only. Never publish these videos, never send them, a creator's face, voice or words to a model."""
import argparse, json, math, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse
import cv2, numpy as np

HERE = Path(__file__).resolve().parent
ACTOR, START, EACH = "maximedupre/pinterest-video-downloader", 0.005, 0.00265      # price read 25 Dec 2026, free tier
HOOK = (0, .5, 1, 2, 3)

def folder(job): p = Path(job) / "inspiration"; (p / "videos").mkdir(parents=True, exist_ok=True); return p
def load(p): return json.loads(p.read_text(encoding="utf-8"))
def save(p, x): p.write_text(json.dumps(x, ensure_ascii=False, indent=1), encoding="utf-8")

def search(a):
    """One paid run. The limit is split over the searches, so the first one cannot use up everything."""
    d = folder(a.job); each = math.ceil(a.max / len(a.words)); price = len(a.words) * (START + each * EACH); cap = round(price * 1.1 + .001, 3)
    print(f"{len(a.words)} searches, up to {each} videos each: at most ${price:.2f}")
    if not a.pay: print("Nothing spent. Add --pay to run it."); return
    if (d / "pins.json").exists() and not a.again: sys.exit("pins.json is already there, this product was searched and paid for. Use board, or --again for a new search")
    def one(k):
        i, w = k; q = {"findBy": "keywords", "keywords": [w], "minDurationSeconds": a.shortest, "maxDurationSeconds": a.longest, "excludePromoted": not a.ads, "maxItems": each}
        if a.country: q["searchCountry"] = a.country
        fi, fo = d / f"search_{i}_input.json", d / f"search_{i}.json"; save(fi, q)
        r = subprocess.run([sys.executable, str(HERE / "apify.py"), ACTOR, str(fi), str(fo), str(round(cap / len(a.words), 4))], capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(w, "|", (r.stdout or r.stderr).strip()[:200], flush=True); return load(fo) if r.returncode == 0 and fo.exists() else []
    with ThreadPoolExecutor(3) as pool: rows = [r for L in pool.map(one, enumerate(a.words, 1)) for r in L]      # the free Apify plan allows 5 runs at once, gap.py starts TikTok and Instagram beside these (1 January 2027: Instagram was refused)
    seen, out = set(), []
    for r in rows:
        v = (r.get("video") or {}).get("url") or r.get("bestMediaUrl")
        if not v or v in seen: continue
        seen.add(v); out.append({"n": len(out) + 1, "pin": r.get("pinId"), "search": r.get("searchKeyword"), "text": (r.get("description") or "")[:300], "source": r.get("sourceLink"), "made": r.get("createdAt"),
            "by": (r.get("pinner") or {}).get("username"), "followers": (r.get("pinner") or {}).get("followers"), "likes": sum(x for x in ((r.get("engagement") or {}).get("reactions") or {}).values() if isinstance(x, (int, float))),
            "seconds": (r.get("video") or {}).get("durationSeconds"), "url": v})
    if not out: sys.exit("No videos came back. Nothing saved")
    save(d / "pins.json", out); print(len(rows), "rows,", len(out), "different videos ->", d / "pins.json")

def fetch(d, r):
    f = d / "videos" / f"{r['n']:03d}.mp4"
    if f.exists() and f.stat().st_size > 20000: return f
    u = urlparse(r["url"])
    if u.scheme != "https" or not (u.hostname or "").endswith(".pinimg.com"): return None
    tmp = f.with_suffix(".part.mp4")
    try: ok = subprocess.run(["ffmpeg", "-v", "error", "-y", "-protocol_whitelist", "https,tls,tcp,crypto", "-rw_timeout", "20000000", "-i", r["url"], "-t", "90", "-c", "copy", str(tmp)], capture_output=True, timeout=150).returncode == 0
    except subprocess.TimeoutExpired: ok = False
    if ok and tmp.stat().st_size > 20000: tmp.replace(f); return f
    tmp.unlink(missing_ok=True); return None

def frame(cap, t, w=150):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read(); h = w * 16 // 9; box = np.zeros((h, w, 3), np.uint8)
    if not ok: return box, False
    s = min(w / f.shape[1], h / f.shape[0]); g = cv2.resize(f, (max(1, int(f.shape[1] * s)), max(1, int(f.shape[0] * s))), interpolation=cv2.INTER_AREA)
    y, x = (h - g.shape[0]) // 2, (w - g.shape[1]) // 2; box[y:y + g.shape[0], x:x + g.shape[1]] = g; return box, True

def strip(d, r):
    f = fetch(d, r)
    if not f: return r["n"], None
    cap = cv2.VideoCapture(str(f)); got = [frame(cap, t) for t in HOOK]; cap.release()
    if not got[0][1]: return r["n"], None
    pic = np.hstack([g for g, _ in got]); bar = np.full((24, pic.shape[1], 3), 25, np.uint8)
    cv2.putText(bar, f"{r['n']}   {r.get('seconds') or 0:.0f} s   {int(r.get('likes') or 0)} likes   {(r.get('search') or '')[:44]}", (6, 17), 0, .5, (120, 230, 255), 1, cv2.LINE_AA)
    return r["n"], cv2.copyMakeBorder(np.vstack([bar, pic]), 2, 6, 3, 3, cv2.BORDER_CONSTANT, value=(70, 70, 70))

def board(a):
    d = folder(a.job); pins = load(d / "pins.json")
    with ThreadPoolExecutor(12) as pool: S = dict(pool.map(lambda r: strip(d, r), pins))
    good = [S[r["n"]] for r in pins if S[r["n"]] is not None]; missing = [n for n, s in S.items() if s is None]
    for k in range(0, len(good), 9):
        part = good[k:k + 9]; part += [np.zeros_like(good[0])] * (-len(part) % 3)
        cv2.imwrite(str(d / f"board_{k // 9 + 1}.jpg"), np.vstack([np.hstack(part[i:i + 3]) for i in range(0, len(part), 3)]), [cv2.IMWRITE_JPEG_QUALITY, 86])
    print(len(good), "videos on", math.ceil(len(good) / 9), "boards in", d, "| could not load:", missing or "none")

def study(a):
    """Words with times (graphics card), cuts, and a board with two pictures a second of the first 24 s."""
    import os
    d = folder(a.job); pins = {r["n"]: r for r in load(d / "pins.json")}; sys.path.insert(0, str(HERE)); import cuts as C
    files = [(n, fetch(d, pins[n])) for n in a.numbers]; files = [(n, f) for n, f in files if f]
    def look(k):
        n, f = k; cuts, sec = C.find_cuts(str(f)); cap = cv2.VideoCapture(str(f)); T = []
        for t in np.arange(0, min(sec, 24), .5):
            g, ok = frame(cap, float(t), 140)
            if not ok: break
            hit = any(t - .5 < c <= t for c in cuts); bar = np.full((18, 140, 3), (40, 40, 150) if hit else (25, 25, 25), np.uint8); cv2.putText(bar, f"{t:.1f}" + (" cut" if hit else ""), (4, 13), 0, .42, (120, 230, 255), 1, cv2.LINE_AA); T.append(np.vstack([g, bar]))
        cap.release(); T += [np.zeros_like(T[0])] * (-len(T) % 12); cv2.imwrite(str(d / f"study_{n:03d}.jpg"), np.vstack([np.hstack(T[i:i + 12]) for i in range(0, len(T), 12)]), [cv2.IMWRITE_JPEG_QUALITY, 88]); return n, cuts, sec
    with ThreadPoolExecutor(4) as pool: seen = {n: (c, s) for n, c, s in pool.map(look, files)}
    import torch; lib = str(Path(torch.__file__).parent / "lib"); os.add_dll_directory(lib); os.environ["PATH"] = lib + os.pathsep + os.environ["PATH"]
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cuda" if torch.cuda.is_available() else "cpu", compute_type="int8", local_files_only=False); out = load(d / "study.json") if (d / "study.json").exists() else {}
    for n, f in files:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-t", "60", "-i", str(f), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "pipe:1"], capture_output=True).stdout; y = np.frombuffer(raw, np.float32); W, lang = [], None
        if len(y) > 16000:
            seg, info = m.transcribe(y, word_timestamps=True, vad_filter=True, condition_on_previous_text=False, beam_size=2, temperature=0.0); lang = info.language
            W = [{"w": x.word.strip(), "s": round(float(x.start), 2), "e": round(float(x.end), 2)} for g in seg if g.no_speech_prob < .7 for x in g.words or []]
        cuts, sec = seen[n]; out[str(n)] = {"seconds": round(sec, 1), "language": lang, "cuts": cuts, "cuts_first_3_s": sum(c <= 3 for c in cuts), "words": W, "text": " ".join(x["w"] for x in W), "source": pins[n]["source"], "pin": pins[n]["pin"]}
        print(f"\n{n}  {sec:.0f} s, {len(cuts)} cuts, {out[str(n)]['cuts_first_3_s']} in the first 3 s, {lang}\n  {out[str(n)]['text'][:700]}", flush=True)
    save(d / "study.json", out)

REELS, REEL = "deepmine/instagram-reels-search", 0.00065      # price of one reel, read 25 Dec 2026

def reels(a):
    """Instagram: finds many reels, reads the transcripts that come with them, downloads those where somebody talks. --all takes the silent ones too: that is where the B-roll is."""
    import urllib.request; d = Path(a.folder); d.mkdir(parents=True, exist_ok=True); fo = d / "reels.json"; n = len(a.words) * a.each; price = n * REEL
    print(f"{len(a.words)} searches, up to {a.each} reels each: at most ${price:.2f}")
    if a.pay:
        q = {"keywords": a.words, "maxResultsPerKeyword": a.each, "sortBy": "most_viewed", "minPlays": 15000, "maxAgeDays": 270, "includeTranscript": True, "includeDetails": True, "includeVideoUrl": True, "requireKeywordMatch": True}; save(d / "reels_input.json", q)
        old = load(fo) if fo.exists() else []; new = d / "reels_new.json"; x = subprocess.run([sys.executable, str(HERE / "apify.py"), REELS, str(d / "reels_input.json"), str(new), str(round(price * 1.1 + .01, 3))], capture_output=True, text=True, encoding="utf-8", errors="replace"); print((x.stdout or x.stderr).strip()[:300])
        if x.returncode: sys.exit(1)
        save(fo, list({r["shortCode"]: r for r in old + load(new)}.values())); new.unlink()
    elif not fo.exists(): print("Nothing spent. Add --pay to run it."); return
    talk = [r for r in load(fo) if r.get("videoUrl") and 8 <= (r.get("durationSeconds") or 0) <= 100 and (a.all or len(str(r.get("transcript") or "").split()) / max(1, r["durationSeconds"]) > 1.3)]
    def get(r):
        f = d / "videos" / f"{re.sub(r'[^A-Za-z0-9._-]', '', r.get('authorUsername') or 'x')}__{r['shortCode']}.mp4"; u = urlparse(r["videoUrl"])
        if f.exists() or u.scheme != "https" or not (u.hostname or "").endswith((".cdninstagram.com", ".fbcdn.net")): return f.exists()
        try: b = urllib.request.urlopen(urllib.request.Request(r["videoUrl"], headers={"User-Agent": "Mozilla/5.0"}), timeout=50).read()
        except Exception: return False
        if len(b) > 50000: f.write_bytes(b)
        return len(b) > 50000
    (d / "videos").mkdir(exist_ok=True)
    with ThreadPoolExecutor(10) as pool: ok = sum(pool.map(get, talk))
    print(len(load(fo)), "reels found,", len(talk), "taken" if a.all else "with speech,", ok, "downloaded to", d / "videos", "| the links run out after some hours, so download on the same day")

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = p.add_subparsers(dest="do", required=True)
    q = s.add_parser("search"); q.add_argument("job"); q.add_argument("--words", nargs="+", required=True); q.add_argument("--country"); q.add_argument("--max", type=int, default=60); q.add_argument("--shortest", type=int, default=6); q.add_argument("--longest", type=int, default=60)
    q.add_argument("--ads", action="store_true", help="keep promoted pins too"); q.add_argument("--pay", action="store_true"); q.add_argument("--again", action="store_true"); q.set_defaults(f=search)
    q = s.add_parser("board"); q.add_argument("job"); q.set_defaults(f=board)
    q = s.add_parser("study"); q.add_argument("job"); q.add_argument("numbers", nargs="+", type=int); q.set_defaults(f=study)
    q = s.add_parser("reels"); q.add_argument("folder"); q.add_argument("--words", nargs="+", default=[]); q.add_argument("--each", type=int, default=14); q.add_argument("--pay", action="store_true"); q.add_argument("--all", action="store_true", help="also reels in which nobody talks to us: B-roll and voice-over live there (KNEES, 27 Dec 2026)"); q.set_defaults(f=reels)
    a = p.parse_args(); a.f(a)
