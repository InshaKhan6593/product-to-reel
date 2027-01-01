"""The product sheet for nothing, cut out of the client's own photos: no letter can go wrong. Free.
  python sheet.py source/sheet_final.jpg "lid.png:5" "open.jpg:5" "brush.png:9"
        each photo with the real height of the thing in cm. All of them stand in the same scale on light grey, 2016 x 864
  python sheet.py source/sheet_final.jpg "both.png:5:0.5,0,1,1"        only a part of a photo: left, top, right, bottom from 0 to 1
Needs photos with a plain white or see-through background, most shops have them. Other background: it stops, then prompts/sheet.txt (Seedream, about $0.03).
On the sheet belong: the pack shut from the front, the open pack with what is inside, the tool she uses, and for serums and creams how it looks on skin."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import sys
from pathlib import Path
import cv2, numpy as np
W, H, GREY = 2016, 864, 226
def cut(spec):
    a = spec.rsplit(":", 2) if spec.count(",") == 3 else spec.rsplit(":", 1); f, cm = Path(a[0]), float(a[1])
    im = cv2.imdecode(np.fromfile(str(f), np.uint8), cv2.IMREAD_UNCHANGED)
    if im is None: sys.exit(f"cannot read {f}")
    if im.ndim == 2: im = cv2.cvtColor(im, cv2.COLOR_GRAY2BGR)
    if len(a) == 3: h, w = im.shape[:2]; l, t, r, b = map(float, a[2].split(",")); im = im[int(t * h):int(b * h), int(l * w):int(r * w)]
    if im.shape[2] == 4: al = im[:, :, 3:] / 255; im = (im[:, :, :3] * al + 255 * (1 - al)).astype(np.uint8)
    im = cv2.copyMakeBorder(im, 6, 6, 6, 6, cv2.BORDER_REPLICATE); h, w = im.shape[:2]; white = (im.min(2) >= 246).astype(np.uint8)
    edge = np.concatenate([white[0], white[-1], white[:, 0], white[:, -1]]).mean()
    if edge < .6: sys.exit(f"STOP  {f.name}: the background is not plain white ({edge:.0%} of the edge). Take another photo, cut it out by hand, or use prompts/sheet.txt with Seedream")
    n, lab = cv2.connectedComponents(white); out = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); mask = np.where(np.isin(lab, out[out > 0]), 0, 255).astype(np.uint8)      # only the white around it, white inside the pack stays
    mask = cv2.GaussianBlur(cv2.erode(mask, np.ones((3, 3), np.uint8)), (0, 0), .8); ys, xs = np.where(mask > 40)
    if not len(ys): sys.exit(f"STOP  {f.name}: nothing but white in it")
    s = slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1); return f.name, cm, im[s], mask[s]
def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 3: sys.exit(__doc__)
    I = [cut(a) for a in sys.argv[2:]]; wide = sum(c * i.shape[1] / i.shape[0] for _, c, i, _ in I); px = min(H * .92 / max(c for _, c, _, _ in I), W * .86 / wide); B = np.full((H, W, 3), GREY, np.uint8); gap = (W - wide * px) / (len(I) + 1); x = gap
    for name, cm, im, m in I:
        h = int(cm * px); w = max(1, int(im.shape[1] * h / im.shape[0])); q = cv2.INTER_AREA if h < im.shape[0] else cv2.INTER_CUBIC; im = cv2.resize(im, (w, h), interpolation=q); a = cv2.resize(m, (w, h), interpolation=q)[:, :, None] / 255; y = (H - h) // 2; X = int(x)
        B[y:y + h, X:X + w] = im * a + B[y:y + h, X:X + w] * (1 - a); print(f"  {name}: {cm:g} cm high, {w / px:.1f} cm wide" + ("   LOOK the photo is small, letters may be soft" if m.shape[0] < h * .7 else "")); x += w + gap
    out = Path(sys.argv[1]); out.parent.mkdir(parents=True, exist_ok=True); cv2.imencode(".jpg", B, [cv2.IMWRITE_JPEG_QUALITY, 95])[1].tofile(str(out)); print(f"{out}  {W} x {H}, {px:.0f} pixels for one cm, everything in the same scale. Look at it: is every size right beside the others?")
if __name__ == "__main__": main()
