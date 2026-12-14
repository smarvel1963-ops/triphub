"""SAVE AS: cat_need.py   LOCATION: C:/MarvelApps/triphub/tools/cat_need.py
Which attractions still have no photo we can use.   RUN: python cat_need.py"""
import json, os
from places_cat_spots import wrong
H = os.path.dirname(os.path.abspath(__file__)); J = lambda f: json.load(open(os.path.join(H, f), encoding="utf-8")) if os.path.exists(os.path.join(H, f)) else {}
P, D, C, O = J("cat_plan.json"), J("cat_found.json"), J("cat_pick.json"), J("cat_out.json"); no, wait = [], []
for i, p in P.items():
    if i in O: continue
    n = C.get(i, 0)
    if isinstance(n, str) and ":" in n: continue
    im = D.get(i, {}).get("imgs") or []
    if wrong(p) or not isinstance(n, int) or n >= len(im) or not im[n].get("ok") or (im[n].get("w") or 0) < 700: no.append(i)
    elif not os.path.exists(f"{H}/work/cat/{i}-{n}.img"): wait.append(i)
json.dump({"no": no, "wait": wait}, open(os.path.join(H, "work", "cat_need.json"), "w"))
print(len(no), "need a search:", " ".join(no)); print(len(wait), "still downloading:", " ".join(wait[:60]))
