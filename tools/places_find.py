"""
SAVE AS: places_find.py   LOCATION: C:/MarvelApps/triphub/tools/places_find.py
Scott's 1,250 attractions (TripHub_Attraction_Catalog.json, 12/13): finds each one's own page and its spot, so a person can check it before it
goes on the map. Same polite rules and the same sources as places_lookup.py. Writes cat_found.json:
  id -> {name, town, st, cat, title, how ("name" = the page has that very name, "search" = the best match), lat, lon, inbox, closed, site, imgs, x}
The app never calls any of this.   RUN: python -u places_find.py > find.log      (again = only what's missing)
"""
import html, json, os, re, sys
from places_lookup_lib import api, OKLIC, HERE as H
CAT = json.load(open(os.path.join(H, "TripHub_Attraction_Catalog.json"), encoding="utf-8")); L = CAT["attractions"]; NAME = {s["code"]: s["name"] for s in CAT["states"]}
src = open(os.path.join(H, "places_build.py"), encoding="utf-8").read(); BOX = {k: tuple(map(float, v.split("/"))) for k, v in (x.split("=") for x in re.search(r'in "(AL=[^"]+)"\.split', src)[1].split())}
F = os.path.join(H, "cat_found.json"); D = json.load(open(F, encoding="utf-8")) if os.path.exists(F) else {}
save = lambda: json.dump(D, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
chunks = lambda X, n: [X[i:i + n] for i in range(0, len(X), n)]
inbox = lambda st, la, lo: la is not None and BOX[st][0] <= la <= BOX[st][1] and BOX[st][2] <= lo <= BOX[st][3]
STOP = set("the a an of at in and on to for state park national historic site area museum center trail falls byway scenic recreation monument preserve lake river".split())
words = lambda s: {w for w in re.sub(r"[^a-z0-9 ]", " ", s.lower().replace("'", "")).split() if w not in STOP}
def pages(titles):
    r = api("en.wikipedia.org", action="query", redirects=1, titles="|".join(titles), prop="coordinates|pageimages|pageprops|extracts", piprop="name", pilimit=20, colimit=20, exintro=1, explaintext=1, exlimit=20)["query"]
    to = {x["from"]: x["to"] for k in ("normalized", "redirects") for x in r.get(k, [])}; pg = {p["title"]: p for p in r["pages"].values()}; o = {}
    for t in titles:
        n = t
        for _ in range(3): n = to.get(n, n)
        o[t] = pg.get(n, {"missing": ""})
    return o
def put(x, p, how):
    c = (p.get("coordinates") or [{}])[0]
    D[x["id"]] = {"name": x["name"], "town": x["city"], "st": x["state"], "cat": x["category"], "title": p.get("title"), "how": how, "lat": c.get("lat"), "lon": c.get("lon"), "wd": p.get("pageprops", {}).get("wikibase_item"), "imgs": [p["pageimage"]] if p.get("pageimage") else [], "x": (p.get("extract") or "")[:700]}
todo = [x for x in L if x["id"] not in D]; print(len(L), "on the list,", len(todo), "to find", flush=True); hard = []
for part in chunks(todo, 20):
    o = pages([x["name"] for x in part])
    for x in part:
        p = o[x["name"]]; c = (p.get("coordinates") or [{}])[0]; dis = "disambiguation" in p.get("pageprops", {})
        if "missing" not in p and not dis and (inbox(x["state"], c.get("lat"), c.get("lon")) or (c.get("lat") is None and NAME[x["state"]] in (p.get("extract") or ""))): put(x, p, "name")
        else: hard.append(x)
save(); print(len(todo) - len(hard), "by name;", len(hard), "to search", flush=True)
for n, x in enumerate(hard):
    r = api("en.wikipedia.org", action="query", list="search", srsearch=f'{x["name"]} {x["city"]} {NAME[x["state"]]}', srlimit=4, srprop="").get("query", {}).get("search", [])
    best = None
    if r:
        o = pages([s["title"] for s in r])
        for s in r:
            p = o[s["title"]]; c = (p.get("coordinates") or [{}])[0]; a, b = words(x["name"]), words(p.get("title") or "")
            if "missing" in p or not a: continue
            sc = len(a & b) / len(a | b or {1}) + (.35 if inbox(x["state"], c.get("lat"), c.get("lon")) else -.5 if c.get("lat") is not None else 0)
            if sc > .5 and (not best or sc > best[0]): best = (sc, p)
    if best: put(x, best[1], "search")
    else: D[x["id"]] = {"name": x["name"], "town": x["city"], "st": x["state"], "cat": x["category"], "title": None, "how": "none", "lat": None, "lon": None, "wd": None, "imgs": [], "x": ""}
    if n % 25 == 0: save(); print(n, "of", len(hard), flush=True)
save(); new = [f for f in D.values() if f.get("wd") and "closed" not in f]
for part in chunks(new, 40):
    e = api("www.wikidata.org", action="wbgetentities", ids="|".join(f["wd"] for f in part), props="claims")["entities"]
    for f in part:
        cl = e.get(f["wd"], {}).get("claims", {}); val = lambda p: [v["mainsnak"]["datavalue"]["value"] for v in cl.get(p, []) if v["mainsnak"].get("datavalue") and v.get("rank") != "deprecated"]
        f["site"] = (val("P856") or [None])[0]; f["closed"] = [v.get("time") for v in val("P576") + val("P3999")]
        for v in val("P18")[:2]:
            v = v.replace(" ", "_")
            if v not in f["imgs"]: f["imgs"].append(v)
        if f["lat"] is None and val("P625"): f["lat"], f["lon"] = val("P625")[0]["latitude"], val("P625")[0]["longitude"]
save(); files = sorted({i for f in D.values() for i in f["imgs"] if isinstance(i, str)}); info = {}; print(len(files), "photos to read about", flush=True)
for part in chunks(files, 40):
    q = api("commons.wikimedia.org", action="query", titles="|".join("File:" + i for i in part), prop="imageinfo", iiprop="extmetadata|url|size", iiurlwidth=960)["query"]
    for v in q["pages"].values():
        m = (v.get("imageinfo") or [None])[0]
        if not m: continue
        e = m.get("extmetadata", {}); g = lambda k: html.unescape(re.sub("<.*?>", "", e.get(k, {}).get("value", ""))).strip()
        info[v["title"][5:].replace(" ", "_")] = {"lic": g("LicenseShortName"), "licu": g("LicenseUrl"), "by": re.sub(r"\s+", " ", g("Artist"))[:80], "url": m.get("thumburl") or m.get("url"), "page": m.get("descriptionurl"), "w": m.get("width"), "h": m.get("height"), "ok": bool(OKLIC.match(g("LicenseShortName")))}
for f in D.values(): f["imgs"] = [({"f": i, **info[i]} if i in info else None) if isinstance(i, str) else i for i in f["imgs"]]; f["imgs"] = [i for i in f["imgs"] if i]; f["inbox"] = inbox(f["st"], f["lat"], f["lon"])
save(); print("done:", sum(f["inbox"] for f in D.values()), "with a spot in their state,", sum(any(i["ok"] for i in f["imgs"]) for f in D.values()), "with a free photo,", sum(not f["inbox"] for f in D.values()), "to look at by hand")
