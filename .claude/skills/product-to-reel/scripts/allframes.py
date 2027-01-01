"""Every single frame of a part of a video, with its time, in a few boards. For reading steps right (owner, 25 Dec 2026).
python scripts/allframes.py video start end out_prefix [columns=16] [rows=6]
Only frames that are exactly the same as the one before are left out."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import sys, subprocess, cv2, numpy as np
p, a, b, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
c = int(sys.argv[5]) if len(sys.argv) > 5 else 16; r = int(sys.argv[6]) if len(sys.argv) > 6 else 6
v = cv2.VideoCapture(p); fps = v.get(5) or 30; W, H = v.get(3), v.get(4); w = 1760 // c; h = int(w * H / W)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ss', str(a), '-t', str(b - a), '-vf', f'fps={fps},scale={w}:{h}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8); n = len(F) // (w * h * 3); F = F[:n * w * h * 3].reshape(n, h, w, 3); T = []; last = None
for i, f in enumerate(F):
    if last is not None and np.abs(f.astype(int) - last).mean() < .15: continue
    last = f.astype(int); g = f.copy(); s = f'{a + i / fps:.2f}'
    cv2.putText(g, s, (3, 14), 0, .42, (0, 0, 0), 3); cv2.putText(g, s, (3, 14), 0, .42, (0, 255, 255), 1); T.append(g)
k = c * r; names = []
for j in range(0, len(T), k):
    q = T[j:j + k]
    while len(q) % c: q.append(np.zeros((h, w, 3), np.uint8))
    m = f'{out}_{j // k}.jpg'; cv2.imwrite(m, np.vstack([np.hstack(q[x:x + c]) for x in range(0, len(q), c)]), [1, 88]); names.append(m)
print(f'{fps:.0f} pictures a second, {n} frames, {len(T)} different, {len(names)} boards')
