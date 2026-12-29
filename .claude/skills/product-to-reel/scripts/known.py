"""Do we know this product already? Looks into products/<name>/ of the working folder, so that nothing is studied or paid for twice. Free.
  python known.py                                     all products that are studied, with their adverts and free ideas
  python known.py "https://shop.com/products/..."     or a name: is it known, what is ready, what is left to do
  python known.py --sheet picture.jpg                 a product sheet from the client: is it good enough for the video?
One folder for each product: product.md (first lines: # name, Studied: 2026-12-29, Kind: ..., Link: ...) and sheet.jpg"""
import re, sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote
OLD = 60; DULL = {"the", "and", "for", "with", "products", "product", "https", "http", "www", "com", "collections", "all", "shop", "serum", "cream", "skincare", "beauty", "advert", "new", "ml"}
def words(t): return {w for w in re.findall(r"[a-z0-9]+", unquote(t).lower()) if len(w) > 2 and w not in DULL}
def slug(u): return unquote(re.sub(r"[?#].*", "", u)).rstrip("/").split("/")[-1].lower()
def read(f):
    t = f.read_text(encoding="utf-8"); g = lambda k: (re.search(rf"^{k}: *(.+)$", t, re.M) or ["", ""])[1].strip(); part = lambda h: (re.search(rf"^## {h}[^\n]*\n(.*?)(?=^## |\Z)", t, re.M | re.S) or ["", ""])[1]
    ideas = [re.sub(r"\*", "", l.split("|")[1]).strip() for l in part("Free ideas").splitlines() if l.startswith("|") and not re.match(r"\| *(Idea|---)", l)]
    try: age = (date.today() - date.fromisoformat(g("Studied"))).days
    except ValueError: age = None
    return dict(dir=f.parent, name=t.splitlines()[0].lstrip("# ").strip(), age=age, kind=g("Kind"), link=g("Link"), ideas=ideas, sheets=sorted(p.name for p in f.parent.glob("sheet*.*")), ready=(re.search(r"^Ready prompts?[^:]*: *(.+)$", t, re.M) or ["", "none noted"])[1])
def sheet(f):
    import cv2, numpy as np
    im = cv2.imdecode(np.fromfile(str(f), np.uint8), cv2.IMREAD_COLOR)
    if im is None: return [f"STOP  {f} is no picture that can be read"]
    h, w = im.shape[:2]; e = np.concatenate([im[:12].reshape(-1, 3), im[-12:].reshape(-1, 3), im[:, :12].reshape(-1, 3), im[:, -12:].reshape(-1, 3)]).astype(int); plain = float(e.std(0).mean()); out = [f"{Path(f).name}: {w} x {h}"]
    if max(w, h) < 1000: out.append("STOP  too small, small letters will be wrong in the video. 1500 pixels or more on the long side")
    if plain > 34: out.append("LOOK  the background is not plain, the video may take it along. Cut the pack out: sheet.py")
    return out + ["LOOK yourself: the pack shut from the front? The open pack with what is inside? The tool she uses? Everything in one scale? Every letter sharp? No hands, no people, no other products?"]
def main():
    sys.stdout.reconfigure(encoding="utf-8"); a = sys.argv[1:]
    if a[:1] == ["--sheet"] and len(a) > 1: r = sheet(a[1]); print("\n".join(r)); sys.exit(any(x.startswith("STOP") for x in r))
    A = [read(f) for f in sorted(Path("products").glob("*/product.md"))] if Path("products").exists() else []
    W = words(" ".join(a)); M = [words(p["name"]) | words(p["dir"].name) for p in A]
    if not a or (len(A) > 1 and W and all(sum(w in m for m in M) > len(A) / 2 for w in W)):      # nothing asked, or only the brand
        for p in A: print(f"{p['name']}\n    {p['dir'].as_posix()}   studied {p['age']} days ago   sheet: {', '.join(p['sheets']) or 'missing'}   free ideas: {len(p['ideas'])}")
        print(f"{len(A)} products are studied." if A else "No product is studied yet. The first one gets products/<name>/product.md and sheet.jpg."); return
    q = " ".join(a); qs = slug(q) if "/" in q else ""; Q = words(qs or q); best = []; mine = [words(p["name"]) | words(p["dir"].name) | words(slug(p["link"])) for p in A]
    brand = {w for w in Q if len(A) > 1 and sum(w in m for m in mine) > len(A) / 2}; Q = Q - brand or Q      # the brand stands on all its products: "[brand] brow pomade" is not the brow clay
    for p, own in zip(A, mine):
        same = bool(qs) and qs == slug(p["link"]); n = len(Q & own) / max(1, len(Q)); best.append((2 if same else n, p))
    best.sort(key=lambda b: -b[0])
    if best and best[0][0] >= .6:
        s, p = best[0]; print(f"KNOWN  {p['name']}\n  folder       {p['dir'].as_posix()}/product.md, read it before anything else\n  sheet        {', '.join(p['sheets']) + ', use it as it is, make no new one' if p['sheets'] else 'missing: make it once and save it there as sheet.jpg'}\n  study        {p['age']} days old. " + ("No new study needed" if p["age"] is not None and p["age"] <= OLD else "Older than two months: look only what has changed (pack, formula, page, new adverts), then write the new date") + f"\n  free ideas   {', '.join(p['ideas']) or 'none left, make new ones'}\n  ready prompts {p['ready']}\n  still to do  open the shop page for a minute: same pack, same facts? Then idea, woman, script, price")
        if s < 2: print("  LOOK         found by its name and not by the link. Is it really this product?")
    else:
        near = [p for p in A if words(p["kind"]) & Q]; print("NEW  not studied yet. Study it once (references/research.md), then save products/<name>/product.md and sheet.jpg in the form of the others, so that the next advert starts there.")
        if near: print("  the same kind is studied already, read what buyers and adverts of this kind say: " + ", ".join(p["dir"].as_posix() for p in near))
if __name__ == "__main__": main()
