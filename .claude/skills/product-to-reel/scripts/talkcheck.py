"""Does her text sound like talking, and does she tell enough about the product? Compares it with 47 real English skincare creators who talk while they put something on. Free.

  python talkcheck.py <PROMPT.md>          or   python talkcheck.py "Oh no, it's running, and ..."

The numbers are the middle half of the real ones (their first minute, words written down by a program, 26 December 2026). No real text is stored here."""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import re, sys
from pathlib import Path
REAL = {"words in a sentence": (8.8, 16.0), "I, I'm, my": (2.7, 8.5), "and": (2.6, 4.5), "so": (0.5, 1.7), "short forms": (2.0, 4.6)}
WHY = {"words in a sentence": "short ones sound like a list. Let them run on with and, so, because, but", "I, I'm, my": "she talks about what she does and thinks right now, never about how long she has used it", "and": "", "so": "", "short forms": "it's, I've, don't"}
# owner, 26 Dec 2026: "we talk less about the product, our goal is to hook people and tell them about the product". 31 real reels, first 30 s: 4 of 6 kinds, half of the words
TELL = {"its name": r"(?:It's|it's|called|This is|this is|from|the) [A-Z][A-Za-z]+", "what is in it": r"(?i)\b(peptide|ceramide|retin|niacinamide|vitamin c|hyaluronic|squalane|collagen|centella|panthenol|glycerin|oat|spf ?\d|\w+ acid|extract|percent)", "how it feels or looks": r"(?i)\b(light|thick|rich|creamy|sticky|greasy|watery|silky|smooth|texture|melts?|sinks?|gel|milky|smells?|runny|runs|heavy|shiny|oils?)\b",
    "who or what it is for": r"(?i)\b(for (?:\w+,? ){0,3}(?:skin|lips|eyes|hair|hands|face)|dull|tired|dry|oily|sensitive|redness|red|dark spots|fine lines|pores|hydrat\w+|bright\w*|glow\w*|calm\w*|barrier)\b", "when or with what": r"(?i)\b(morning|night|evening|under|on top|before|after|make-?up|sun ?cream|spf|moisturi[sz]er|\w+ drops|twice)\b"}
def product(t):
    got = {k: re.findall(p, t) for k, p in TELL.items()}; no = [k for k, v in got.items() if not v]
    print("  about the product:"); [print(f"    {k:24}{'yes' if v else 'MISSING'}") for k, v in got.items()]
    bad = "its name" in no or "who or what it is for" in no          # the others are a hint: a quota made five scripts for one product sound alike
    print("  TOO LITTLE ABOUT THE PRODUCT: nobody knows its name or what it is for. The other kinds are a hint, real creators touch about 4 in 30 s. Only facts from the pack or the brand's page" if bad else "  ENOUGH ABOUT THE PRODUCT"); return not bad
def words(t): return re.findall(r"[a-z']+", t.lower().replace("\u2019", "'"))
def said(p):
    t = Path(p).read_text(encoding="utf-8"); return " ".join(re.findall(r"(?:says|talking|until)[^\n]*?: \"([^\"]+)\"", t.split("```text")[-1]))
def measure(t):
    w = words(t); n = max(1, len(w)); s = sorted(len(words(q)) for q in re.split(r"[.!?]+", t) if words(q)); c = lambda p: 100 * sum(bool(re.fullmatch(p, q)) for q in w) / n
    return {"words in a sentence": (s[len(s) // 2] + s[(len(s) - 1) // 2]) / 2 if s else 0, "I, I'm, my": c(r"i|i'm|i've|i'll|i'd|my|me"), "and": c("and"), "so": c("so"), "short forms": c(r"[a-z]+'[a-z]+")}, n
def check(t):
    m, n = measure(t); bad = [k for k in ("words in a sentence", "I, I'm, my") if m[k] < REAL[k][0]]
    print(f"  {n} words"); [print(f"  {k:22}{m[k]:5.1f}   real {a:g} to {b:g}" + ("   TOO LITTLE: " + WHY[k] if k in bad else "")) for k, (a, b) in REAL.items()]
    print("  SOUNDS LIKE A SCRIPT" if bad else "  SOUNDS LIKE TALKING (by numbers, read it aloud too)"); return not bad
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) < 2: sys.exit(__doc__)
    a = sys.argv[1]; t = said(a) if a.endswith(".md") else a; ok = check(t); sys.exit(0 if product(t) and ok else 1)
