"""The library of ready prompts, each one rebuilt from a real reel. Swap the woman, the product and the words, the moves stay. Free.

  python prompts.py list                                 all prompts: what for, how long, proven or not
  python prompts.py ideas tube white --product MIRRA     one product in, all ideas that fit it out, and which ones it had already
  python prompts.py slots one_cheek                      what has to be filled in
  python prompts.py fill campaigns/<job>/values.json     writes FIRST_PICTURE.txt, EDIT.txt and PROMPT.md next to it and checks them
  python prompts.py proven one_cheek yes "owner's words" after the owner has seen the finished video (yes or no)

values.json: {"prompt": "one_cheek", "NAME": "Nora", ...}. For a new variation copy the file, change what should be new, fill again.
How to use them and what must stay: references/prompt_library.md"""
import json, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; LIB = HERE.parent / "prompts"
def common(): return json.loads((LIB / "common.json").read_text(encoding="utf-8"))
def load(name):
    f = LIB / f"{name}.md"
    if not f.exists(): sys.exit(f"No prompt called {name}. There are: {', '.join(p.stem for p in sorted(LIB.glob('*.md')))}")
    t = f.read_text(encoding="utf-8"); head = dict(re.findall(r"^(original|length|status|use|why|pictures|pack|texture|idea): (.*)$", t, re.M)); C = common()
    part = lambda k: re.sub(r"\[\[(\w+)\]\]", lambda m: C[m[1]], m[1]) if (m := re.search(rf"```{k}\n(.*?)\n```", t, re.S)) else ""
    extra = re.search(r"^(Voice: .*|Quiet after: .*|Cut to: .*)$", t, re.M)
    return head, {k: part(k) for k in ("first", "edit", "text")}, extra[1] if extra else "", f
def slots(parts): return list(dict.fromkeys(re.findall(r"\{([A-Z_0-9]+)\}", " ".join(parts.values()))))
def spare(t, need):
    """The owner's rule, 30 December 2026: made one second longer than words and hands need, 24 s becomes 25 s. Late hands use up that second and not her last sentence. The edit cuts it off."""
    end = need + 1; head = [m for m in re.finditer(r"^SHOT \d+ \| [\d.]+-([\d.]+)s", t, re.M)][-1]; a, b = head.span(1); t = t[:a] + f"{end:.1f}" + t[b:]
    last = [m for m in re.finditer(r"^- [\d.]+ to [\d.]+ s: .*$", t, re.M)][-1]; t = t[:last.end()] + f"\n- {need:.1f} to {end:.1f} s: {common()['SPARE']}" + t[last.end():]
    t = re.sub(r"until the last frame(?=[^\n]*: \")", f"until {need:.1f} s", t); return t.replace("talking all the time from the first frame to the last,", f"talking all the time from the first frame until {need:.1f} s,")
def fill(path):
    path = Path(path); v = json.loads(path.read_text(encoding="utf-8")); head, parts, extra, _ = load(v["prompt"]); need_s = int(head["length"]); v = {"LENGTH": need_s + 1, **v}
    if need_s + 1 > 30: sys.exit(f"{need_s} s and one spare second are more than the 30 s the video model can do. Take something out")
    need = slots(parts); missing = [s for s in need if not v.get(s)]; unknown = [k for k in v if k.isupper() and k not in need]
    if missing: sys.exit("Still empty: " + ", ".join(missing))
    if len(str(v.get("cast", "")).split()) < 6: sys.exit("Still empty: cast. What does the product need on her, does she need it, does a phone see it at once? (people.md, Cast her for the product)")
    if unknown: print("  LOOK  not used by this prompt:", ", ".join(unknown))
    put = lambda s: re.sub(r"\{([A-Z_0-9]+)\}", lambda m: str(v[m[1]]).upper() if m[1] == "NAME" else str(v[m[1]]), s); d = path.parent
    (d / "FIRST_PICTURE.txt").write_text(put(parts["first"]) + "\n\nNOT: " + common()["NOT"] + "\n", encoding="utf-8")
    if parts["edit"]: (d / "EDIT.txt").write_text(put(parts["edit"]) + "\n", encoding="utf-8")
    top = f"# {v.get('title', d.name)}\n\nBuilt from the prompt `{v['prompt']}` (original {head['original']}, status {head['status']}). {need_s} s and one spare second at the end: make it with {need_s + 1} s, ${(need_s + 1) * .04:.2f} at $0.04 a second.\nEdited on purpose: yes\n" + (extra + "\n" if extra else "") + "".join(f"{k}: {v[k.lower()]}\n" for k in ("Cast", "Outfit", "Room", "Hook") if v.get(k.lower())) + "Pictures in this order: first picture with the product, product sheet. Nothing else.\n\n"
    (d / "PROMPT.md").write_text(top + "```text\n" + spare(put(parts["text"]), need_s) + "\n```\n", encoding="utf-8")
    r = subprocess.run([sys.executable, str(HERE / "preflight.py"), str(d / "PROMPT.md")], capture_output=True, text=True, encoding="utf-8", errors="replace"); print((r.stdout + r.stderr).strip())
def main():
    sys.stdout.reconfigure(encoding="utf-8"); a = sys.argv[1:] or ["help"]
    if a[0] == "list":
        for f in sorted(p for p in LIB.glob("*.md")): h = load(f.stem)[0]; print(f"{f.stem:15} {h['length']:>2} s  {h['status']:7} from {h['original']}: {h['why']}\n{'':15} for {h['use']}")
    elif a[0] == "ideas" and len(a) > 1:
        name = a[a.index("--product") + 1] if "--product" in a else ""; want = {x.lower() for x in a[1:] if not x.startswith("--") and x != name}; had = []
        for f in sorted(Path("campaigns").glob("**/values.json")) if name else []:
            v = json.loads(f.read_text(encoding="utf-8")); had += [(v["prompt"], v.get("title", f.parent.name))] if name.lower() in v.get("LABEL", "").lower() else []
        R = []
        for f in sorted(LIB.glob("*.md")): h = load(f.stem)[0]; n = len(want & set((h.get("pack", "") + " " + h.get("texture", "")).split())); R.append((-n, f.stem, h))
        for n, s, h in sorted(R, key=lambda r: r[:2]):
            if n: print(f"{s:15} {-n} of {len(want)} fit, {h['status'].split(',')[0]:7} {h.get('idea', '')}" + "".join(f"\n{'':15} ALREADY MADE: {t}" for q, t in had if q == s))
        print("Take ideas with a different reason, another woman, room and temper for each. Only other words is no new idea (variations.md).")
    elif a[0] == "slots" and len(a) > 1: h, p, _, _ = load(a[1]); print(h["pictures"]); print("\n".join("  " + s for s in slots(p)))
    elif a[0] == "fill" and len(a) > 1: fill(a[1])
    elif a[0] == "proven" and len(a) > 3:
        f = load(a[1])[3]; t = f.read_text(encoding="utf-8"); t = re.sub(r"^status: .*$", f"status: {'proven' if a[2] == 'yes' else 'failed'}", t, count=1, flags=re.M); f.write_text(t.rstrip() + f"\n\nThe owner ({a[2]}): \"{a[3]}\"\n", encoding="utf-8"); print(f.stem, "is now", "proven" if a[2] == "yes" else "failed")
    else: print(__doc__)
if __name__ == "__main__": main()
