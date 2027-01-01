"""Run an Apify actor with a hard cost cap and save its rows.   python apify.py <actor> <input.json> <out.json> <max_usd>"""
import sys as _s; _s.argv[1:2] in (["--help"], ["-h"]) and (_s.stdout.reconfigure(encoding="utf-8"), print(__doc__), _s.exit())
import json, os, sys, time, urllib.error, urllib.request
from pathlib import Path
def token():
    """Your own key: APIFY_TOKEN in the environment, or a line APIFY_TOKEN=... in .env of the working folder. Never printed."""
    if os.environ.get("APIFY_TOKEN"): return os.environ["APIFY_TOKEN"]
    for d in [Path.cwd(), *Path.cwd().parents]:
        if (d / ".env").exists():
            for l in (d / ".env").read_text(encoding="utf-8").splitlines():
                if l.startswith("APIFY_TOKEN=") and l.split("=", 1)[1].strip(): return l.split("=", 1)[1].strip()
    sys.exit("No Apify key. Put APIFY_TOKEN=your_key into a file called .env in this folder (apify.com, Settings, API)")
TOKEN = token()

def call(url, body=None):
    req = urllib.request.Request("https://api.apify.com/v2/" + url, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(e.read().decode()[:600])

actor, infile, outfile, cap = sys.argv[1:5]
run = call(f"acts/{actor.replace('/', '~')}/runs?maxTotalChargeUsd={cap}&timeout=1500", json.loads(Path(infile).read_text(encoding="utf-8")))["data"]
while run["status"] in ("READY", "RUNNING"):
    time.sleep(6)
    run = call(f"actor-runs/{run['id']}")["data"]
rows = call(f"datasets/{run['defaultDatasetId']}/items?clean=true&format=json")
Path(outfile).write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
print(run["status"], len(rows), "rows, $", round(run.get("usageTotalUsd") or 0, 3), "|", run.get("statusMessage"))
