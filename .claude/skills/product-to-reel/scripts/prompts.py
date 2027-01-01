"""Puts what was written for this advert together to the prompts for picture and video, and checks it. Free.

  A NEW ADVERT: start.py writes values.json with empty lines. Opening, moves and words are written new, out of the product. Then
  python prompts.py fill campaigns/<job>/values.json     asks made.py (was it there before?), writes FIRST_PICTURE.txt, EDIT.txt, PROMPT.md, VIDEO_JOB.json and checks them

  A VERSION of an advert that works, and only then: a ready prompt (the moves stay, "version_of" says of which advert)

  python prompts.py list                                 all prompts: what for, how long, proven or not
  python prompts.py ideas tube white --product MIRRA     ready prompts with the same kind of pack: read them to see how exact one has to be, do not fill them
  python prompts.py slots one_cheek                      what has to be filled in
  python prompts.py proven one_cheek yes "owner's words" after the owner has seen the finished video (yes or no)

Nothing is written as long as there is a STOP.
How to use them and what must stay: references/prompt_library.md"""
import json, re, subprocess, sys
import made
from pathlib import Path
HERE = Path(__file__).resolve().parent; LIB = HERE.parent / "prompts"; MODEL = json.loads((LIB / "video_model.json").read_text("utf-8"))
def common(): return json.loads((LIB / "common.json").read_text(encoding="utf-8"))
def ready(see, edit, v):
    """her picture exists already: pose, clothes and product come in one single edit of it, her face is never painted new"""
    body = re.sub(r"^Picture 1 is the frame, picture 2 the product sheet\. ?|Change nothing else:.*$", "", edit, flags=re.S).strip().replace("picture 2", "image 2"); brows = bool(re.search(r"\bbrows?\b", body, re.I))
    wear = ", ".join(x for x in (v.get("CLOTHES"), v.get("SMALL_THINGS")) if x) or v.get("WEARS", ""); jobs = ["POSE AND HANDS. " + see, "CLOTHES. She wears " + wear.rstrip(".") + "."] + (["THE PRODUCT AND ITS TRACE. " + body] if body else [])
    return ("Image 1 is the photo to edit." + (" Image 2 only shows the product." if body else "") + " The result is another moment of the same phone video as image 1.\n\nPRESERVE exactly as in image 1: her face and its shape, the form and colour of her eyes" + ("" if brows else ", brows") + ", nose, lips and teeth, her skin with its own colour, its uneven tones, its small marks and shadows, her hair, the room behind her with everything in it, how far away it is and how soft, the light, the colours and contrast of the whole photo, the softness and noise of the front camera. Do not retouch, sharpen, brighten, smooth or recolour anything.\n\nCHANGE only these things:\n\n"
        + "\n\n".join(f"{i}. {j}" for i, j in enumerate(jobs, 1)) + "\n\nEvery arm that is seen starts at its own shoulder, has its own elbow and ends in its own hand, and goes exactly where point 1 says. Two arms never end at the same hand. A forearm gets narrower towards the wrist. At most two hands, five fingers on each, the same skin colour as her face and neck. Everything new has the same light, softness and noise as the rest of image 1. No text on the picture.")
LAID = ("THE MOST IMPORTANT THING: the voice is laid over the picture. {NAME}'s lips stay shut from the first frame to the last, calm, she is busy. It is {NAME}'s own voice, recorded later in the same room, one long run of talk that goes straight on over the cuts. Nobody speaks in the picture.",
        "HOW THE VOICE SOUNDS: {VOICE_IS}. As if she tells it to a friend on the phone, whole sentences that run on, small ups and downs, no announcer voice.", "SOUND: {NAME}'s own voice, close and calm, under it her hands on her skin and the quiet room all the time. No background music, no subtitles, no captions, no text on the picture.")
