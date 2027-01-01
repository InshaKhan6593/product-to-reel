"""Is this a calm hook pose like in real reels, or a comedy face? Compares pictures with 160 real first frames (26 December 2026). Free.

  python hookpose.py picture.png ..."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import sys; sys.modules["tensorflow"] = None; sys.modules["jax"] = None  # not needed, loads for 30 s
import math, cv2, mediapipe as mp
from pathlib import Path
REAL = {"mouth open": (0, .20, "lips shut or just apart"), "brows uneven": (0, .30, "level brows"), "head turned": (3, 30, "turn her head a little to one side"), "head tipped": (0, 32, "too far"), "face width": (.34, .56, "nearer, or further away")}
def measure(p):
    a = cv2.imread(p); V = mp.tasks.vision
    d = V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_buffer=(Path(__file__).resolve().parent / "models/face.task").read_bytes()), output_face_blendshapes=True, output_facial_transformation_matrixes=True))
    r = d.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(a, cv2.COLOR_BGR2RGB)))
    if not r.face_landmarks: return None
    b = {x.category_name: x.score for x in r.face_blendshapes[0]}; R = r.facial_transformation_matrixes[0][:3, :3]; q = [x.x for x in r.face_landmarks[0]]
    return {"mouth open": b["jawOpen"], "brows uneven": abs(b["browOuterUpLeft"] - b["browOuterUpRight"]), "head turned": abs(math.degrees(math.atan2(R[0, 2], R[2, 2]))), "head tipped": abs(math.degrees(math.atan2(R[1, 0], R[1, 1]))), "face width": max(q) - min(q)}
def hands(p):
    """how many hands does one see? Only one: then no second arm may be in the picture (owner, 1 January 2027: "where is the second hand in the hook frame")"""
    V = mp.tasks.vision; d = V.HandLandmarker.create_from_options(V.HandLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_buffer=(Path(__file__).resolve().parent / "models/hand.task").read_bytes()), num_hands=4, min_hand_detection_confidence=.3))
    return len(d.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB))).hand_landmarks)
if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    bad = 0
    for p in sys.argv[1:]:
        m = measure(p); print(p)
        if not m: print("  no face found, look at it yourself"); continue
        n = hands(p); bad += n != 2; print(f"  {'hands seen':14}{n:6d}   " + ("ok" if n == 2 else "LOOK: nobody's hand is in the picture, right like that?" if not n else "LOOK: only one hand. Is a second arm, sleeve or elbow in the picture? Then its hand is missing, not good enough" if n == 1 else "LOOK: a third hand"))
        for k, (lo, hi, why) in REAL.items():
            ok = lo <= m[k] <= hi; tipped = k == "head turned" and m["head tipped"] >= 5; bad += not (ok or tipped); print(f"  {k:14}{m[k]:6.2f}   {'ok' if ok or tipped else 'LOOK: ' + why}")
    sys.exit(1 if bad else 0)
