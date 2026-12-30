"""Which category and which kind of product is this, and which reels help with it? Used by reels.py.

The tree stands in references/categories.json: area > category > kind, each kind with its place, its job and the names people use for it.
The categories are the ones real shops use (seven lists, looked up on 30 December 2026). Nothing about products stands in this program.
Every line in reels.jsonl and running_ads.jsonl has `products`, one entry for each product in it:
  kind, category, where, job, also   the same as in the tree          out   how it comes out of the pack     on    what it is put on with
  move   what the hands do           see   what one can see"""
import difflib, json, re
from collections import Counter
from pathlib import Path

REF = Path(__file__).resolve().parent.parent / "references"; ADS, TREE = REF / "running_ads.jsonl", REF / "categories.json"
FIELDS = ("where", "job", "out", "on", "move", "see", "also")
NOT_USED = {"only shown", "only named", "only points", "unknown"}                                          # such an entry teaches no move of the hands
SAME = (("make up", "makeup"), ("under eye", "undereye"), ("eye brow", "brow"), ("eyebrow", "brow"), ("eye lash", "lash"), ("eyelash", "lash"), ("eye liner", "eyeliner"), ("eye shadow", "eyeshadow"), ("lipgloss", "lip gloss"), ("lipbalm", "lip balm"), ("facewash", "face wash"),
        ("undereye", "under eye"), ("facial", "face"), ("moisturiz", "moisturis"), ("color", "colour"), ("anti aging", "anti ageing"), ("fiber", "fibre"), ("sun screen", "sunscreen"))         # spelling only
SMALL = {"a", "an", "and", "the", "for", "with", "of", "my", "our", "new", "your", "to", "in", "on", "it", "this", "that", "best", "ml", "g"}


# ---------- words

def one(w):
    """patches -> patch, lashes -> lash, brows -> brow. A word of three letters stays."""
    for end, new in (("shes", "sh"), ("ches", "ch"), ("sses", "ss"), ("xes", "x"), ("ies", "y")):
        if w.endswith(end) and len(w) > len(end) + 1: return w[:-len(end)] + new
    return w[:-1] if len(w) > 3 and w.endswith("s") and not w.endswith(("ss", "us", "is")) else w


def words(text):
    t = " " + re.sub(r"[^a-z0-9]+", " ", str(text).lower().replace("\u2019", "")) + " "; t = re.sub(r"(?<=[a-z])(?=\d)|(?<=\d)(?=[a-z])", " ", t)          # SPF50 -> spf 50
    for a, b in SAME: t = t.replace(a, b)
    return [one(w) for w in t.split() if w not in SMALL and not w.isdigit()]


# ---------- the tree and the lines

def ads(): return [json.loads(l) for l in ADS.read_text(encoding="utf-8").splitlines() if l.strip()] if ADS.exists() else []
def tree(): return json.loads(TREE.read_text(encoding="utf-8"))
def page(category):
    """Which page of the skill tells what to show for this category. The headings there are the categories."""
    return next((f"{f}, \"{category}\"" for f in ("kinds.md", "kinds_makeup_body.md") if (REF / f).exists() and f"\n## {category}\n" in (REF / f).read_text(encoding="utf-8")), "")
def used(p): return bool(p["move"]) and not set(p["move"]) <= NOT_USED
def about(r): return len({p["kind"] for p in r["products"]}) <= 3                                            # up to three kinds: the reel is about them. More: a whole make-up or routine, each one is there for a second or two


def save_tree(t):
    rows = ",\n".join("  " + json.dumps(c, ensure_ascii=False).replace('"kinds": [', '"kinds": [\n    ').replace('}, {"kind"', '},\n    {"kind"') for c in t["categories"])
    TREE.write_text(json.dumps({k: v for k, v in t.items() if k != "categories"}, ensure_ascii=False)[:-1] + ',\n "categories": [\n' + rows + "\n]}\n", encoding="utf-8", newline="\n")


def book(lines=()):
    """Every kind of the tree with its category, place, job and names, and what the lines show about its pack and tools."""
    K = {}
    for c in tree()["categories"]:
        for k in c["kinds"]: K[k["kind"]] = {"category": c["category"], "area": c["area"], "where": k["where"], "job": k["job"], "also": k["also"], "names": {tuple(words(n)) for n in (k["kind"], *k["also"])}, "out": Counter(), "on": Counter(), "places": set(k["where"])}
    for r in lines:
        for p in r["products"]:
            if p["kind"] in K: K[p["kind"]]["out"].update(p["out"]); K[p["kind"]]["on"].update(p["on"]); K[p["kind"]]["places"] |= set(p["where"])
    return K


# ---------- from a name to a kind