def compose(v):
    """a new advert: the fixed part is only how this video model has to be spoken to (common.json), everything that one sees and hears comes from values.json"""
    C, over = common(), v.get("voice") == "laid over"; W = v.get("WOMAN_PICTURE"); shots = v.get("shots") or []; need = ["title", "hook", "NAME", "WHO", "WEARS", "ROOM", "LIGHT", "VOICE_IS", "LABEL", "PACK_IS", "first_picture", "continuity", *([] if W else ["FACE", "SKIN_LOOK", "HAIR", "WHEN", "ROOM_AND_LIGHT", "portrait"]), "CLOTHES", "SMALL_THINGS"]
    miss = [k for k in need if not str(v.get(k) or "").strip()] + [f"shots {i}: {k}" for i, s in enumerate(shots, 1) for k in ("from", "to", "what", "camera", "moves") if s.get(k) in (None, "", [])] + ([] if shots else ["shots"])
    if miss: sys.exit("Still empty: " + ", ".join(miss))
    end = float(shots[-1]["to"]); long = end + 1; tell = lambda i, s: "" if not s.get("says") else (f"{{NAME}}'s voice goes on talking over the picture, her lips stay shut: \"{s['says']}\"" if over else f"{{NAME}} {'says on camera' if i == 0 else 'goes straight on and says on camera'}{' until her last word' if i == len(shots) - 1 else ''}, her mouth clearly moving and never covered: \"{s['says']}\""); body = []
    for i, s in enumerate(shots):
        last = i == len(shots) - 1; M = [m if m.startswith("- ") else "- " + m for m in s["moves"]] + ([f"- {end:.1f} to {long:.1f} s: her last word is over. Nothing new happens, she stays as she is and looks at us calmly, lips together."] if last else [])          # the spare second (owner, 30 December 2026)
        body.append(f"SHOT {i + 1} | {float(s['from']):.1f}-{long if last else float(s['to']):.1f}s | {s['what']}\nCAMERA: {s['camera']}\n" + "\n".join(M) + "\n" + tell(i, s))
    text = "\n".join([C["TOP"], LAID[0] if over else C["TALK"].replace("from the first frame to the last", f"from the first frame until her last word at {end:.1f} s"), C["PERSON"], C["PACK"], LAID[1] if over else C["VOICE"], "HOW SHE MOVES: " + v["how_she_moves"] if v.get("how_she_moves") else C["MOVES"] + (" HER OWN WAY IN THIS VIDEO: " + v["acting"].strip() if v.get("acting") else "")]) + "\n\n" + "\n\n".join(body) + "\n\n" + "\n".join([C["LOOK"], LAID[2] if over else C["SOUND"], "CONTINUITY: the same {NAME}, clothes, hair, nails, room and light. Exactly two hands. " + v["continuity"].strip() + " The same label."])
    edit = str(v.get("edit") or "").strip(); parts = {"first": " ".join([C["FIRST_TOP"], seen(v) or "Near: her face in the upper half, about half as wide as the picture, head and shoulders, arms down, no hands.", str(v.get("portrait") or "").strip(), C["FIRST_SKIN"], C["FIRST_END"]]), "edit": "Picture 1 is the frame, picture 2 the product sheet. " + edit + " Change nothing else: the same face, skin, hair, clothes, room, light, noise and framing." if edit else "", "text": text}
    return {"length": f"{long:g}", "original": "written new", "status": "new"}, parts, "Voice: laid over, in the same take." if over else ""
def seen(v):
    """from where we see her, as start.py has dealt it. One fixed sentence here made every woman sit the same way (1 January 2027)"""
    say = next((x["say"] for x in json.loads((LIB.parent / "references/cards.json").read_text("utf-8")).get("views", []) if x["id"] == (v.get("scene") or {}).get("view")), None); return f"We see her {say}. Her arms are down, no hands." if say else ""
def load(name):
    f = LIB / f"{name}.md"
    if not f.exists(): sys.exit(f"No prompt called {name}. There are: {', '.join(p.stem for p in sorted(LIB.glob('*.md')))}")
    t = f.read_text(encoding="utf-8"); head = dict(re.findall(r"^(original|length|status|use|why|pictures|pack|texture|idea): (.*)$", t, re.M)); C = common()
    parts = {k: m[1] if (m := re.search(rf"```{k}\n(.*?)\n```", t, re.S)) else "" for k in ("first", "edit", "text")}
    extra = re.search(r"^(Voice: .*|Quiet after: .*|Cut to: .*)$", t, re.M)
    return head, {k: re.sub(r"\[\[(\w+)\]\]", lambda m: C[m[1]], x) for k, x in parts.items()}, extra[1] if extra else "", f
def job(text, seconds):
    """the order for the video service, complete but for the two links: what is not written there, the service decides (1080p costs double)"""
    s = float(seconds); lo, hi = MODEL["seconds"]
    if s != int(s): sys.exit(f"The video would be {s:g} s long, {MODEL['name']} takes whole seconds only. Let the last shot end at a whole second")
    if not lo <= s <= hi: sys.exit(f"{s:g} s, {MODEL['name']} makes {lo} to {hi} s")
    if len(text) > MODEL["prompt_max"]: sys.exit(f"the prompt has {len(text)} characters, {MODEL['name']} takes {MODEL['prompt_max']}")
    return {"endpoint_id": MODEL["endpoint_id"], "input": {"prompt": text, "reference_image_urls": ["LINK OF THE FIRST PICTURE", "LINK OF THE PRODUCT SHEET"], "duration": int(s), **MODEL["input"]}}
