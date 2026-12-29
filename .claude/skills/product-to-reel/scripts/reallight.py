"""Gives a picture of a woman the light of a real phone reel: her face not too bright, living skin colour, no burnt-out whites, the room behind her darker, cooler and a little softer. Free.

  python reallight.py in.png out.png [--room 0.68] [--keep-colour]        room: how bright the room stays, 1 = as it was

The owner chose this look on 26 December 2026 ("number 3" on characters/real_light/light_test.jpg). Only brightness, colour and softness change, nothing is painted: face, hair, clothes and things stay what they are.
Indoors only, a bright sky turns grey. Once, on the finished first picture, never twice. Then realcheck.py. For a woman with darker skin use --keep-colour: the skin colour was only measured for light skin."""
import argparse, sys
sys.path.insert(0, __file__.rsplit("reallight.py", 1)[0] or ".")
import cv2, mediapipe as mp, numpy as np
import realcheck as C

FACE, RED, WHITE = 64, 20.5, 70          # the middle of the real ones; whites above 70 are pressed together


def around(h, w, p):
    """1 at her face, hair and body, softly down to 0 in the room. No cut-out: a cut-out made blonde hair grey and drew an edge around a hand (26 December 2026)."""
    fw = p[:, 0].max() - p[:, 0].min(); cx, cy = (p[:, 0].max() + p[:, 0].min()) / 2, (p[:, 1].max() + p[:, 1].min()) / 2; Y, X = np.mgrid[:h, :w]
    head = np.exp(-(((X - cx) / (1.3 * fw)) ** 2 + ((Y - cy) / (1.6 * fw)) ** 2) ** 1.6); body = np.where(Y > cy + .75 * fw, np.exp(-((X - cx) / (1.9 * fw)) ** 4), 0)
    return cv2.GaussianBlur(np.maximum(head, body).astype(np.float32), (0, 0), w / 29)


def light(x, room=.68, colour=True):
    r = C.FACE.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(x, cv2.COLOR_BGR2RGB)))
    if not r.face_landmarks: return None
    h, w = x.shape[:2]; p = np.array([(q.x * w, q.y * h) for q in r.face_landmarks[0]]); face = np.zeros((h, w), np.uint8); cv2.fillPoly(face, [p[C.OVAL].astype(np.int32)], 1); F = face > 0
    lab = cv2.cvtColor(x, cv2.COLOR_BGR2LAB).astype(np.float32); L, a, b = lab[..., 0] / 2.55, lab[..., 1] - 128, lab[..., 2] - 128; me = around(h, w, p)
    bright, red = float(np.median(L[F])), float(np.median(a[F]))
    # skin: everything that has the colours of her own face, so hands and arms too
    mid, wide = np.median(lab[F], 0), np.maximum(lab[F].std(0), [18, 5, 6]); d = np.sqrt((((lab - mid) / wide / [2.2, 1.6, 1.6]) ** 2).sum(-1)); like = np.clip(1.6 - d, 0, 1); n, part, st, _ = cv2.connectedComponentsWithStats((like > .3).astype(np.uint8))
    mine = [i for i in range(1, n) if st[i, 4] > 40 and me[part == i].mean() > .3]; like = like * np.isin(part, mine)          # a beige ceiling has the colour of skin too, but it is far from her
    skin = np.maximum(like, cv2.GaussianBlur(face.astype(np.float32), (0, 0), w / 80) * .9); skin = cv2.GaussianBlur(skin.astype(np.float32), (0, 0), w / 144)
    lips = np.zeros((h, w), np.uint8); cv2.fillPoly(lips, [cv2.convexHull(p[C.HOLES[2]].astype(np.int32))], 1); dry = 1 - cv2.GaussianBlur(cv2.dilate(lips, np.ones((5, 5), np.uint8)).astype(np.float32), (0, 0), w / 250)          # lips have their own colour already, or they turn pink
    if bright > FACE: L = 100 * (np.clip(L, 0, 100) / 100) ** (np.log(FACE / 100) / np.log(min(bright, 97) / 100))
    L = np.where(L > WHITE, WHITE + (L - WHITE) * .62, L)
    if colour and red < RED: a = a + skin * dry * (RED - red) * .85          # the same everywhere on her skin, not only on the cheeks
    near = np.maximum(me, skin); L = L * (room + (1 - room) * near)
    cool = .45 + .55 * near; b = b * np.maximum(cool, np.clip((b - 16) / 14, 0, 1))          # beige walls get cooler, a lamp or a yellow chair keeps its colour
    out = cv2.cvtColor(np.dstack([np.clip(L * 2.55, 0, 255), np.clip(a + 128, 0, 255), np.clip(b + 128, 0, 255)]).astype(np.uint8), cv2.COLOR_LAB2BGR).astype(np.float32)
    out = out * near[..., None] + cv2.GaussianBlur(out, (0, 0), w / 480) * (1 - near[..., None]); return cv2.GaussianBlur(out, (0, 0), w / 1030).astype(np.uint8)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q.add_argument("picture"); q.add_argument("out"); q.add_argument("--room", type=float, default=.68); q.add_argument("--keep-colour", action="store_true"); a = q.parse_args()
    if a.picture == a.out: sys.exit("Keep the original, give another name for the result")
    x = cv2.imread(a.picture); y = light(x, a.room, not a.keep_colour) if x is not None else None
    if y is None: sys.exit("No picture, or no face in it")
    cv2.imwrite(a.out, y); C.check(a.picture); C.check(a.out)
