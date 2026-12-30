"""Did she say everything? Words of a take with their times, compared with the lines in PROMPT.md. Free, a few seconds.
  python <skill>/scripts/takewords.py campaigns/<job>/<idea> ["Brand and product names, spelled right"]
Reads take.mp4 and PROMPT.md in that folder, writes words.json for edit_reel.py. MISSING = the model skipped it."""
import difflib, json, os, re, sys
from pathlib import Path
d = Path(sys.argv[1]); names = sys.argv[2] if len(sys.argv) > 2 else ""; sys.stdout.reconfigure(encoding="utf-8")
raw = (d / "PROMPT.md").read_text(encoding="utf-8"); m = re.search(r"```text\n(.*?)```", raw, re.S)
lines = re.findall(r'(?:says?|talking|keeps talking)[^"\n]*"([^"]+)"', m[1] if m else raw)
import torch
if torch.cuda.is_available(): lib = str(Path(torch.__file__).parent / "lib"); os.add_dll_directory(lib); os.environ["PATH"] = lib + os.pathsep + os.environ["PATH"]
from faster_whisper import WhisperModel
w = WhisperModel("small", device="cuda" if torch.cuda.is_available() else "cpu", compute_type="int8", local_files_only=False)
seg = w.transcribe(str(d / "take.mp4"), language="en", word_timestamps=True, condition_on_previous_text=False, initial_prompt=names or None)[0]
W = [{"w": x.word.strip(), "s": round(float(x.start), 2), "e": round(float(x.end), 2)} for s in seg for x in s.words or []]
# a word often "starts" inside the silence before it, then its caption comes too early: move it to where the sound starts (26 Dec 2026, up to 0.7 s)
import subprocess, numpy as np
A = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(d / "take.mp4"), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout, np.int16) / 32768
L = np.array([20 * np.log10(np.sqrt((A[i:i + 320] ** 2).mean()) + 1e-6) for i in range(0, len(A) - 319, 320)]); quiet = np.percentile(L, 90) - 22 if len(L) else -99
for q in W:
    k, end = int(q["s"] / .02), int(q["e"] / .02) - 5
    while k < min(end, len(L)) and L[k] < quiet: k += 1
    if k * .02 - q["s"] > .1: q["s"] = round(k * .02, 2)
key = lambda t: re.sub(r"[^a-z0-9]", "", t.lower()); want = [x for l in lines for x in l.split() if key(x)]; bad = 0; fix = []; brand = {key(x) for x in names.split()} - {""}; wrong = []      # a brand name that sounds wrong: "a wrong name", three programs heard it (29 Dec 2026)
for tag, a, b, i, j in difflib.SequenceMatcher(None, [key(x) for x in want], [key(x["w"]) for x in W], autojunk=False).get_opcodes():
    if tag == "equal":
        for k in range(b - a): W[i + k]["w"] = want[a + k]        # our own spelling, commas and full stops
        continue
    if tag != "insert" and (hit := [x for x in want[a:b] if key(x) in brand and x[:1].isupper()]): wrong.append((round(W[min(i, len(W) - 1)]["s"], 1) if W else 0, " ".join(hit), " ".join(x["w"] for x in W[i:j])))
    if tag == "replace" and b - a <= 2 and j - i <= 2:              # one or two words misheard ("and I" for "I've"): the captions take our script, HEARD is still printed below
        fix.append((i, j, " ".join(want[a:b])))
    at = W[min(i, len(W) - 1)]["s"] if W else 0; bad += tag == "delete" and b - a > 1
    print({"delete": "MISSING", "insert": "EXTRA  ", "replace": "HEARD  "}[tag], f"near {at:.1f} s:", " ".join(want[a:b]), "->" if tag == "replace" else "", " ".join(x["w"] for x in W[i:j]))
for i, j, t in fix: W[i]["w"], W[i]["e"] = t, W[j - 1]["e"]; W[i + 1:j] = [None] * (j - i - 1)
W = [w for w in W if w]
gaps = [(round(q["s"] - p["e"], 1), p["e"]) for p, q in zip(W, W[1:]) if q["s"] - p["e"] > .8]
for t, a, b in wrong: print(f"STOP     the name at {t} s: the script says \"{a}\", heard was \"{b}\". The caption would hide it. Listen with a second program and beside an earlier take that says it right. Wrong? End the reel before it, name as text")
k = next((n + 1 for n in range(len(W) - 2, -1, -1) if W[n]["w"][-1:] in ".?!"), 0); end = W[k:]      # her last sentence. Gwen, 30 Dec 2026: 7 words in 1.4 s, the owner heard "linked" wrong. Good takes: 2.4 to 3.5
if len(end) > 3 and (v := len(end) / max(.1, end[-1]["e"] - end[0]["s"])) > 4: print(f"HURRIED the last sentence, {v:.1f} words a second from {end[0]['s']} s on: {' '.join(w['w'] for w in end)}. Listen to it. Not clear? End the reel before it, name and link as text")
for g, t in gaps: print(f"SILENT  {g} s from {t:.1f} s on")
(d / "words.json").write_text(json.dumps(W, ensure_ascii=False), encoding="utf-8")
print(f"{len(W)} words heard, {len(want)} in the script. " + ("A line is missing: repair it with text in the edit, or make that part new" if bad else "No line is missing. HEARD can be a mistake of the listening program, so listen there"))
