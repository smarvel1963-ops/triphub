"""SAVE AS: places_photos.py   LOCATION: C:/MarvelApps/triphub/tools/places_photos.py
For a place whose Wikipedia page has no photo we may use (or only a poor one): shows up to 8 free-licence photos from Wikimedia Commons, so a
person can pick. Writes more/<key>/N.img + more/more.json. Same polite rules as places_lookup.py.
RUN:  python places_photos.py key "search words" [key "search words" ...]"""
import json, os, re, sys, html
from places_lookup_lib import api, raw, OKLIC, HERE
M = os.path.join(HERE, "more"); F = os.path.join(M, "more.json"); os.makedirs(M, exist_ok=True)
D = json.load(open(F, encoding="utf-8")) if os.path.exists(F) else {}
A = sys.argv[1:]
for key, words in zip(A[::2], A[1::2]):
    q = api("commons.wikimedia.org", action="query", generator="search", gsrsearch=words + " filetype:bitmap", gsrnamespace=6, gsrlimit=20, prop="imageinfo|coordinates", iiprop="extmetadata|url|size", iiurlwidth=960)
    out = []
    for x in sorted(q.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99)):
        m = (x.get("imageinfo") or [None])[0]
        if not m or (m.get("width") or 0) < 700: continue
        e = m.get("extmetadata", {}); g = lambda k: html.unescape(re.sub("<.*?>", "", e.get(k, {}).get("value", ""))).strip()
        if not OKLIC.match(g("LicenseShortName")): continue
        i = {"f": x["title"][5:].replace(" ", "_"), "lic": g("LicenseShortName"), "licu": g("LicenseUrl"), "by": re.sub(r"\s+", " ", g("Artist"))[:80], "url": m.get("thumburl"), "page": m.get("descriptionurl"), "w": m["width"], "h": m["height"], "ok": True, "cam": x.get("coordinates", [{}])[0].get("lat") and [x["coordinates"][0]["lat"], x["coordinates"][0]["lon"]]}
        os.makedirs(os.path.join(M, key), exist_ok=True); p = os.path.join(M, key, f"{len(out)}.img")
        try: open(p, "wb").write(raw(i["url"]))
        except Exception as ex: print("  skipped", i["f"][:50], ex); continue
        i["local"] = f"more/{key}/{len(out)}.img"; out.append(i)
        if len(out) == 8: break
    D[key] = out; json.dump(D, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(key, len(out), flush=True)
