"""SAVE AS: cat_far.py   LOCATION: C:/MarvelApps/triphub/tools/cat_far.py
Safety look: how far is every attraction's spot from the town it is listed under? Far ones are read by a person.   RUN: python cat_far.py [miles]"""
import json, math, os, sys
from places_lookup_lib import api, HERE as H
from places_cat_more_states import ST
from places_cat_spots import wrong, REDO
J = lambda f: json.load(open(os.path.join(H, f), encoding="utf-8")) if os.path.exists(os.path.join(H, f)) else {}
P, CL, TF = J("cat_plan.json"), J("cat_ll.json"), os.path.join(H, "work", "towns.json"); T = J("work/towns.json")
need = sorted({f"{p['t']}, {ST[p['st']]}" for p in P.values()} - set(T))
for k in range(0, len(need), 50):
    q = api("en.wikipedia.org", action="query", prop="coordinates", titles="|".join(need[k:k+50]), redirects=1, colimit=500)["query"]; to = {x["from"]: x["to"] for x in q.get("normalized", []) + q.get("redirects", [])}; at = {x["title"]: x["coordinates"][0] for x in q["pages"].values() if x.get("coordinates")}
    for n in need[k:k+50]:
        m = n
        for _ in range(3): m = to.get(m, m)
        T[n] = [at[m]["lat"], at[m]["lon"]] if m in at else None
    json.dump(T, open(TF, "w", encoding="utf-8"), indent=0)
def mi(a, b): r = math.radians; h = math.sin(r(b[0]-a[0])/2)**2 + math.cos(r(a[0]))*math.cos(r(b[0]))*math.sin(r(b[1]-a[1])/2)**2; return 7918*math.asin(math.sqrt(h))
R = []
for i, p in P.items():
    ll = p["ll"] if p["ll"] and not wrong(p) and i not in REDO else (CL.get(i) or [None])[:2]; t = T.get(f"{p['t']}, {ST[p['st']]}")
    if len(ll) == 2 and t: R.append((round(mi(ll, t)), i, p["t"], p["title"]))
lim = int(sys.argv[1]) if len(sys.argv) > 1 else 25
print(len(R), "measured;", sum(1 for x in P.values() if not T.get(f"{x['t']}, {ST[x['st']]}")), "towns unknown"); [print(*x, sep=" | ") for x in sorted(R, reverse=True) if x[0] >= lim]
