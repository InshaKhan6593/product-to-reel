"""Light, background, clothes and hair of real reels, in one form. Finds real settings, suggests one we did not have lately, remembers what we used. Free.

  python setting.py find lamp                         every real setting with these words
  python setting.py suggest --when evening [--n 3]    different kinds of light that our last pictures did not have, each as a whole, as it was seen
  python setting.py log "<video or woman>" L17        after the owner said yes to the picture
  python setting.py used                              the last ones

Data: references/settings.jsonl, seen by eye in real reels. Memory: campaigns/settings.csv in the working folder. How to use it: references/rooms.md, "The light first"."""
import argparse, csv, json, random, sys
from collections import Counter
from datetime import date
from pathlib import Path

R = [json.loads(l) for l in (Path(__file__).resolve().parents[1] / "references/settings.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]; ID = {r["id"]: r for r in R}; F = Path("campaigns/settings.csv")
# how to say the light to Krea 3 (26 December 2026). Her face is normally bright in every one of them, only the room changes
SAY = {"dark room": "A soft white light comes from the front, the lamp itself is not in the picture. Her face and hands are normally bright, the room behind her is almost dark, we can just make out {b}.",
       "warm lamp": "Warm lamp light in the room, walls and ceiling a quiet yellow brown, not orange. The same light reaches her face from one side, her face is normally bright, the other cheek a little darker. Behind her: {b}.",
       "low sun": "Low sun comes through a window that we do not see. It throws bright patches with hard edges on the darker wall behind her, one stripe of sun lies across her cheek and shoulder, the rest of her face is in soft shade and clearly visible. Behind her: {b}.",
       "coloured light": "A soft white light from the front makes her face normally bright. Behind her a small colour lamp, itself out of the picture, throws a round glow on the wall that gets darker towards the edges. Behind her: {b}.",
       "lit things behind her": "A soft white light from the front makes her face normally bright. The room is dimmer, and behind her something has its own light: {b}.",
       "ceiling light": "Plain ceiling light mixed with some daylight, nothing special. Behind her: {b}.", "window behind her": "Daylight comes from a big window behind her and fills the room, her face is still normally bright. Behind her: {b}.",
       "car": "Light from the front, the car around her is darker. Behind her: {b}.", "plane": "White cabin light. Behind her: {b}.", "shop": "Cold white strip light from above. Behind her: {b}."}


def used(): return list(csv.DictReader(F.open(encoding="utf-8", newline=""))) if F.exists() else []


def show(r): print(f"\n{r['id']}  {r['kind']}  |  {r['when']}\n  light     {r['light']}\n  room      {r['room']}   (measured: her face {r['measured']['face']}, the room {r['measured']['room']} of 100)\n  behind    {r['behind_her']}\n  clothes   {r['clothes']}\n  hair      {r['hair']}\n  hands     {r['hands']}\n  special   {r['special']}")


def find(a):
    L = [r for r in R if all(w.lower() in json.dumps(r).lower() for w in a.words)]; print(len(L), "real settings"); [show(r) for r in L[:a.n]]
    if not L: print("Kinds of light:", ", ".join(Counter(r["kind"] for r in R)))


def suggest(a):
    U = used(); last = [u["kind"] for u in U[-3:]]; ids = {u["id"] for u in U}; ok = {"evening": ("evening", "night"), "night": ("night", "evening"), "morning": ("morning", "day"), "day": ("day", "morning")}[a.when]; L = [r for r in R if r["when"] in ok and r["kind"] not in last and r["id"] not in ids]; random.shuffle(L); got, kinds = [], set()
    for r in L:
        if r["kind"] not in kinds: got.append(r); kinds.add(r["kind"])
    if not got: sys.exit("Nothing left for this time of day. Try another --when")
    for r in got[:a.n]: show(r); print("  SAY       " + SAY[r["kind"]].format(b=r["behind_her"]))
    print("\nTake light and room from one line, and clothes, hair or hands from another, so that no creator is copied. Then her own new face (people.md).")


def log(a):
    if a.id not in ID: sys.exit("unknown setting: " + a.id)
    F.parent.mkdir(parents=True, exist_ok=True); new = not F.exists()
    with F.open("a", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        if new: w.writerow(["date", "video", "id", "kind"])
        w.writerow([date.today().isoformat(), a.video, a.id, ID[a.id]["kind"]])
    show_used(a)


def show_used(a): U = used(); print(len(U), "settings used"); [print(f"  {u['date']}  {u['video']:28} {u['id']}  {u['kind']}") for u in U[-10:]]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = p.add_subparsers(dest="do", required=True)
    q = s.add_parser("find"); q.add_argument("words", nargs="*"); q.add_argument("--n", type=int, default=6); q.set_defaults(f=find)
    q = s.add_parser("suggest"); q.add_argument("--when", default="evening", choices=["morning", "day", "evening", "night"]); q.add_argument("--n", type=int, default=3); q.set_defaults(f=suggest)
    q = s.add_parser("log"); q.add_argument("video"); q.add_argument("id"); q.set_defaults(f=log); s.add_parser("used").set_defaults(f=show_used); a = p.parse_args(); a.f(a)
