"""Are our ads really different from each other? One card for each ad, one memory, one check. Free, no internet.

  python different.py form                                   an empty card and the words to choose from
  python different.py suggest --n 4 [--product "..."]        frames we used least: why we stay, start, end, build. You choose what fits the product
  python different.py check cards.json           every new card against all earlier ads and against the others in the file
  python different.py keep cards.json                        into the memory, when the script is picked (checks first)
  python different.py map [--product "..."]                  all ads of ours in one table

cards.json: one card or a list. The memory is campaigns/ads.csv in the working folder, the same one that `reels.py log` and `ours` use.
What counts as different and why: references/variations.md. The tool sees equal choices and equal words. Whether two ideas MEAN the same, you judge: it prints the closest pair as a viewer would tell them (`told`)."""
import argparse, csv, json, re, sys
from collections import Counter
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent; ADS = Path("campaigns/ads.csv")
COLS = ["date", "ad", "product", "why_we_stay", "first_picture", "hands", "owner", "account", "version_of", "moment", "reason", "start", "woman", "place", "voice", "seconds", "cuts", "end", "words", "told", "temper"]
NEED = ["ad", "product", "account", "moment", "reason", "why_we_stay", "start", "first_picture", "hands", "woman", "place", "voice", "seconds", "cuts", "end", "words", "told", "temper"]
TEMPER = ["curious", "exact", "in a hurry", "unsure", "surprised", "tired", "quietly pleased", "annoyed", "in trouble", "dry"]          # dry = the joking, slightly sarcastic one we wrote again and again
VOICE = ["she talks", "laid over"]
BUILDS = [("short, one piece", 10, 16, 0), ("one long piece", 17, 24, 0), ("cut early, then calm", 18, 26, 1), ("calm, cut late", 18, 26, 1), ("three pieces", 22, 30, 2), ("long and calm", 27, 30, 1)]
SMALL = set("a an and the i i'm i've i'll it it's its is are was be been to of in on at so but or no not don't do does that that's this these those my me you your we she her with for from as just now then there here what when if up out off can have has had get got go going one two all any very really quite bit like well okay oh yes".split())


def starts():
    t = (HERE.parent / "references/starts.md").read_text(encoding="utf-8"); return [m.strip() for m in re.findall(r"^## \d+\. (.+)$", t, re.M)] + ["own"]
def reals(): return [json.loads(l) for l in (HERE.parent / "references/reels.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
def made(): return [{k: (r.get(k) or "") for k in COLS} for r in csv.DictReader(ADS.open(encoding="utf-8", newline=""))] if ADS.exists() else []
def save(A):
    ADS.parent.mkdir(parents=True, exist_ok=True)
    with ADS.open("w", encoding="utf-8", newline="") as f: w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows(A)
def plain(t): return re.findall(r"[a-z0-9']+", str(t).lower().replace("\u2019", "'"))
def stem(w): return re.sub(r"(?:'s|ing|ed|es|s|ly)$", "", w) if len(w) > 4 else w
def main_words(t): return {stem(w) for w in plain(t)} - {stem(w) for w in SMALL}
def cuts(c): v = c.get("cuts"); return [float(x) for x in (v if isinstance(v, list) else re.findall(r"[\d.]+", str(v or "")))]
def near(a, b): x, y = main_words(a), main_words(b); return len(x & y) / max(1, min(len(x), len(y)))
def pieces(t, n=4): w = plain(t); return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1) if len(set(w[i:i + n]) - SMALL) > 1}
def first(t): return re.split(r"(?<=[.?!])\s", str(t).strip())[0]
def alike_words(a, b):
    A, B = pieces(a["words"], 3), pieces(b["words"], 3); own = main_words(a["product"]) | main_words(b["product"]); x, y = main_words(a["words"]) - own, main_words(b["words"]) - own
    return round(max(len(A & B) / max(1, min(len(A), len(B))), len(x & y) / max(1, min(len(x), len(y)))), 2) if a["words"] and b["words"] else 0
def same_build(a, b):
    try: s, t = float(a["seconds"]), float(b["seconds"])
    except ValueError: return False
    c, d = cuts(a), cuts(b); return a["voice"] == b["voice"] and abs(s - t) <= 3 and len(c) == len(d) and all(abs(x / s - y / t) <= .12 for x, y in zip(c, d))
def choices(a, b):
    """The six choices that make an idea. Returns those that are the same."""
    out = [k for k in ("why_we_stay", "start", "end") if a[k] and a[k] == b[k] and a[k] != "own"]
    return out + [k for k, lim in (("moment", .5), ("reason", .5), ("hands", .6)) if a[k] and b[k] and near(a[k], b[k]) >= lim]


