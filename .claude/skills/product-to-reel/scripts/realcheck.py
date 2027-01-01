"""Does her picture have the light, the skin colour and the look of a real reel? Compares it with 46 calm frames of 23 real creators with light skin (26 December 2026). Free.

  python realcheck.py picture.png ...        works on frames of a video too

It measures what the owner called "polished and shiny": not pores and not shine, both are the same in real ones. It is above all a face that is too bright, skin without any red in it, the same colour everywhere, and burnt-out whites. Eyes, smile and brows are there because they are easy to see, they tell less.
Only for women with light skin, the numbers of others are not measured. It cannot see a catalogue room, so look at the room yourself."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import sys
for m in ("tensorflow", "jax"): sys.modules.setdefault(m, None)          # not needed, they load for 30 s
import cv2, mediapipe as mp, numpy as np
from pathlib import Path

# what we measure: (lowest tenth, middle, highest tenth) of the real ones, and what to change when it is outside
REAL = {"face light": (55, 64, 70, "too dark", "too bright: she looks like porcelain. One soft light from one side, one cheek a little darker. For Krea never 'weak' or 'shade', it gets almost black. A finished picture: reallight.py"),
        "red in her skin": (17, 23, 27, "pale beige skin without blood. Do not write 'clear even skin', and nothing against red skin. Forehead and chin paler, cheeks and nose a little warmer", "too red all over"),
        "colour changes over her face": (3.7, 5, 8.9, "one coat of paint. Real cheeks and nose are redder than the forehead, and it fades. Say so", "painted patches"),
        "whites": (73, 78, 85, "flat and grey", "burnt-out whites. No bright window, no white clothes in the light"),
        "eyes half shut": (.04, .15, .62, "wide open eyes that look at a camera. Let her look down at her hands", "eyes nearly shut"),
        "smile": (0, .02, .69, "", "a photo smile. Nine of ten real ones smile less"),
        "brows up": (.04, .29, .71, "", "raised brows")}
OVAL = [10,338,297,332,284,251,389,356,454,323,361,288,397,365,379,378,400,377,152,148,176,149,150,136,172,58,132,93,234,127,162,21,54,103,67,109]
HOLES = [[33,246,161,160,159,158,157,173,133,155,154,153,145,144,163,7],[263,466,388,387,386,385,384,398,362,382,381,380,374,373,390,249],[61,185,40,39,37,0,267,269,270,409,291,375,321,405,314,17,84,181,91,146],[70,63,105,66,107,55,65,52,53,46],[300,293,334,296,336,285,295,282,283,276]]
ZONES = [[151, 9], [50, 101], [280, 330], [4, 5], [200, 199], [172, 136], [397, 365]]          # forehead, cheeks, nose, chin, jaw
V = mp.tasks.vision
FACE = V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_buffer=(Path(__file__).resolve().parent / "models/face.task").read_bytes()), output_face_blendshapes=True))


def measure(x):
    x = cv2.resize(x, (540, int(540 * x.shape[0] / x.shape[1])), interpolation=cv2.INTER_AREA); h, w = x.shape[:2]
    r = FACE.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(x, cv2.COLOR_BGR2RGB)))
    if not r.face_landmarks: return None
    p = np.array([(q.x * w, q.y * h) for q in r.face_landmarks[0]], np.int32); skin = np.zeros((h, w), np.uint8); cv2.fillPoly(skin, [p[OVAL]], 1); skin = cv2.erode(skin, np.ones((9, 9)))
    for q in HOLES: cv2.fillPoly(skin, [cv2.convexHull(p[q])], 0)
    lab = cv2.cvtColor(x, cv2.COLOR_BGR2LAB).astype(np.float32); s = skin > 0; q = np.clip(p, 40, [w - 40, h - 40]); d = max(4, int(.045 * np.ptp(p[:, 0]))); b = {c.category_name: c.score for c in r.face_blendshapes[0]}
    return {"face light": np.median(lab[..., 0][s]) / 2.55, "red in her skin": lab[..., 1][s].mean() - 128, "colour changes over her face": float(np.std([np.median(np.concatenate([lab[..., 1][q[i, 1] - d:q[i, 1] + d, q[i, 0] - d:q[i, 0] + d].ravel() for i in z])) for z in ZONES])), "whites": np.percentile(lab[..., 0], 95) / 2.55,
            "eyes half shut": (b["eyeBlinkLeft"] + b["eyeBlinkRight"]) / 2, "smile": (b["mouthSmileLeft"] + b["mouthSmileRight"]) / 2, "brows up": b["browInnerUp"]}


def check(f):
    x = cv2.imread(str(f)); m = measure(x) if x is not None else None
    if m is None: print(f"\n{f}\n  no face found"); return 9
    print(f"\n{f}"); bad = 0
    for k, v in m.items():
        lo, mid, hi, low, high = REAL[k]; say = low if v < lo and low else high if v > hi else ""; bad += bool(say); n = 2 if hi < 2 else 1 if hi < 10 else 0
        print(f"  {k:29}{v:7.{n}f}   real {lo:g} to {hi:g}, middle {mid:g}" + (f"   <- {say}" if say else ""))
    print("  like the real ones in all seven. Now look at the room" if not bad else f"  {bad} of 7 are not like real reels"); return bad


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2: sys.exit(__doc__)
    sys.exit(1 if sum(check(f) for f in sys.argv[1:]) else 0)