def places(K):
    """The words that name a place, learned from the names: 'brow' stands in the names of most kinds for the eyebrows and hardly anywhere else. 'stick' stands everywhere, so it is no place."""
    size, seen = Counter(), {}
    for k in K.values():
        w = k["where"][0]; size[w] += 1
        for t in {t for n in k["names"] for t in n}: seen.setdefault(t, Counter())[w] += 1
    return {t: w for t, c in seen.items() for w, n in c.most_common(1) if t in words(w) and t != "whole" or n >= 2 and n / size[w] >= .5 and n / sum(c.values()) > .5}


def understand(text, K):
    """-> kinds, where, by (how we know it), read (words read as another word), left (words nobody knows), rest (words we know from other kinds)."""
    P = places(K); know = {}; [know.setdefault(t, set()).add(k) for k, v in K.items() for n in v["names"] for t in n]
    first = _understand(words(text), K, P, know)
    if first["by"] not in ("nothing", "too many"): return first
    near = {w: difflib.get_close_matches(w, know, 1, .82) for w in words(text) if w not in know and len(w) > 2}; read = {w: n[0] for w, n in near.items() if n and n[0][0] == w[0]}      # only now a wrong spelling is tried
    again = _understand([read.get(w, w) for w in words(text)], K, P, know) if read else first
    return again | {"read": read} if again["by"] not in ("nothing", "too many") else first


def _understand(W, K, P, know):
    s = {w for w in W if w in know}; left = [w for w in W if w not in know]; at = {t for t in s if t in P}; here = {P[t] for t in at}
    out = {"kinds": [], "where": sorted(here), "by": "nothing", "read": {}, "left": left, "rest": []}
    N = [(k, n) for k, v in K.items() for n in v["names"] if not here or here & v["places"] or at <= set(n)]                                 # 'face razor' is a name of its own, also when it is for the brows
    full = [(len(n), k, n) for k, n in N if set(n) <= s]
    if full: best = max(x[0] for x in full); hit = [x for x in full if x[0] == best]; out["by"] = "name" if best > 1 or len(W) == 1 else f"only the word '{hit[0][2][0]}'"          # a whole name stands in the text: the longest one wins
    else:
        both = [(len(set(n) & s), -len(n), k, n) for k, n in N if set(n) & s - at]; best = max((x[:2] for x in both), default=(0, 0)); hit = [(x[0], x[2], x[3]) for x in both if x[0] == best[0] and (best[0] > 1 or x[1] == best[1])]
        if best[0] > 1 or hit and len(s) == 1 and not left: out["by"] = "part of a name"                                                       # "lash growth", "glycolic acid solution"
        else: hit = []; out["by"] = "place" if here else "nothing"
    if hit:
        out["kinds"] = sorted({k for _, k, _ in hit}); out["where"] = sorted({w for k in out["kinds"] for w in (here & K[k]["places"] or {K[k]["where"][0]})})
        if len(out["where"]) > 2: return out | {"by": "too many"}
        out["rest"] = [w for w in W if w in know and not any(w in n for _, _, n in hit)]
    return out


WEAK = {"mask", "scrub", "peel", "pad", "booster", "essence", "corrector", "contour", "gloss", "concentrate", "emulsion", "cushion", "base", "stick", "polish", "fragrance", "tweezer", "acetone", "conditioner", "highlighter", "powder", "cream", "aha", "bha"}     # alone in a long text they may mean something else


def scan(text, K):
    """All kinds that are named in a longer text, for example the words of a reel or the title of a video. The longest name wins. -> Counter of kinds, sure ones first."""
    W, N = words(text), {}
    for k, v in K.items():
        for n in v["names"]:
            N.setdefault(n, []).append(k)
            if len(n) > 1: N.setdefault((one("".join(n)),), []).append(k)              # hashtags are written in one word: #pimplepatch
    size, i, sure, weak = max(map(len, N)), 0, Counter(), Counter()
    while i < len(W):
        for n in range(min(size, len(W) - i), 0, -1):
            if (t := tuple(W[i:i + n])) in N:
                (weak if n == 1 and t[0] in WEAK else sure).update(N[t][:1]); i += n; break
        else: i += 1
    return sure, Counter({k: n for k, n in weak.items() if k not in sure})


# ---------- from a kind to the reels

def pick(lines, test, like=None, pack=()):
    """The reels with a product that passes, and only these products. First the ones where it is really used and the reel is about it. `like`: what the hands of the product we look for do, the most similar first. `pack`: how it comes out ('stick'), if the name says it."""
    out = [(r, [p for p in r["products"] if test(p)]) for r in lines]; out = [(r, P) for r, P in out if P]
    near = lambda P: max(sum((2 if f == "job" else 1) * (x in like[f]) for f in like for x in p[f]) for p in P) if like else 0
    return sorted(out, key=lambda x: (-any(used(p) for p in x[1]), -about(x[0]), -any(o in pack for p in x[1] for o in p["out"]), -near(x[1]), -((x[0].get("reaction") or {}).get("likes_per_100_plays") or -1), -(x[0].get("days") or 0)))


