"""What should she wear? Suggests outfits that fit the product and that we did not have lately, and remembers what was worn. Free.

  python outfit.py suggest --product face --time evening --age 48 --pack white,pink [--room olive] [--n 4]
  python outfit.py log <video name> <outfit id> "<colour>"       after the owner said yes to the picture
  python outfit.py worn                                          the last ones, and what repeats

product: face, eyes, lips, body, hands. time: morning, day, evening. pack and room: colours she should not wear.
The list of worn outfits is campaigns/wardrobe.csv in the working folder. All outfits: references/outfits.json, how to choose: references/outfits.md"""
import argparse, csv, json, random, re, sys
from datetime import date
from pathlib import Path
A = json.loads((Path(__file__).resolve().parents[1] / "references/outfits.json").read_text(encoding="utf-8")); ID = {a["id"]: a for a in A}; F = Path("campaigns/wardrobe.csv")
GROUP = lambda c: next((g for g, w in (("white", "white cream beige sand lace embroidered round"), ("black", "black"), ("grey", "grey")) if any(x in c.lower() for x in w.split())), "colour")
def worn(): return list(csv.DictReader(F.open(encoding="utf-8"))) if F.exists() else []
def suggest(a):
    W = worn(); last = [w["group"] for w in W[-4:]]; ids = [w["outfit"] for w in W[-12:]]; seen = [(w["outfit"], w["colour"]) for w in W]; cols = [x.strip().lower() for x in (a.pack + "," + a.room).split(",") if x.strip()]; plain = not any(w["pattern"] == "yes" for w in W[-3:]); tanks = sum(w["group"] == "tank top" for w in W[-6:]); rnd = random.Random(len(W) * 7 + a.again); out = []
    for o in A:
        s, why = 0, []
        if o["group"] in last or o["id"] in ids or (o["group"] == "tank top" and (tanks or a.product != "body")): continue
        if a.time not in o["times"] or not o["ages"][0] <= a.age <= o["ages"][1]: continue
        if a.product in o["products"]: s += 2
        elif a.product in ("body", "eyes", "hands"): continue
        if plain and o["pattern"]: s += 2; why.append("a pattern, the last three had none")
        n = sum(w["group"] == o["group"] for w in W); s += max(0, 2 - n); why.append("never worn yet" if not n else f"{o['group']} worn {n} times so far")
        c = [x for x in o["colours"] if not any(k in x.lower() or (k in ('white', 'cream', 'beige', 'black', 'grey') and GROUP(x) == GROUP(k)) for k in cols) and (o["id"], x) not in seen] or [None]
        if c[0] is None: continue
        if len({GROUP(w["colour"]) for w in W[-2:]}) == 1 and W: c = [x for x in c if GROUP(x) != GROUP(W[-1]["colour"])] or c
        out.append((s + rnd.random(), o, rnd.choice(c), why))
    out.sort(key=lambda t: -t[0]); got, groups = [], set()
    for t in out:
        if t[1]["group"] not in groups: got.append(t); groups.add(t[1]["group"])
    if not got: sys.exit("Nothing fits. Loosen --time or --pack")
    for i, (s, o, c, why) in enumerate(got[:a.n], 1): print(f"{i}. {o['id']}   [{c}]\n   wearing {o['words'].format(c=c)}\n   hair: {o['hair']} | small things: {o['small']} | mood: {o['mood']}\n   why: {', '.join(why)}\n   careful: {o['risk']}")
def log(a):
    if a.outfit not in ID: sys.exit("unknown outfit: " + a.outfit)
    o = ID[a.outfit]; F.parent.mkdir(parents=True, exist_ok=True); new = not F.exists()
    with F.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new: w.writerow(["date", "video", "outfit", "group", "colour", "pattern"])
        w.writerow([date.today().isoformat(), a.video, a.outfit, o["group"], a.colour, "yes" if o["pattern"] else "no"])
    show(a)
def show(a):
    from collections import Counter
    W = worn(); print(len(W), "outfits so far"); [print(f"  {w['video']:18} {w['outfit']:18} {w['group']:15} {w['colour']:22} {'pattern' if w['pattern'] == 'yes' else ''}") for w in W[-10:]]; c = Counter(w["group"] for w in W[-10:]).most_common(1)
    if c and c[0][1] > 2: print(f"REPEATS: {c[0][0]} {c[0][1]} times in the last {min(10, len(W))}. Real creators: no kind above 16%")
if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = p.add_subparsers(dest="do", required=True)
    q = s.add_parser("suggest"); q.add_argument("--product", default="face", choices=["face", "eyes", "lips", "body", "hands"]); q.add_argument("--time", default="evening", choices=["morning", "day", "evening"]); q.add_argument("--age", type=int, default=30); q.add_argument("--pack", default=""); q.add_argument("--room", default=""); q.add_argument("--n", type=int, default=4); q.add_argument("--again", type=int, default=0, help="another number gives other suggestions"); q.set_defaults(f=suggest)
    q = s.add_parser("log"); q.add_argument("video"); q.add_argument("outfit"); q.add_argument("colour"); q.set_defaults(f=log)
    q = s.add_parser("worn"); q.set_defaults(f=show); a = p.parse_args(); a.f(a)
