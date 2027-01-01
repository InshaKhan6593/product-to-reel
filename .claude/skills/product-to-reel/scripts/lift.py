"""Free: lifts a picture that came out too dark until her face has the brightness of the real ones (64), and takes a colour cast of a lamp back to the middle. Nothing is painted.
Only what is as dark as her face is lifted. An arm or a hand near the camera is brighter already and stays, or lotion on it disappears (KNEES, 26 December 2026).   python lift.py in.png out.png"""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import sys, cv2, numpy as np
sys.path.insert(0, __file__.rsplit("lift.py", 1)[0] or ".")
import realcheck as C, mediapipe as mp
def lift(x, face_goal=62, red=(17, 24), yellow=17):
    h, w = x.shape[:2]; r = C.FACE.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(x, cv2.COLOR_BGR2RGB))).face_landmarks[0]; p = np.array([(q.x * w, q.y * h) for q in r], np.int32); m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [p[C.OVAL]], 1); F = m > 0
    lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); back = lambda a: np.where(a <= .0031308, a * 12.92, 1.055 * np.clip(a, 0, None) ** (1 / 2.4) - .055); y = lin(x.astype(np.float32) / 255)
    lab = lambda a: cv2.cvtColor(np.clip(a * 255, 0, 255).astype(np.uint8), cv2.COLOR_BGR2LAB).astype(np.float32); lo, hi = .5, 24
    now = cv2.GaussianBlur(lab(x.astype(np.float32) / 255)[..., 0] / 2.55, (0, 0), w / 22); mine = float(np.median(now[F])); need = np.clip((face_goal + 4 - now) / max(1, face_goal + 4 - mine), 0, 1)[..., None]          # 1 = as dark as her face, 0 = bright enough
    for _ in range(18):                                     # like a longer exposure, bright parts roll off softly
        g = (lo + hi) / 2; z = y * g ** need; z = np.where(z > .5, .5 + .45 * (1 - np.exp(-(z - .5) / .45)), z); v = np.median(lab(back(z))[..., 0][F]) / 2.55; lo, hi = (g, hi) if v < face_goal else (lo, g)
    out = back(z); l = lab(out); a, b = l[..., 1][F].mean() - 128, l[..., 2][F].mean() - 128; l[..., 1] += np.clip(a, *red) - a; l[..., 2] -= max(0, b - yellow); q = cv2.cvtColor(np.clip(l, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR); return cv2.fastNlMeansDenoisingColored(q, None, 3, 5, 5, 11) if g > 3 else q, round(g, 1)
if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    y, g = lift(cv2.imread(sys.argv[1])); cv2.imwrite(sys.argv[2], y); print("light times", g); C.check(sys.argv[2])
