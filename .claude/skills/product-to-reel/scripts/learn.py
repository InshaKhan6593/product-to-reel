"""Looks through many real videos and keeps the ones in our format: a woman talks to us WHILE she puts a product on. Free, on this computer.

  python learn.py scan  <out folder> <videos or folders ...>      words, face, hands on the face, lips. Goes on where it stopped
  python learn.py board <out folder> [--from 0 --count 24]        boards of the ones that fit, 8 moments each, with their first words
  python learn.py study <out folder> 8 15 32                      one big board each, two pictures a second with the words of that moment

scan writes library.json: one line for each video. "fits" = her face is there, her lips move with the words, her hands are on her face while she talks.
For study only. Never publish these videos and never send a creator's picture, voice or words to a model."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import json, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
sys.modules.setdefault("tensorflow", None); sys.modules.setdefault("jax", None)          # not needed, they load for 30 s
import cv2, numpy as np

MODELS = Path(__file__).resolve().parent / "models"; LONG = 45

def see(k):
    """First 45 s, two and a half pictures a second: face, size, hand on the face, both hands, lips, head turned."""
    f, T = k; import mediapipe as mp
    cv2.setNumThreads(1); V, B = mp.tasks.vision, mp.tasks.BaseOptions; make = lambda c, o, m, **x: c.create_from_options(o(base_options=B(model_asset_buffer=(MODELS / m).read_bytes()), **x))
    face = make(V.FaceLandmarker, V.FaceLandmarkerOptions, "face.task", num_faces=1, output_face_blendshapes=True); hand = make(V.HandLandmarker, V.HandLandmarkerOptions, "hand.task", num_hands=2)
    cap = cv2.VideoCapture(f); fps = cap.get(5) or 30; step = max(1, round(fps / 2.5)); i = 0; F = []; last = None; cuts = 0
    while i < fps * LONG and cap.grab():
        if i % step == 0:
            g = cap.retrieve()[1]; h, w = g.shape[:2]; g = cv2.resize(g, (320, int(320 * h / w)), interpolation=cv2.INTER_AREA); im = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(g, cv2.COLOR_BGR2RGB)); a = face.detect(im); row = [i / fps, 0, 0, 0., 0., 0]
            small = cv2.resize(cv2.cvtColor(g, cv2.COLOR_BGR2GRAY), (32, 56)).astype(np.int16)
            if last is not None and np.abs(small - last).mean() > 28: cuts += 1
            last = small
            if a.face_landmarks:
                q = np.array([(z.x, z.y) for z in a.face_landmarks[0]]); lo, hi = q.min(0), q.max(0); H = hand.detect(im).hand_landmarks; tips = [np.array([(x[j].x, x[j].y) for j in (4, 8, 12, 16)]) for x in H]
                row = [i / fps, 1, sum(bool(((t > lo - .02) & (t < hi + .02)).all(1).any()) for t in tips), next(c.score for c in a.face_blendshapes[0] if c.category_name == "jawOpen"), float(hi[0] - lo[0]), len(H)]
            F.append(row)
        i += 1
    sec = cap.get(7) / fps; F = np.array(F or [[0.] * 6]); on = F[:, 1] > 0; talk = np.array([any(a - .2 <= t <= b + .2 for a, b in T) for t in F[:, 0]]); both = on & talk; p = lambda m: round(100 * float(np.mean(m)))
    return {"file": f, "seconds": round(sec, 1), "face": p(on), "hand_on_face": p(F[:, 2] > 0), "both_hands_on_face": p(F[:, 2] > 1), "talks_while_applying": p(both & (F[:, 2] > 0)), "lips": round(float(np.std(F[both, 3])), 3) if both.sum() > 4 else 0,
            "face_width": round(float(np.median(F[on, 4])), 2) if on.any() else 0, "scene_changes": cuts, "apply_at": [round(float(t), 1) for t, m in zip(F[:, 0], F[:, 2] > 0) if m][:60]}

def scan(out, paths):
    out.mkdir(parents=True, exist_ok=True); lib = out / "library.json"; L = {r["file"]: r for r in json.loads(lib.read_text(encoding="utf-8"))} if lib.exists() else {}
    files = [str(f.resolve()) for p in paths for f in (sorted(Path(p).rglob("*.mp4")) if Path(p).is_dir() else [Path(p)]) if ".part" not in f.name]; todo = [f for f in files if f not in L]; print(len(files), "videos,", len(todo), "new", flush=True)
    import torch
    if torch.cuda.is_available(): d = str(Path(torch.__file__).parent / "lib"); os.add_dll_directory(d); os.environ["PATH"] = d + os.pathsep + os.environ["PATH"]
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cuda" if torch.cuda.is_available() else "cpu", compute_type="int8", local_files_only=False); done = 0
    save = lambda: lib.write_text(json.dumps(list(L.values()), ensure_ascii=False), encoding="utf-8")
    with ProcessPoolExecutor(5) as pool:
        J = {}
        for f in todo:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-t", str(LONG), "-i", f, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "pipe:1"], capture_output=True).stdout; y = np.frombuffer(raw, np.float32); W, lang = [], None
            if len(y) > 16000:
                seg, info = m.transcribe(y, word_timestamps=True, vad_filter=True, condition_on_previous_text=False, beam_size=1, temperature=0.0); lang = info.language; W = [(x.word.strip(), round(float(x.start), 2), round(float(x.end), 2)) for g in seg if g.no_speech_prob < .6 for x in g.words or []]
            if len(W) < 15: L[f] = {"file": f, "fits": False, "why": "nobody talks", "words": len(W)}; continue
            J[pool.submit(see, (f, [(a, b) for _, a, b in W]))] = (f, lang, W)
        for j in as_completed(J):
            f, lang, W = J[j]
            try: r = j.result()
            except Exception as e: print("FAILED", Path(f).name, repr(e)[:90]); continue
            r |= {"language": lang, "words": len(W), "text": " ".join(x[0] for x in W), "timed": W, "words_per_s": round(len(W) / max(1, W[-1][2] - W[0][1]), 1)}; r["fits"] = r["face"] >= 45 and r["lips"] > .045 and r["talks_while_applying"] >= 12; L[f] = r; done += 1
            if done % 25 == 0: save(); print(done, "of", len(J), flush=True)
    save(); R = list(L.values()); print(len(R), "videos,", sum(r.get("words", 0) >= 15 for r in R), "with speech,", sum(r["fits"] for r in R), "talk while applying")

def board(out, a, n):
    R = sorted([r for r in json.loads((out / "library.json").read_text(encoding="utf-8")) if r["fits"]], key=lambda r: -r["talks_while_applying"]); R = [r | {"k": i + 1} for i, r in enumerate(R)][a:a + n]; rows = []
    for r in R:
        cap = cv2.VideoCapture(r["file"]); at = r["apply_at"]; end = min(r["seconds"], LONG) - .3; T = [0, 1.5] + [at[int(x * (len(at) - 1))] for x in (.05, .25, .5, .75)] + [end * .85, end]; S = []
        for t in T:
            cap.set(cv2.CAP_PROP_POS_MSEC, 1000 * t); ok, f = cap.read(); box = np.zeros((213, 120, 3), np.uint8)
            if ok: s = min(120 / f.shape[1], 213 / f.shape[0]); g = cv2.resize(f, (int(f.shape[1] * s), int(f.shape[0] * s)), interpolation=cv2.INTER_AREA); y, x = (213 - g.shape[0]) // 2, (120 - g.shape[1]) // 2; box[y:y + g.shape[0], x:x + g.shape[1]] = g
            S.append(box)
        pic = np.hstack(S); bar = np.full((40, pic.shape[1], 3), 25, np.uint8); text = r["text"].encode("ascii", "ignore").decode()
        cv2.putText(bar, f"{r['k']}  {Path(r['file']).stem[:34]}  {r['seconds']:.0f} s  both {r['talks_while_applying']}%  {r['language']}", (6, 15), 0, .42, (120, 230, 255), 1, cv2.LINE_AA); cv2.putText(bar, text[:128], (6, 33), 0, .38, (230, 230, 230), 1, cv2.LINE_AA)
        rows.append(cv2.copyMakeBorder(np.vstack([bar, pic]), 0, 5, 0, 6, cv2.BORDER_CONSTANT, value=(90, 90, 90)))
    for i in range(0, len(rows), 8):
        p = rows[i:i + 8]; p += [np.zeros_like(rows[0])] * (len(p) % 2); cv2.imwrite(str(out / f"board_{(a + i) // 8 + 1:02d}.jpg"), np.vstack([np.hstack(p[j:j + 2]) for j in range(0, len(p), 2)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
    print(len(rows), "on boards in", out)

def study(out, numbers, start=0, step=.5, n=36):
    """One big board for each: two pictures a second with the words she says at that moment. This is where hand and word are read."""
    R = sorted([r for r in json.loads((out / "library.json").read_text(encoding="utf-8")) if r["fits"]], key=lambda r: -r["talks_while_applying"])
    for k in numbers:
        r = R[k - 1]; cap = cv2.VideoCapture(r["file"]); T = []
        for t in np.arange(start, min(start + n * step, r["seconds"] - .1), step):
            cap.set(cv2.CAP_PROP_POS_MSEC, 1000 * float(t)); ok, f = cap.read()
            if not ok: break
            s = min(150 / f.shape[1], 266 / f.shape[0]); g = cv2.resize(f, (int(f.shape[1] * s), int(f.shape[0] * s)), interpolation=cv2.INTER_AREA); b = np.zeros((300, 150, 3), np.uint8); b[(266 - g.shape[0]) // 2:(266 - g.shape[0]) // 2 + g.shape[0], (150 - g.shape[1]) // 2:(150 - g.shape[1]) // 2 + g.shape[1]] = g
            w = " ".join(x for x, a, e in r["timed"] if t <= a < t + step).encode("ascii", "ignore").decode(); cv2.putText(b, f"{t:.1f}", (4, 279), 0, .38, (120, 230, 255), 1, cv2.LINE_AA); cv2.putText(b, w[:25], (4, 294), 0, .36, (255, 255, 255), 1, cv2.LINE_AA); T.append(cv2.copyMakeBorder(b, 0, 2, 0, 2, cv2.BORDER_CONSTANT, value=(80, 80, 80)))
        T += [np.zeros_like(T[0])] * (-len(T) % 12); cv2.imwrite(str(out / f"study_{k:03d}.jpg"), np.vstack([np.hstack(T[i:i + 12]) for i in range(0, len(T), 12)]), [cv2.IMWRITE_JPEG_QUALITY, 85]); print(k, Path(r["file"]).stem, "|", r["text"][:300])

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); do, out = sys.argv[1], Path(sys.argv[2]); X = sys.argv[3:]
    if do == "scan": scan(out, X)
    elif do == "study": study(out, [int(x) for x in X])
    else: board(out, int(X[X.index("--from") + 1]) if "--from" in X else 0, int(X[X.index("--count") + 1]) if "--count" in X else 200)
