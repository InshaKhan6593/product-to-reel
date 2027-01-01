"""How red is the skin? Cheeks, nose and lips against her own forehead and neck, 0 = same colour.   python scripts/redness.py picture ..."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent))
import angles as A, cv2, numpy as np, mediapipe as mp
CH, NO, FO, LI = [50, 280, 205, 425, 117, 346], [4, 5, 45, 275], [151, 9, 108, 337, 69, 299], [17, 314, 84, 13, 85, 315]
def red(f):
    h, w = f.shape[:2]; s = 500 / w; f = cv2.resize(f, (500, int(h * s)), interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC); h, w = f.shape[:2]
    r = A.det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)))
    if not r.face_landmarks: return None
    q = np.array([(a.x * w, a.y * h) for a in r.face_landmarks[0]]); L = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(float); d = max(3, int(np.ptp(q[:, 0]) * .03))
    P = lambda I: np.median(np.concatenate([L[max(0, int(q[i][1]) - d):int(q[i][1]) + d, max(0, int(q[i][0]) - d):int(q[i][0]) + d].reshape(-1, 3) for i in I]), 0)
    fo, ch, no, li = P(FO), P(CH), P(NO), P(LI); return [fo[1] - 128, ch[1] - fo[1], no[1] - fo[1], li[1] - fo[1], fo[2] - 128]
if __name__ == "__main__":
    print("forehead red | cheeks + | nose + | lips + | yellow")
    for p in sys.argv[1:]:
        r = red(cv2.imread(p)); print(Path(p).parent.name + "/" + Path(p).stem, [round(x, 1) for x in r] if r else "no face")