REASON = re.compile(r"(?:\b(?:it's|it is|it goes|it was|there's|this one's|is there|i'm)\b[^.?!]*?,? (?:so|because)\b|\bbecause (?:it|the|this|green|white)\b)[^.?!]*", re.I)          # two facts and a "so" between them: the "so" is a claim of its own
def faults(c):
    out = [f"'{k}' is empty" for k in NEED if c.get(k) in ("", None)]; ends = {r["end"] for r in reals()}; why = {r["why_we_stay"] for r in reals()}
    for k, ok in (("why_we_stay", why), ("start", set(starts())), ("end", ends), ("voice", set(VOICE)), ("temper", set(TEMPER))):
        if c.get(k) and c[k] not in ok: out.append(f"{k} '{c[k]}': choose one of {', '.join(sorted(x for x in ok if x))}")
    return out


def pair(a, b):
    """(level, what) for a new card a and an earlier or other card b. 2 = the same ad, 1 = look at it."""
    if a.get("version_of") == b["ad"]:
        out = []
        if a["account"] != b["account"]: out.append((2, "a version stays in the account of its ad. Another account gets an ad of its own"))
        if near(first(a["words"]), first(b["words"])) >= .6 and a["start"] == b["start"]: out.append((2, "a version needs a new first sentence and a new first picture, or it is the same video again"))
        return out
    out = []; w = alike_words(a, b); s = choices(a, b); f = SequenceMatcher(None, " ".join(plain(first(a["words"]))), " ".join(plain(first(b["words"])))).ratio()
    if w >= .6: out.append((2, f"{w:.0%} of the words are the same"))
    elif w >= .42: out.append((1, f"{w:.0%} of the words are the same"))
    if f >= .75: out.append((2, "nearly the same first sentence"))
    if len(s) >= 4 or {"reason", "start"} <= set(s) or {"moment", "reason"} <= set(s): out.append((2, "the same idea in other words: " + ", ".join(s)))
    elif near(a['told'], b['told']) >= .6: out.append((1, "told to a friend it is nearly the same sentence"))
    elif len(s) == 3: out.append((1, "three of six choices are the same: " + ", ".join(s)))
    if a["woman"] == b["woman"] and a["account"] != b["account"]: out.append((2, f"{a['woman']} belongs to the account {b['account'] or 'without a name'}. One face, one account"))
    if a["product"] == b["product"] and (p := sorted(pieces(a["words"]) & pieces(b["words"]), key=len, reverse=True)): out.append((1, "said before: \"" + "\", \"".join(p[:3]) + "\""))
    return out


def load(path): d = json.loads(Path(path).read_text(encoding="utf-8")); return [{**{k: "" for k in COLS}, **c} for c in (d if isinstance(d, list) else [d])]


def check(a):
    A, new, bad = [x for x in made()], load(a.cards), 0
    for i, c in enumerate(new):
        old = [x for x in A if x["ad"] != c["ad"]] + new[:i]; print(f"\n{c['ad']}  ({c['product']}, account {c['account'] or '?'})"); stop = faults(c)
        [print("  STOP  " + f) for f in stop]; bad += len(stop)
        if any(k in f for f in stop for k in ("'words'", "'seconds'")): print("  the rest is compared when the card is complete"); continue
        for m in list(dict.fromkeys(x.strip() for x in REASON.findall(c["words"])))[:3]: print(f"  LOOK  a reason: \"{m[:110]}\". Is the 'so' or 'because' on the pack too, or did we make it up?")
        found = sorted(((lv, what, x) for x in old for lv, what in pair(c, x)), key=lambda t: -t[0]); bad += sum(lv == 2 for lv, _, _ in found)
        for lv, what, x in found[:8]: print(f"  {'STOP' if lv == 2 else 'LOOK'}  {x['ad']}: {what}")
        row = [x for x in old if x["seconds"]][-a.last:]; same = [x["ad"] for x in row if same_build(c, x)]
        if len(same) >= 2 and not c["version_of"]: bad += len(same) >= 3; print(f"  {'STOP' if len(same) >= 3 else 'LOOK'}  built like {len(same)} of the last {len(row)} ads ({', '.join(same)}): about {float(c['seconds']):.0f} s, {len(cuts(c))} cut in the same place, {c['voice']}. `suggest` has other builds")
        mood = [x["ad"] for x in [y for y in old if y["temper"]][-a.last:] if x["temper"] == c["temper"]]
        if len(mood) >= 2 and not c["version_of"]: bad += len(mood) >= 3; print(f"  {'STOP' if len(mood) >= 3 else 'LOOK'}  the same temper as {len(mood)} of the last ads: {c['temper']} ({', '.join(mood)}). Another woman, or another day")
        full = [x for x in old if x["words"]]
        if full and not c["version_of"]:
            for x in sorted(full, key=lambda x: (x["product"] == c["product"], len(choices(c, x)), alike_words(c, x)), reverse=True)[:2 if any(x["product"] == c["product"] for x in full) else 1]: print(f"  READ  beside {x['ad']}: would a viewer say \"I have seen this one\"?\n        new:  {c['told']}\n        old:  {x['told']}")
    print(f"\n{'NOT DIFFERENT ENOUGH' if bad else 'NO COPY FOUND'}: {len(new)} cards, compared with {len(A)} ads of ours." + ("" if bad else " The READ pairs are for you: the tool cannot see when two ideas only mean the same")); return not bad


