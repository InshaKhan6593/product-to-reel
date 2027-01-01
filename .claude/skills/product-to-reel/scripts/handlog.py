"""What do her hands do, second by second, and would a real person do that? Free.   python handlog.py <folder with take.mp4>
Makes large pictures of her hands only (hands_1.jpg ...) and hands.md with one line for each second. Fill in every line by looking at the pictures.
edit_reel.py does not make the reel before hands.md is filled in.
Why: 26 Dec 2026, the owner saw at once that a woman screwed at a bottle that was already open. All frames had been looked at, but small, and nobody had asked whether it makes sense."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import sys
from pathlib import Path
import cv2, numpy as np
HEAD = "| Second | Hand at the left side | Hand at the right side | Pack: open or shut? Where is the cap? | Product: on which hand, on which side, how did it get there? Do her fingers touch it, what is left? | Would a real person do this? |\n|---|---|---|---|---|---|\n"
def filled(folder):
    """None = no file. Otherwise the seconds that are still empty and the lines that say no"""
    f = Path(folder) / "hands.md"
    if not f.exists(): return None
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in f.read_text(encoding="utf-8").splitlines() if l.startswith("| ") and not l.startswith("| Second")]
    return [r[0] for r in rows if len(r) < 5 or not all(r[1:])], [r[:4] + ["; ".join(c for c in r[3:] if c.lower().startswith(("no:", "no,")) or c.lower() == "no")] for r in rows if any(c.lower().startswith(("no:", "no,")) or c.lower() == "no" for c in r[3:])]
if __name__ == "__main__":
    d = Path(sys.argv[1]); c = cv2.VideoCapture(str(d / "take.mp4")); fps = c.get(5); n = int(c.get(7)); L = []; k = 0; page = 0
    for i in range(n):
        if not c.grab(): break
        if i % round(fps / 8): continue
        f = c.retrieve()[1]; h, w = f.shape[:2]; g = cv2.resize(f[int(.36 * h):], (235, int(235 * .64 * h / w)), interpolation=cv2.INTER_AREA)
        for col, t in (((0, 0, 0), 3), ((0, 255, 255), 1)): cv2.putText(g, f"{i / fps:.2f}", (5, 18), 0, .55, col, t)
        L.append(g)
    for a in range(0, len(L), 32):
        q = L[a:a + 32]; q += [np.zeros_like(L[0])] * (-len(q) % 8); page += 1; cv2.imwrite(str(d / f"hands_{page}.jpg"), np.vstack([np.hstack(q[x:x + 8]) for x in range(0, len(q), 8)]), [1, 88])
    f = d / "hands.md"
    if not f.exists(): f.write_text("# Her hands\n\nOne line is one row in the pictures hands_1.jpg and so on. Follow the pack and its cap from start to end: a cap is in one place only, an open pack is not opened again, nothing is waved around open, both hands have a job.\n\n" + HEAD + "".join(f"| {s} | | | | | |\n" for s in range(int(np.ceil(n / fps)))), encoding="utf-8")
    print(f"{page} pictures, 8 a second. Now fill in {f}")
