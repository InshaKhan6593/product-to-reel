"""How much of a script is about the product?  Free.   python share.py scripts.md [--seconds 24]
Put a mark before every part:  [P] the product: what it is, what is in it, how it goes on, how it feels, where to get it   [N] the problem it is for, or what others do   [L] anything else from her life
One script under each line that starts with ##.  Measured on 24 adverts that keep running (references/selling.md): product 85 %, problem 8 %, anything else 0 %, half of them ask at the end."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import re, sys
from pathlib import Path
def count(text, sec=24):
    parts = re.findall(r"\[([PNL])\]([^\[]*)", text); w = lambda s: len(re.findall(r"[A-Za-z0-9']+", s)); n = sum(w(t) for _, t in parts) or 1; got = {k: sum(w(t) for m, t in parts if m == k) / n * 100 for k in "PNL"}
    before = 0
    for m, t in parts:
        if m == "P": break
        before += w(t)
    return n, got, before / n * sec, parts
def judge(name, text, sec=24):
    n, g, first, parts = count(text, sec); out = []
    if g["P"] < 65: out.append(f"STOP  only {g['P']:.0f} % about the product. Adverts that keep running: 85 %, hardly one under 50 %")
    if g["L"] > 10: out.append(f"STOP  {g['L']:.0f} % is about something else, 10 % is our limit. In most of 24 running adverts it is 0 %, in 23 of them under 15 %")
    if first > 8: out.append(f"STOP  the product comes at {first:.0f} s. Half of the adverts have it within 3 s")
    if parts and not re.search(r"\b(link|linked|below|basket|get it|try it|look (it|them) up|find it|shop)\b", parts[-1][1], re.I): out.append("LOOK  nobody is told where to get it")
    if not n / 4.0 <= sec <= n / 3.0: out.append(f"LOOK  {n} words in {sec} s, good are {int(sec*3.1)} to {int(sec*3.7)}")
    print(f"{name}: {n} words, product {g['P']:.0f} %, problem {g['N']:.0f} %, else {g['L']:.0f} %, product from {first:.1f} s"); [print("   ", o) for o in out]; return sum(o.startswith("STOP") for o in out)
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); a = sys.argv[1:]; sec = float(a[a.index("--seconds") + 1]) if "--seconds" in a else 24; bad = 0
    for b in re.split(r"^## ", Path(a[0]).read_text(encoding="utf-8"), flags=re.M)[1:]:
        h, _, t = b.partition("\n")
        if "[P]" in t: bad += judge(h.strip(), t, sec)
    print("READY" if not bad else f"NOT READY: {bad} to fix"); sys.exit(1 if bad else 0)