def keep(a):
    if not check(a) and not a.anyway: sys.exit("not kept. Change it, or --anyway if the owner wants it like this")
    A = made()
    for c in load(a.cards):
        c = {k: (" ".join(f"{x:g}" for x in cuts(c)) or "none") if k == "cuts" else str(c.get(k, "")) for k in COLS}; old = next((x for x in A if x["ad"] == c["ad"]), None)
        if old: old.update({k: v for k, v in c.items() if v})
        else: A.append({**c, "date": c["date"] or date.today().isoformat()})
    save(A); print(len(A), "ads in the memory")


def build(x):
    try: s = float(x["seconds"])
    except ValueError: return ""
    c = cuts(x); n = len(c); return "short, one piece" if s <= 16 and not n else "one long piece" if not n else "three pieces" if n >= 2 else "long and calm" if s >= 27 else "cut early, then calm" if c[0] / s < .42 else "calm, cut late"


def suggest(a):
    A = made(); mine = [x for x in A if not a.product or x["product"] == a.product] or A; R = reals(); used = lambda k, v: (sum(x[k] == v for x in mine), sum(x[k] == v for x in A[-8:]), sum(x[k] == v for x in A))
    liked = lambda k, v: -sum(r["reaction"]["likes_per_100_plays"] or 0 for r in R if r[k] == v) / max(1, sum(r[k] == v and r["reaction"]["likes_per_100_plays"] is not None for r in R))
    W = sorted({r["why_we_stay"] for r in R}, key=lambda v: (used("why_we_stay", v), liked("why_we_stay", v))); E = [e for e in sorted({r["end"] for r in R if r["end"]}, key=lambda v: (used("end", v), liked("end", v))) if e not in ("buy it", "slogan", "write to me", "follow me")]
    S = sorted(starts()[:-1], key=lambda v: used("start", v)); done = Counter(build(x) for x in A); B = sorted(BUILDS, key=lambda b: done[b[0]])
    print("Frames, least used first. The product decides: throw out what cannot be seen with it, and take the next one.\n")
    for i in range(a.n): b = B[i % len(B)]; print(f"{i + 1}. we stay because: {W[i % len(W)]:16} starts with: {S[i % len(S)]:34} ends: {E[i % len(E)]:26} build: {b[0]}, {b[1]} to {b[2]} s, {b[3]} cut{'s' * (b[3] != 1)}")
    print("\nstill free: " + ", ".join(W[a.n:a.n + 6]) + " | " + ", ".join(S[a.n:a.n + 6]))


def show(a):
    A = [x for x in made() if not a.product or x["product"] == a.product]; print(f"{'ad':30}{'account':12}{'we stay':16}{'start':30}{'end':24}{'build':22}woman")
    for x in A: print(f"{x['ad'][:28]:30}{x['account'][:10]:12}{x['why_we_stay'][:14]:16}{x['start'][:28]:30}{x['end'][:22]:24}{build(x):22}{x['woman']}")
    for k in ("why_we_stay", "start", "end", "voice"): print(f"  {k}: " + ", ".join(f"{v or '?'} {n}" for v, n in Counter(x[k] for x in A).most_common(6)))
    print("  build: " + ", ".join(f"{v or '?'} {n}" for v, n in Counter(build(x) for x in A).most_common()))


def form(a):
    print(json.dumps({k: ([12.4] if k == "cuts" else 25 if k == "seconds" else "") for k in ["ad", "account", "version_of", *NEED[1:2], *NEED[3:]]}, indent=1)); R = reals()
    for k in ("why_we_stay", "end"): print(f"{k}: " + ", ".join(v for v, _ in Counter(r[k] for r in R if r[k]).most_common()))
    print("start: " + ", ".join(starts()) + "\nvoice: " + ", ".join(VOICE) + "\ntemper: " + ", ".join(TEMPER) + "\nversion_of: only for a new opening of an ad that worked, otherwise empty\nmoment: what is happening to her today. reason: the one thing this ad says. words: everything she says\ntold: how a viewer would tell this ad to a friend, one honest sentence with what is seen and what it is about")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = p.add_subparsers(dest="do", required=True)
    s.add_parser("form").set_defaults(f=form); q = s.add_parser("suggest"); q.add_argument("--n", type=int, default=4); q.add_argument("--product", default=""); q.set_defaults(f=suggest)
    for n, g in (("check", check), ("keep", keep)): q = s.add_parser(n); q.add_argument("cards"); q.add_argument("--last", type=int, default=6, help="how many ads back the build is compared"); q.add_argument("--anyway", action="store_true"); q.set_defaults(f=g)
    q = s.add_parser("map"); q.add_argument("--product", default=""); q.set_defaults(f=show); a = p.parse_args(); r = a.f(a); sys.exit(1 if r is False else 0)
