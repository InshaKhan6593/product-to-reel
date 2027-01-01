"""How does she sit in the picture, and how deep is the room? Twice a second, first N seconds.   python scripts/angles.py seconds video|picture ...
roll = head tipped to a shoulder, yaw = turned to the side, pitch = up or down, in degrees. room = the part of the upper half that is not her."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import sys, json; sys.modules["tensorflow"] = None; sys.modules["jax"] = None  # not needed, loads for 30 s
import cv2, numpy as np, mediapipe as mp
from pathlib import Path
MODELS = Path(__file__).resolve().parent / "models"
cv2.setNumThreads(1); V = mp.tasks.vision; N = float(sys.argv[1]) if __name__ == "__main__" else 20
det = V.FaceLandmarker.create_from_options(V.FaceLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_buffer=(MODELS / "face.task").read_bytes()), num_faces=1, min_face_detection_confidence=.4, output_facial_transformation_matrixes=True))
def one(f):
    h, w = f.shape[:2]; f = cv2.resize(f, (400, int(400 * h / w)), interpolation=cv2.INTER_AREA); h, w = f.shape[:2]; r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)))
    if not r.face_landmarks: return None
    q = np.array([(a.x * w, a.y * h) for a in r.face_landmarks[0]]); e = q[263] - q[33]; roll = np.degrees(np.arctan2(e[1], e[0])); M = r.facial_transformation_matrixes[0][:3, :3]; yaw = np.degrees(np.arctan2(-M[2, 0], np.hypot(M[0, 0], M[1, 0]))); pitch = np.degrees(np.arctan2(M[2, 1], M[2, 2]))
    x0, y0 = q.min(0); x1, y1 = q.max(0); fw = x1 - x0; L = cv2.cvtColor(f, cv2.COLOR_BGR2LAB); m = np.ones((h, w), bool); m[h // 2:] = False; m[int(max(0, y0 - .75 * fw)):, int(max(0, x0 - .55 * fw)):int(x1 + .55 * fw)] = False
    if m.sum() < 800: return [roll, yaw, pitch, (x0 + x1) / 2 / w, y0 / h, fw / w] + [np.nan] * 4   # face too close, no room to see
    g = L[..., 0][m] / 2.55; ed = cv2.Canny(f, 40, 110)[m].mean() / 2.55; hs = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)[..., 1][m].mean() / 2.55
    return [roll, yaw, pitch, (x0 + x1) / 2 / w, y0 / h, fw / w, g.mean(), np.percentile(g, 95) - np.percentile(g, 5), ed, hs]
for p in sys.argv[2:] if __name__ == "__main__" else []:
    R = []
    if p.lower().endswith((".jpg", ".png")): R = [one(cv2.imread(p))]
    else:
        v = cv2.VideoCapture(p); fps = v.get(5) or 30; st = round(fps / 2); i = 0
        while i < fps * N and v.grab():
            if i % st == 0: R.append(one(v.retrieve()[1]))
            i += 1
    R = np.array([r for r in R if r]); s = lambda k: np.percentile(R[:, k], 90) - np.percentile(R[:, k], 10)
    print(json.dumps({"id": Path(p).parent.name + "/" + Path(p).stem, "roll_abs": round(float(np.nanmedian(np.abs(R[:, 0]))), 1), "roll_range": round(float(s(0)), 1), "yaw_abs": round(float(np.nanmedian(np.abs(R[:, 1]))), 1), "yaw_range": round(float(s(1)), 1), "pitch": round(float(np.nanmedian(R[:, 2])), 1), "pitch_range": round(float(s(2)), 1), "x": round(float(np.nanmedian(R[:, 3])), 2), "x_range": round(float(s(3)), 2), "top": round(float(np.nanmedian(R[:, 4])), 2), "face": round(float(np.nanmedian(R[:, 5])), 2), "room_light": round(float(np.nanmedian(R[:, 6]))), "room_contrast": round(float(np.nanmedian(R[:, 7]))), "room_detail": round(float(np.nanmedian(R[:, 8])), 1), "room_colour": round(float(np.nanmedian(R[:, 9])))}), flush=True)
