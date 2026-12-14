"""SAVE AS: places_lookup.py   LOCATION: C:/MarvelApps/triphub/tools/places_lookup.py
Looks up the places in places_list.txt ONCE, here on the PC: where each one is, if it is marked closed, its own website and a photo we may use.
Sources: Wikipedia (page, spot, first lines), Wikidata (website, closed date), Wikimedia Commons (photo, who took it, its licence).
Writes found.json + the photos in work/ for a person to look through. The app never calls any of these: places_build.py packs the result.
Polite: 20 places per request, a pause between requests, stops on "too many requests".
RUN:  python places_lookup.py            only what isn't in found.json yet
"""
import json, os, re, sys, time, html, ssl, urllib.parse, urllib.request, urllib.error
import certifi
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
H = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(H, "work"); os.makedirs(W, exist_ok=True)
C = ssl.create_default_context(cafile=certifi.where()); UA = {"User-Agent": "TripPlacesLookup/1.0 (small one-time lookup)"}
OKLIC = re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? \d)", re.I)
def raw(u):
    for i in range(4):
        time.sleep(1.5)
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40, context=C).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            w = int(e.headers.get("Retry-After") or 60); print(f"  asked to slow down, waiting {w} s"); time.sleep(w + 5)
    raise SystemExit("Still too many requests. Run it again later; nothing is lost.")
def api(host, **q): return json.loads(raw(f"https://{host}/w/api.php?" + urllib.parse.urlencode({"format": "json", **q})))
def chunks(L, n): return [L[i:i + n] for i in range(0, len(L), n)]
def load(p, d): return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else d
F = os.path.join(H, "found.json"); found = load(F, {})
want = []
for line in open(os.path.join(H, "places_list.txt"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"): st, title = line.split("|")[:2]; want.append((st.strip(), title.strip()))
todo = [(s, t) for s, t in want if f"{s}|{t}" not in found]
print(len(want), "on the list,", len(todo), "to look up")
for part in chunks(todo, 20):
    r = api("en.wikipedia.org", action="query", redirects=1, titles="|".join(t for _, t in part), prop="coordinates|pageimages|pageprops|extracts", piprop="name", pilimit=20, colimit=20, exintro=1, explaintext=1, exlimit=20)["query"]
    to = {}
    for k in ("normalized", "redirects"):
        for x in r.get(k, []): to[x["from"]] = x["to"]
    pages = {p["title"]: p for p in r["pages"].values()}
    for s, t in part:
        n = t
        for _ in range(3): n = to.get(n, n)
        p = pages.get(n, {"missing": ""}); c = (p.get("coordinates") or [{}])[0]
        found[f"{s}|{t}"] = {"st": s, "title": p.get("title"), "missing": "missing" in p, "lat": c.get("lat"), "lon": c.get("lon"), "wd": p.get("pageprops", {}).get("wikibase_item"), "imgs": [p["pageimage"]] if p.get("pageimage") else [], "x": (p.get("extract") or "")[:700]}
new = [found[f"{s}|{t}"] for s, t in todo]
for part in chunks([f for f in new if f.get("wd")], 40):
    e = api("www.wikidata.org", action="wbgetentities", ids="|".join(f["wd"] for f in part), props="claims")["entities"]
    for f in part:
        cl = e.get(f["wd"], {}).get("claims", {}); val = lambda p: [x["mainsnak"]["datavalue"]["value"] for x in cl.get(p, []) if x["mainsnak"].get("datavalue") and x.get("rank") != "deprecated"]
        f["site"] = (val("P856") or [None])[0]; f["closed"] = [v.get("time") for v in val("P576") + val("P3999")]
        for v in val("P18")[:2]:
            v = v.replace(" ", "_")
            if v not in f["imgs"]: f["imgs"].append(v)
        if f["lat"] is None and val("P625"): f["lat"], f["lon"] = val("P625")[0]["latitude"], val("P625")[0]["longitude"]
files = sorted({i for f in new for i in f["imgs"]}); info = {}
for part in chunks(files, 40):
    q = api("commons.wikimedia.org", action="query", titles="|".join("File:" + x for x in part), prop="imageinfo", iiprop="extmetadata|url|size", iiurlwidth=960)["query"]
    for x in q["pages"].values():
        m = (x.get("imageinfo") or [None])[0]
        if not m: continue
        e = m.get("extmetadata", {}); g = lambda k: html.unescape(re.sub("<.*?>", "", e.get(k, {}).get("value", ""))).strip()
        info[x["title"][5:].replace(" ", "_")] = {"lic": g("LicenseShortName"), "licu": g("LicenseUrl"), "by": re.sub(r"\s+", " ", g("Artist"))[:80], "url": m.get("thumburl") or m.get("url"), "page": m.get("descriptionurl"), "w": m.get("width"), "h": m.get("height"), "ok": bool(OKLIC.match(g("LicenseShortName")))}
for f in new: f["imgs"] = [{"f": i, **info[i]} for i in f["imgs"] if i in info]
json.dump(found, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("looked up; getting photos")
for k, f in found.items():
    for n, i in enumerate(f["imgs"]):
        if not i["ok"] or not i.get("url"): continue
        p = os.path.join(W, re.sub(r"[^A-Za-z0-9]+", "_", k) + f"_{n}.img")
        if os.path.exists(p): i["local"] = os.path.basename(p); continue
        try: open(p, "wb").write(raw(i["url"])); i["local"] = os.path.basename(p)
        except urllib.error.HTTPError as e: print("  no photo:", k, e.code)
    json.dump(found, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done", sum(1 for f in found.values() if any(i.get("local") for i in f["imgs"])), "of", len(found), "have a photo")
