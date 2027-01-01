"""Take painted redness out of a picture, for free. Only the colour changes, light, pores and shape stay.
python scripts/lessred.py in.jpg out.jpg [skin red goal] [lips goal above the skin]"""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent))
import angles as A, cv2, numpy as np, mediapipe as mp
OVAL = [10, 338, 297, 332, 284, 251, 389, 356, 454, 323, 361, 288, 397, 365, 379, 378, 400, 377, 152, 148, 176, 149, 150, 136, 172, 58, 132, 93, 234, 127, 162, 21, 54, 103, 67, 109]
LIPS = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 267, 0, 37, 39, 40, 185]; EYES = ([33, 160, 158, 133, 153, 144], [362, 385, 387, 263, 373, 380])
def fix(f, goal=None, lip=11):
    h, w = f.shape[:2]; r = A.det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB))); q = np.array([(a.x * w, a.y * h) for a in r.face_landmarks[0]]); fw = np.ptp(q[:, 0])
    L = cv2.cvtColor(f.astype(np.float32) / 255, cv2.COLOR_BGR2LAB); a = L[..., 1]; b = L[..., 2]
    d = int(fw * .03); fo = np.median(np.concatenate([a[int(q[i][1]) - d:int(q[i][1]) + d, int(q[i][0]) - d:int(q[i][0]) + d].ravel() for i in (151, 9, 108, 337)])); T = min(fo, goal) if goal else fo
    P = lambda I, g=0: (lambda m: cv2.dilate(m, np.ones((g, g), np.uint8)) if g else m)(cv2.fillPoly(np.zeros((h, w), np.uint8), [q[I].astype(int)], 255))
    up = q[OVAL].copy(); mid = q[9]; top = up[:, 1] < mid[1]; up[top] += (up[top] - mid) * .72   # the forehead goes up to the hair
    face = cv2.dilate(cv2.fillPoly(np.zeros((h, w), np.uint8), [cv2.convexHull(up.astype(np.int32))], 255), np.ones((int(fw * .05) | 1,) * 2, np.uint8)); neck = np.zeros((h, w), np.uint8); cv2.ellipse(neck, (int(q[152][0]), int(q[152][1] + fw * .45)), (int(fw * .6), int(fw * .75)), 0, 0, 360, 255, -1)
    ear = np.zeros((h, w), np.uint8); [cv2.circle(ear, (int(q[i][0]), int(q[i][1])), int(fw * .22), 255, -1) for i in (234, 454)]
    lips = P(LIPS); eyes = np.zeros((h, w), np.uint8); [cv2.fillPoly(eyes, [q[e].astype(int)], 255) for e in EYES]
    soft = lambda m, s: cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), s)
    skin = ((a > 4) & (b > 3) & (L[..., 0] > 28)).astype(np.float32); skin = cv2.GaussianBlur(skin, (0, 0), 3); m = np.clip(np.maximum(soft(face, fw * .02), .8 * np.maximum(soft(neck, fw * .06), soft(ear, fw * .03))), 0, 1) * skin * (1 - soft(eyes, 2))
    ml = np.clip(soft(cv2.dilate(lips, np.ones((3, 3), np.uint8)), 2.5), 0, 1); ms = m * (1 - ml)
    down = np.where(a > T, (T + (a - T) * .32) - a, 0) * ms; down = cv2.GaussianBlur(down.astype(np.float32), (0, 0), 1.6)
    la = np.median(a[lips > 0]); k = np.clip((T + lip - T) / max(la - T, 1), .35, 1); dl = np.where(a > T, (T + (a - T) * k) - a, 0) * ml
    L[..., 1] = a + down + dl; return np.clip(cv2.cvtColor(L, cv2.COLOR_LAB2BGR) * 255, 0, 255).astype(np.uint8)
if __name__ == "__main__":
    i, o, *g = sys.argv[1:]; cv2.imwrite(o, fix(cv2.imread(i), *map(float, g)), [cv2.IMWRITE_JPEG_QUALITY, 97])
