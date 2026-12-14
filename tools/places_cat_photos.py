"""
SAVE AS: places_cat_photos.py   LOCATION: C:/MarvelApps/triphub/tools/places_cat_photos.py
Fetches the free photos places_find.py read about, so a person can look at them before any goes on the map. Arkansas first, then A to Z.
Two seconds apart, and it waits as long as the site asks. Saves work/cat/<id>-<n>.img.   RUN: python -u places_cat_photos.py [ST ...]
"""
import json, os, sys
from places_lookup_lib import raw, HERE as H
from places_cat_spots import wrong
J = lambda f: json.load(open(os.path.join(H, f), encoding="utf-8")); D, P = J("cat_found.json"), J("cat_plan.json"); W = os.path.join(H, "work", "cat"); os.makedirs(W, exist_ok=True)
todo = [(p["st"] != "AR", p["st"], i, n, m) for i, p in P.items() if not wrong(p) for n, m in enumerate(D.get(i, {}).get("imgs", [])[:2]) if m.get("ok") and (m.get("w") or 0) >= 700 and (not sys.argv[1:] or p["st"] in sys.argv[1:])]
todo.sort(key=lambda t: (t[3], t[0], t[1], t[2])); got = 0                    # everybody's first photo, then the second ones
for _, st, i, n, m in todo:
    f = os.path.join(W, f"{i}-{n}.img")
    if os.path.exists(f): continue
    try: b = raw(m["url"])
    except Exception as e: print("  skipped", i, e, flush=True); continue
    open(f, "wb").write(b); got += 1
    if got % 25 == 0: print(got, "of", len(todo), st, flush=True)
print("done:", got)
