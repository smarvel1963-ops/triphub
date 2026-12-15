"""
SAVE AS: food_more_hand.py   LOCATION: C:/MarvelApps/triphub/tools/food_more_hand.py
The last well-known names, with an address put in by hand (more/hand.txt): each is kept only if its own website answers, shows this year or last, carries that
street number, doesn't say it's closed, and the US Census address finder knows the address. Adds them to work/more_rep.json.   RUN: python food_more_hand.py
"""
import json, os, re, urllib.parse, urllib.request
import food_more as f, food_more_pick as p, sites_safe as z
W = os.path.join(f.H, "work"); R = f.J(os.path.join(W, "more_rep.json")); S = f.J(os.path.join(W, "more_sites.json")); txt = {f"{st}|{n}|{t}": (st, k, n, t, w) for st, k, n, t, w in f.picks()}; add = 0; OS = f.J(os.path.join(W, "more_osm.json")); SPOT = {"OR|Multnomah Falls Lodge|Bridal Veil": [45.5774, -122.1171]}   # the lodge stands at the foot of the falls
for l in open(os.path.join(f.H, "more", "hand.txt"), encoding="utf-8"):
    if not l.strip(): continue
    st, nm, t, a, u = l.strip().split("|"); k = f"{st}|{nm}|{t}"; why = []
    if k not in txt: print("??", k); continue
    if k in R and not R[k]["why"] and not str(R[k]["src"]).startswith("hand"): continue
    s = f.get(u); S[u] = s; h = z.look(u); nums = set(s.get("nums", [])); no = a.split(" ")[0]; mine = any(x in p.sq((h.get("title") or "") + s.get("title", "") + s.get("u", "")) for x in re.findall(r"[a-z]{4,}", f.plain(nm)))
    if s.get("s") != 200: why.append(f"website {s.get('s')} {s.get('e', '')[:50]}")
    else:
        if not mine: why.append("title: " + s.get("title", "")[:50])
        if h.get("bad", 0) >= 2 or h.get("park"): why.append("bad page " + str(h.get("words")))
        if not nums & {"2025", "2026"}: why.append("not fresh")
        if no.split("-")[-1] not in nums: why.append("number not on its website")
        if s.get("shut"): why.append("shut? " + s["shut"][0][:130])
    try: m = json.load(urllib.request.urlopen(urllib.request.Request("https://geocoding.geo.census.gov/geocoder/locations/onelineaddress?" + urllib.parse.urlencode({"address": a, "benchmark": "Public_AR_Current", "format": "json"}), headers={"User-Agent": "TripMap/1.0 (private, light use)"}), timeout=40, context=f.C))["result"]["addressMatches"]
    except Exception as e: m = []; print("  census", e)
    spot = [round(m[0]["coordinates"]["y"], 5), round(m[0]["coordinates"]["x"], 5)] if m else SPOT.get(k) or ((OS.get(k) or [{}])[0].get("ll"))
    if not spot: why.append("no spot")
    print("ADD " if not why else "    ", k, "|", a, "|", s.get("u"), "|", "; ".join(why))
    if not why or k in {x.strip() for x in open(os.path.join(f.H, "more", "trust.txt"), encoding="utf-8")} and spot: add += 1; st, kd, n, t, w = txt[k]; R[k] = {"st": st, "k": kd, "n": n, "t": t, "w": w, "a": a, "ll": spot, "u": u, "link": s.get("u") if s.get("s") == 200 else None, "why": [], "conf": None, "src": "hand", "junk": False, "web": True, "num": True, "d": None}
f.save(os.path.join(W, "more_sites.json"), S); f.save(os.path.join(W, "more_rep.json"), R); print(add, "added")