def profile(lines, names, K):
    """What the hands do with these kinds, the words that are common for them."""
    P = [p for r in lines for p in r["products"] if p["kind"] in names]; skip = {"unknown", "nothing", "not put on"} | NOT_USED
    return {f: {x for x, n in Counter(x for p in P for x in p[f]).items() if x not in skip and n >= max(1, len(P) / 4)} for f in ("out", "on", "move", "see")} | {"job": {j for k in names for j in K[k]["job"]}}


def show(P):
    """The products of one reel, only what fits."""
    return [f"  {p['kind']:14}  comes out: {', '.join(p['out'])}  |  goes on with: {', '.join(p['on'])}  |  move: {', '.join(p['move'])}  |  we see: {', '.join(p['see'])}" for p in P]


def counts(lines, running):
    """kind -> [reels about it, in passing, only shown, running ads]"""
    C = {}
    for L, ad in ((lines, 0), (running, 1)):
        for r in L:
            if r.get("same_ad_as"): continue
            for k in {p["kind"] for p in r["products"]}:
                on = any(used(p) for p in r["products"] if p["kind"] == k); C.setdefault(k, [0, 0, 0, 0])[3 if ad else 2 if not on else 0 if about(r) else 1] += 1
    return C


def table(lines, running, short=False):
    """The whole tree with what we have in it."""
    C, area = counts(lines, running), None; print(f"{'':32}{'about it':>9}{'in passing':>12}{'only shown':>12}{'running ads':>13}")
    for c in tree()["categories"]:
        N = {k["kind"] for k in c["kinds"]}; R = lambda t: sum(any(p["kind"] in N and used(p) for p in r["products"]) and about(r) == t for r in lines); no = [k["kind"] for k in c["kinds"] if not any(C.get(k["kind"], [0]))]; S = sum(any(p["kind"] in N for p in r["products"]) and not any(p["kind"] in N and used(p) for p in r["products"]) for r in lines); A = sum(any(p["kind"] in N for p in r["products"]) for r in running if not r.get("same_ad_as"))
        if c["area"] != area: area = c["area"]; print(f"\n{area.upper()}")
        print(f"{c['category']:32}{R(True):9}{R(False):12}{S:12}{A:13}   " + ("NOTHING YET" if not any((R(True), R(False), S, A)) else "too thin, only a hint" if R(True) < 5 else ""))
        if short: continue
        for k in c["kinds"]:
            if (n := C.get(k["kind"])): print(f"    {k['kind']:28}{n[0]:9}{n[1]:12}{n[2]:12}{n[3]:13}")
        if no: print(f"    no reel yet: {', '.join(no)}")


# ---------- is a line right?

def fill(p, K):
    """What the tree knows about a kind does not have to be written by hand."""
    k = K.get(p.get("kind"))
    return p if not k else {"kind": p["kind"], "category": k["category"], **{f: p.get(f) or k[f] for f in ("where", "job")}, **{f: p.get(f) or [] for f in ("out", "on", "move", "see")}, "also": k["also"]}


def product_faults(r, K, known=()):
    """What is wrong with `products` of one line, and what is only worth a second look."""
    stop, look = [], []; P = r.get("products")
    if not isinstance(P, list): return ["products: missing"], []
    if not P: return [], ["products: none. Really nothing on her skin and nothing in her hands?"]
    have = {f: {x for q in known for p in q["products"] for x in p[f]} | ({x for k in K.values() for x in k[f]} if f in ("where", "job") else set()) for f in FIELDS}
    for p in P:
        name = p.get("kind")
        if not name: stop.append("products: an entry without a kind"); continue
        if name != "unknown" and name not in K: stop.append(f"'{name}' is not in the tree. Is it another name for a kind we have (reels.py find \"{name}\")? Or a new kind: reels.py newkind \"{name}\" --category ... --where ... --job ... --also \"...\""); continue
        if set(p) != {"kind", "category", *FIELDS}: stop.append(f"{name}: fields must be kind, category, {', '.join(FIELDS)}"); continue
        stop += [f"{name}: {f} is empty. Look again, or write unknown" for f in FIELDS[:-1] if not p[f]] + [f"{name}: {f} must be a list of short words" for f in FIELDS if not isinstance(p[f], list) or any(not isinstance(x, str) or len(x) > 40 for x in p[f])]
        if name != "unknown" and (p["category"] != K[name]["category"] or p["also"] != K[name]["also"]): stop.append(f"{name}: category or names are not the ones in the tree. Run reels.py check --repair")
        if ("not put on" in p["on"]) != bool(set(p["move"]) & {"only shown", "only named"}) and not {"back of the hand"} & set(p["on"]): stop.append(f"{name}: 'not put on' goes with 'only shown' or 'only named', and the other way round")
        look += [f"{name}: {f} '{x}' is a new word. So far: {', '.join(sorted(have[f]))}" for f in FIELDS[:-1] if known for x in p[f] if x not in have[f]]
    return stop, look
