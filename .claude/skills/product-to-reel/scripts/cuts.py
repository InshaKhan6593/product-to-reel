"""Finds the cuts of a video, also small jump cuts.   python cuts.py <video> ..."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import subprocess, sys
import numpy as np


def frames(path, size, rate, pixels):
    """All frames of the video at one size, as an array."""
    w, h = size
    depth = 3 if pixels == "rgb24" else 1
    vf = f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2" + (f",fps={rate}" if rate else "")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-i", path, "-vf", vf, "-pix_fmt", pixels, "-f", "rawvideo", "pipe:1"],
                         capture_output=True).stdout
    step = w * h * depth
    a = np.frombuffer(raw[:len(raw) // step * step], np.uint8)
    return a.reshape(-1, h, w, 3) if depth == 3 else a.reshape(-1, h, w)


def find_cuts(path):
    fps = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", path], text=True).strip().strip(",")
    a, b = fps.split("/")
    fps = min(30.0, float(a) / float(b))
    g = frames(path, (90, 160), round(fps, 3), "gray").astype(np.int16)
    diff = np.abs(g[1:] - g[:-1]).mean(axis=(1, 2))
    cuts = []
    for i, d in enumerate(diff):
        near = np.concatenate([diff[max(0, i - 8):i], diff[i + 1:i + 9]])
        if d > 7 and d > 3.5 * (np.median(near) + 0.6) and d >= near.max() * 0.9:
            t = (i + 1) / fps
            if not cuts or t - cuts[-1] > 0.2:
                cuts.append(round(t, 2))
    return cuts, len(g) / fps


if __name__ == "__main__":
    for p in sys.argv[1:]:
        c, s = find_cuts(p); print(p, f"{s:.1f} s, {len(c)} cuts, a new picture every {s / (len(c) + 1):.1f} s", c)
