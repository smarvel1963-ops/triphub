"""SAVE AS: cat_pick_set.py   LOCATION: C:/MarvelApps/triphub/tools/cat_pick_set.py
Writes down which photo of an attraction to use after a person looked: "start-of-id=1" = the second one, "=no" = none, "=key:2" = more/<key>/2.   RUN: python cat_pick_set.py a=1 b=no"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); F = os.path.join(H, "cat_pick.json"); D = json.load(open(F, encoding="utf-8")) if os.path.exists(F) else {}; P = json.load(open(os.path.join(H, "cat_plan.json"), encoding="utf-8"))
for a in " ".join(sys.argv[1:]).split():
    k, v = a.split("="); hit = [i for i in P if i == k] or [i for i in P if i.startswith(k)]
    if len(hit) != 1: print("?", k, hit); continue
    D[hit[0]] = int(v) if v.isdigit() else v
json.dump(D, open(F, "w", encoding="utf-8"), indent=1); print(len(D), "noted")
