"""
SAVE AS: food_more_osm.py   LOCATION: C:/MarvelApps/triphub/tools/food_more_osm.py
Well-known places the big list didn't settle, taken from OpenStreetMap (work/more_osm.json): kept only with a street number, a website of its own that
answers and shows this year or last, and that street number on the website. Adds them to work/more_rep.json.   RUN: python food_more_osm.py, then food_more_write.py
"""
import json, os, re
import food_more as f, food_more_pick as p, sites_safe as z
W = os.path.join(f.H, "work"); O = f.J(os.path.join(W, "more_osm.json")); R = f.J(os.path.join(W, "more_rep.json")); S = f.J(os.path.join(W, "more_sites.json"))
OUT = {x.rsplit("|", 1)[0] for x in open(os.path.join(f.H, "more", "out.txt"), encoding="utf-8") if x.strip()}
sec = [x for x in open(os.path.join(W, "second.txt"), encoding="utf-8").read().split("\n") if x]; txt = {f"{st}|{n}|{t}": (st, k, n, t, w) for st, k, n, t, w in f.picks()}
add = 0
for k in sec:
    if k in OUT or (k in R and not R[k]["why"]) or not O.get(k) or k not in txt: continue
    o = O[k][0]; a = o["a"]; st, kd, nm, t, w = txt[k]; no, rd, zp = a.get("house_number"), a.get("road"), (a.get("postcode") or "")[:5]; u = (o.get("x") or {}).get("website") or (o.get("x") or {}).get("contact:website"); why = []
    if not (no and rd and re.fullmatch(r"\d{5}", zp)): why.append("no street number")
    if not u or not p.own([u], nm): why.append("no website")
    if a.get("ISO3166-2-lvl4") != "US-" + st: why.append("other state")
    if p.tier(nm, o["n"]) < 2: why.append("other name: " + o["n"])
    if not why:
        s = S.get(u) or f.get(u); S[u] = s; h = z.look(u); nums = set(s.get("nums", [])); mine = any(x in p.sq((h.get("title") or "") + s.get("title", "") + s.get("u", "")) for x in re.findall(r"[a-z]{4,}", f.plain(nm)))
        if s.get("s") != 200 or not mine or h.get("bad", 0) >= 2 or h.get("park"): why.append(f"website {s.get('s')} {s.get('e', '')[:40]} {h.get('title', '')[:40]}")
        elif not nums & {"2025", "2026"}: why.append("website not fresh")
        elif no.split("-")[0] not in nums: why.append("number not on its website")
        elif s.get("shut"): why.append("shut? " + s["shut"][0][:80])
    print("ADD " if not why else "    ", k, "|", no, rd, zp, "|", u, "|", "; ".join(why))
    if not why: add += 1; R[k] = {"st": st, "k": kd, "n": nm, "t": t, "w": w, "a": f"{no} {rd}, {t}, {st} {zp}", "ll": o["ll"], "u": u, "link": s["u"], "why": [], "conf": None, "src": "osm " + o["id"], "junk": False, "web": True, "num": True, "d": None}
f.save(os.path.join(W, "more_sites.json"), S); f.save(os.path.join(W, "more_rep.json"), R); print(add, "added")
for k in sec:
    if not O.get(k): print("not found:", k)
