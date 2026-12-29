"""Is everything here that the skill needs? Free, changes nothing, never shows a key.   python setup_check.py"""
import importlib.util, os, shutil, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); bad = 0
def line(ok, name, how, need=True):
    global bad
    bad += need and not ok; print(("OK       " if ok else "MISSING  " if need else "OPTIONAL ") + name + ("" if ok else "\n         " + how))
line(sys.version_info[:2] == (3, 12), "Python 3.12", f"This is Python {sys.version_info[0]}.{sys.version_info[1]}. The package versions are tested with 3.12 only, so take that one: python.org/downloads", need=False)
PINS = Path("requirements.txt").exists()
for p in ("ffmpeg", "ffprobe"): line(shutil.which(p) is not None, p, "Windows: winget install Gyan.FFmpeg     Mac: brew install ffmpeg")
for mod, pip in (("cv2", "opencv-python"), ("numpy", "numpy"), ("PIL", "pillow"), ("mediapipe", "mediapipe"), ("faster_whisper", "faster-whisper"), ("torch", "torch")): line(importlib.util.find_spec(mod) is not None, pip, "pip install -r requirements.txt" if PINS else f"pip install {pip}")
H = Path(__file__).resolve().parent
for m in ("face.task", "hand.task"): line((H / "models" / m).exists(), "models/" + m, "Copy the whole skill folder again, this file belongs to it")
import reel_text
def there(f):
    try: reel_text.font(f, 40); return True
    except OSError: return False
line(all(there(f) for f in reel_text.FONTS), "fonts for the text on the video", "Copy the whole skill folder again, the folder scripts/fonts belongs to it")
key = bool(os.environ.get("APIFY_TOKEN")) or any(l.startswith("APIFY_TOKEN=") and l.split("=", 1)[1].strip() for d in [Path.cwd(), *Path.cwd().parents] if (d / ".env").exists() for l in (d / ".env").read_text(encoding="utf-8").splitlines())
line(key, "Apify key", "Write APIFY_TOKEN=your_key into a file .env in your working folder (apify.com, Settings, API). Never share this file. Only for bringing in new videos to learn from, adverts work without it", need=False)
print("\nNot checked here, Claude looks for them itself: the connection to fal (women, picture edits, videos). Sign in through the browser, no key.")
print("READY" if not bad else f"{bad} things are missing"); sys.exit(bool(bad))
