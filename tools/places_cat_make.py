"""
SAVE AS: places_cat_make.py   LOCATION: C:/MarvelApps/triphub/tools/places_cat_make.py
Puts Scott's 1,250 attractions together: his list + our words (places_cat_text.py) + the spot and photo places_find.py found.
Checks every name is matched once. Writes cat_plan.json (id, kind, words, spot, what still needs a look).   RUN: python places_cat_make.py
"""
import json, math, os, re, sys, unicodedata
from places_cat_text import W
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.abspath(__file__)); J = lambda f, d=None: json.load(open(os.path.join(H, f), encoding="utf-8")) if os.path.exists(os.path.join(H, f)) else d
L = J("TripHub_Attraction_Catalog.json")["attractions"]; SAME = J("work/cat_same.json", {}); D = J("cat_found.json", {}); KINDS = set("park water beach cave hist museum fun odd road town drive".split())
norm = lambda s: re.sub(r"[^a-z0-9]+", " ", unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower().replace("'", "")).strip()
by = {}; [by.setdefault(x["state"], []).append(x) for x in L]; plan, bad, out = {}, [], []
for st, xs in by.items():
    if st not in W: print("no words yet:", st); continue
    left = [x for x in xs if x["id"] not in SAME]; used = set()
    rows = [l.split("|") for l in W[st].strip().splitlines()]
    for r in rows:
        if len(r) != 3: bad.append((st, r)); continue
        pre, kind, words = r; hit = [x for x in left if norm(x["name"]).startswith(norm(pre)) and x["id"] not in used]
        if len(hit) > 1: hit = [x for x in hit if norm(x["name"]) == norm(pre)] or hit[:1]         # two start the same: they come in his order
        if not hit: bad.append((st, pre, "no such name left")); continue
        x = hit[0]; used.add(x["id"])
        if kind == "-": out.append((x["id"], words)); continue
        if kind not in KINDS: bad.append((st, pre, kind)); continue
        d = D.get(x["id"], {}); plan[x["id"]] = {"st": st, "n": x["name"], "t": x["city"], "k": kind, "w": words, "ll": [d.get("lat"), d.get("lon")] if d.get("inbox") else None, "title": d.get("title"), "how": d.get("how")}
    for x in left:
        if x["id"] not in used: bad.append((st, x["name"], "has no words"))
json.dump(plan, open(os.path.join(H, "cat_plan.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(plan), "ready with words;", len(out), "left out;", len(SAME), "already on the map;", len(bad), "to fix"); [print("  ", b) for b in bad]
