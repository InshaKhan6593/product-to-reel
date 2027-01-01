"""Look closely at one of our own takes.   python check.py <video> <from> <to> <fps> <out.jpg> [columns]"""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import subprocess, sys
import cv2, numpy as np
v, a, b, fps, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 9
cap, tiles = cv2.VideoCapture(v), []
print(cap.get(3), cap.get(4), cap.get(5), "fps", round(cap.get(7) / cap.get(5), 2), "s")
for t in np.arange(a, b, 1 / fps):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read()
    if not ok: break
    f = cv2.resize(f, (164, int(164 * f.shape[0] / f.shape[1])), interpolation=cv2.INTER_AREA)
    bar = np.full((18, 164, 3), 25, np.uint8); cv2.putText(bar, f"{t:.2f}", (3, 13), 0, .42, (120, 230, 255), 1, cv2.LINE_AA)
    tiles.append(cv2.copyMakeBorder(np.vstack([f, bar]), 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=(70, 70, 70)))
tiles += [np.zeros_like(tiles[0])] * (-len(tiles) % cols)
cv2.imwrite(out, np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
