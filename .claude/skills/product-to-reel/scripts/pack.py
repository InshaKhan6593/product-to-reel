"""Makes one file to give to a friend, without keys, campaigns or other people's videos.
  python pack.py [out folder]          only product-to-reel -> product-to-reel.zip
  python pack.py [out folder] --all    all three reel skills in the right folders -> reel-skills.zip, with the start page. Unzip it into the project folder, done
  python pack.py <folder> --client     a clean folder for a client, ready for a private GitHub repository: this skill, the start page, the rules, the connection to fal. Run it again after every change of the skill, a .git in it stays.
       --products "products/brand-*"  the studied products of this client go along: product.md and the sheets, with --readme FILE as their start page.
                                       What we made with them stays here: the parts 'Adverts that exist' and 'Free ideas' are left out (owner, 1 January 2027: a fresh start)
       --names names.json              swaps names of clients for the public: {"json": [[old, new], ...], "text": [...]}. Keep that file out of the folder"""
import json, re, shutil, sys, zipfile
from pathlib import Path
N = json.loads(Path(sys.argv[sys.argv.index("--names") + 1]).read_text(encoding="utf-8")) if "--names" in sys.argv else {}; A = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith("--") and sys.argv[i - 1] not in ("--names", "--products", "--readme")]; every = "--all" in sys.argv; S = Path(__file__).resolve().parents[1]; out = Path(A[0] if A else ".").resolve(); bad = []
SECRET = re.compile(r"(apify_api_[A-Za-z0-9]{10,}|sk-[A-Za-z0-9_-]{20,}|(?:TOKEN|KEY|SECRET)\s*=\s*[A-Za-z0-9_-]{16,}|signature=[A-Za-z0-9_-]{10,})")
D = [S] + ([d for n in ("direct-reel-campaign", "edit-brand-reels") if (d := S.parent / n).exists()] if every else [])
F = [(d, f) for d in D for f in sorted(d.rglob("*")) if f.is_file() and "__pycache__" not in f.parts and f.name != ".env" and f.suffix not in (".mp4", ".mov", ".pyc", ".zip")]
OURS = re.compile(r"^## (?:Adverts that exist|Free ideas)[^\n]*\n.*?(?=^## |\Z)", re.M | re.S)
for _, f in F:
    if f.suffix in (".md", ".py", ".json", ".txt", ".csv") and SECRET.search(f.read_text(encoding="utf-8-sig")): bad.append(f)
if bad: sys.exit("STOP, this looks like a key: " + ", ".join(str(b) for b in bad))
if "--client" in sys.argv:
    if not A: sys.exit("Which folder? python pack.py share/client --client")
    if out.exists() and any(out.iterdir()) and not (out / ".claude/skills/product-to-reel/SKILL.md").exists(): sys.exit(f"STOP  {out} is not empty and is no client folder")
    K = out / ".claude/skills/product-to-reel"
    if K.exists(): shutil.rmtree(K)                                       # only the skill is made new, .git and campaigns stay
    n = 0
    for d, f in F:
        r = f.relative_to(d)
        if r.parts[0] in ("client", "evals", "examples") or f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"): continue      # no picture we made goes out (owner, 29 Dec 2026)
        (K / r).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, K / r); n += 1
        if N and f.suffix in (".md", ".py", ".json", ".jsonl", ".txt"):
            x = y = f.read_text(encoding="utf-8")
            for a, b in N["json" if f.suffix in (".json", ".jsonl") else "text"]: y = y.replace(a, b)
            if y != x or b"\r" in f.read_bytes(): (K / r).write_text(y, encoding="utf-8", newline="\n")
    for a, b in (("README.md", "README.md"), ("CLAUDE.md", "CLAUDE.md"), ("mcp.json", ".mcp.json"), ("requirements.txt", "requirements.txt"), ("gitignore.txt", ".gitignore")): shutil.copy2(S / "client" / a, out / b); n += 1
    if "--products" in sys.argv:                                          # only product.md and the sheets, nothing else from these folders
        for d in sorted(Path(".").glob(sys.argv[sys.argv.index("--products") + 1])):
            for f in [d / "product.md", *sorted(d.glob("sheet*.jpg"))]: t = out / "products" / d.name / f.name; t.parent.mkdir(parents=True, exist_ok=True); n += 1; t.write_text(OURS.sub("", f.read_text(encoding="utf-8").replace("\r\n", "\n")), encoding="utf-8", newline="\n") if f.suffix == ".md" else shutil.copy2(f, t)
        if "--readme" in sys.argv: shutil.copy2(sys.argv[sys.argv.index("--readme") + 1], out / "products/README.md"); n += 1
    if not (out / "campaigns/lessons.md").exists(): (out / "campaigns").mkdir(exist_ok=True); shutil.copy2(S / "client/lessons.md", out / "campaigns/lessons.md"); n += 1
    print(out, f"{sum(x.stat().st_size for x in out.rglob('*') if x.is_file() and '.git' not in x.parts) / 1e6:.1f} MB, {n} files, no keys, no videos, no pictures but product sheets"); sys.exit()
z = out / ("reel-skills.zip" if every else "product-to-reel.zip")
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as Z:
    for d, f in F: Z.write(f, (Path(".claude/skills") if every else Path()) / d.name / f.relative_to(d))
    if every: Z.write(S / "client/README.md", "README.md")
print(z, f"{z.stat().st_size / 1e6:.1f} MB, {len(D)} skills, {len(F)} files, no keys and no videos inside")