def slots(parts): return list(dict.fromkeys(re.findall(r"\{([A-Z_0-9]+)\}", " ".join(parts.values()))))
def fill(path, test=False):
    path = Path(path); v = json.loads(path.read_text(encoding="utf-8")); new = v["prompt"] == "new"; W = v.get("WOMAN_PICTURE"); d = path.parent
    if not new and not test and not v.get("version_of"): sys.exit(f"'{v['prompt']}' is a ready prompt: its opening and its moves were used before. A new advert is written new (start.py). For a version of an advert that works write \"version_of\": its name in made.py list")
    if new: head, parts, extra = compose(v)
    else: head, parts, extra, _ = load(v["prompt"])
    v = {**v, "LENGTH": head["length"]}; need = [s for s in slots(parts) if not (W and s in ("FACE", "WHEN", "HAIR", "SKIN_LOOK", "ROOM_AND_LIGHT"))]; missing = [s for s in need if not v.get(s)]
    if missing: sys.exit("Still empty: " + ", ".join(missing))
    if len(str(v.get("cast", "")).split()) < 6: sys.exit("Still empty: cast. What does the product need on her, does one see it at once, why she? (people.md, Cast her for the product)")
    if not test and made.check(path)[0]: sys.exit("nothing written. Change what stands behind STOP, then fill again")
    put = lambda s: re.sub(r"\{([A-Z_0-9]+)\}", lambda m: str(v[m[1]]).upper() if m[1] == "NAME" else str(v[m[1]]).rstrip(".") if m[1] in ("LIGHT", "PACK_IS", "VOICE_IS") else str(v[m[1]]), s)
    for n in ("FIRST_PICTURE.txt", "EDIT.txt"): (d / n).unlink(missing_ok=True)
    if W: (d / "EDIT.txt").write_text(put(ready(v.get("first_picture") or made.pose(v["prompt"]), parts["edit"], v)) + "\n", encoding="utf-8"); print(f"  her picture exists ({W}): no new face is made, one edit with EDIT.txt")
    else:
        (d / "FIRST_PICTURE.txt").write_text(put(parts["first"]) + "\n\nNOT: " + common()["NOT"] + (", split screen, collage, hands" if new else "") + (", " + v["not_more"].strip(" ,.") if v.get("not_more") else "") + "\n", encoding="utf-8")
        if new: (d / "EDIT.txt").write_text(put(ready(v["first_picture"], parts["edit"], v)) + "\n", encoding="utf-8"); print("  two steps: her plain photo with FIRST_PICTURE.txt (keep it, later adverts start from it), then one edit with EDIT.txt: pose, clothes" + (", product" if parts["edit"] else ", no product yet"))
        elif parts["edit"]: (d / "EDIT.txt").write_text(put(parts["edit"]) + "\n", encoding="utf-8")
    top = f"# {v.get('title', d.name)}\n\n" + ("Written new for this product. " if new else f"Built from the prompt `{v['prompt']}` (original {head['original']}, status {head['status']}), a version of {v.get('version_of', '-')}. ") + f"{head['length']} s. Look up the price of a second before you name it.\nEdited on purpose: yes\n" + (extra + "\n" if extra else "") + "".join(f"{k}: {v[k.lower()]}\n" for k in ("Cast", "Outfit", "Room", "Hook") if v.get(k.lower())) + ("\n| Cut at | On the word | Reason | Why here |\n|---|---|---|---|\n" + "".join(f"| {float(c['at']):g} s | {c['word']} | {c['reason']} | {c['why']} |\n" for c in v["cuts"]) + "\n" if v.get("cuts") else "") + "Pictures in this order: first picture" + (" with the product" if parts["edit"] else "") + ", product sheet. Nothing else.\n\n"
    order = job(put(parts["text"]), v["LENGTH"]); (d / "PROMPT.md").write_text(top + "```text\n" + put(parts["text"]) + "\n```\n", encoding="utf-8"); (d / "VIDEO_JOB.json").write_text(json.dumps(order, ensure_ascii=False, indent=1), encoding="utf-8")
    n = order["input"]["duration"]; print(f"  VIDEO_JOB.json: {MODEL['name']}, {n} s, {MODEL['input']['resolution']}, {len(order['input']['prompt'])} characters. Last known price ${n * MODEL['usd_a_second']:.2f}, without the discount ${n * MODEL['usd_a_second_without_discount']:.2f} ({MODEL['looked_up']}): ask the service with exactly this order before you name it")
    r = subprocess.run([sys.executable, str(HERE / "preflight.py"), str(d / "PROMPT.md")], capture_output=True, text=True, encoding="utf-8", errors="replace"); print((r.stdout + r.stderr).strip())
    if not test: made.sync()
    if "NOT READY" in r.stdout: print("The files are written so that you can look at them, but nothing of it may be paid for yet. Change the plan and fill again"); sys.exit(1)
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
        print("Read how exact they are: where the pack is, what each hand does, what lies on the skin, second by second. A new advert does not take over their opening, moves or words.")
    elif a[0] == "slots" and len(a) > 1: h, p, _, _ = load(a[1]); print(h["pictures"]); print("\n".join("  " + s for s in slots(p)))
    elif a[0] == "fill" and len(a) > 1: fill(a[1], "--test" in a)
    elif a[0] == "proven" and len(a) > 3:
        f = load(a[1])[3]; t = f.read_text(encoding="utf-8"); t = re.sub(r"^status: .*$", f"status: {'proven' if a[2] == 'yes' else 'failed'}", t, count=1, flags=re.M); f.write_text(t.rstrip() + f"\n\nThe owner ({a[2]}): \"{a[3]}\"\n", encoding="utf-8"); print(f.stem, "is now", "proven" if a[2] == "yes" else "failed")
    else: print(__doc__)
if __name__ == "__main__": main()
