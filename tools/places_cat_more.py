"""SAVE AS: places_cat_more.py   LOCATION: C:/MarvelApps/triphub/tools/places_cat_more.py
For the attractions without a photo we can use: gets the second photo a person asked for, then looks on Wikimedia Commons (free licences only)
and saves up to 4 to look at in more/<id>/. Two seconds between asks. Continues where it stopped.   RUN: python cat_need.py; python -u places_cat_more.py [id="search words" ...]"""
import html, json, os, re, sys
from places_lookup_lib import api, raw, OKLIC, HERE as H
J = lambda f: json.load(open(os.path.join(H, f), encoding="utf-8")); P, D, N, C = J("cat_plan.json"), J("cat_found.json"), J("work/cat_need.json"), J("cat_pick.json"); M = os.path.join(H, "more"); F = os.path.join(M, "more.json"); T = J("more/more.json")
ST = dict(x.split("=") for x in "AL=Alabama;AK=Alaska;AZ=Arizona;AR=Arkansas;CA=California;CO=Colorado;CT=Connecticut;DE=Delaware;FL=Florida;GA=Georgia;HI=Hawaii;ID=Idaho;IL=Illinois;IN=Indiana;IA=Iowa;KS=Kansas;KY=Kentucky;LA=Louisiana;ME=Maine;MD=Maryland;MA=Massachusetts;MI=Michigan;MN=Minnesota;MS=Mississippi;MO=Missouri;MT=Montana;NE=Nebraska;NV=Nevada;NH=New Hampshire;NJ=New Jersey;NM=New Mexico;NY=New York;NC=North Carolina;ND=North Dakota;OH=Ohio;OK=Oklahoma;OR=Oregon;PA=Pennsylvania;RI=Rhode Island;SC=South Carolina;SD=South Dakota;TN=Tennessee;TX=Texas;UT=Utah;VT=Vermont;VA=Virginia;WA=Washington;WV=West Virginia;WI=Wisconsin;WY=Wyoming".split(";"))
BAD = re.compile(r"\b(map|logo|locator|diagram|seal|sign|plaque|marker|brochure|flag|patent|chart|portrait|1[89]\d\d|LCCN|HABS|HAER|NARA|page|book|postcard|drawing|painting|illustration|specimen|herbarium)\b", re.I)
own = dict(a.split("=", 1) for a in sys.argv[1:])
if not own:
    for i in N["wait"]:
        n = C.get(i, 0); f = os.path.join(H, "work", "cat", f"{i}-{n}.img")
        if os.path.exists(f): continue
        try: open(f, "wb").write(raw(D[i]["imgs"][n]["url"])); print("photo", i, n, flush=True)
        except Exception as e: print("  skipped", i, e, flush=True)
def look(q):
    r = api("commons.wikimedia.org", action="query", generator="search", gsrsearch=q + " filetype:bitmap", gsrnamespace=6, gsrlimit=20, prop="imageinfo|coordinates", iiprop="extmetadata|url|size", iiurlwidth=960); out = []
    for x in sorted(r.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99)):
        m = (x.get("imageinfo") or [None])[0]
        if not m or (m.get("width") or 0) < 700 or BAD.search(x["title"].replace("_", " ")): continue
        e = m.get("extmetadata", {}); g = lambda k: html.unescape(re.sub("<.*?>", "", e.get(k, {}).get("value", ""))).strip()
        if OKLIC.match(g("LicenseShortName")): out.append({"f": x["title"][5:].replace(" ", "_"), "lic": g("LicenseShortName"), "licu": g("LicenseUrl"), "by": re.sub(r"\s+", " ", g("Artist"))[:80], "url": m.get("thumburl"), "page": m.get("descriptionurl"), "w": m["width"], "h": m["height"], "ok": True, "cam": x.get("coordinates", [{}])[0].get("lat") and [x["coordinates"][0]["lat"], x["coordinates"][0]["lon"]]})
    return out
for k, i in enumerate(sorted(own or N["no"], key=lambda i: (not i.startswith("ar-"), i))):
    if i in T and not own: continue
    p = P[i]; s = ST[p["st"]]; n = re.sub(r"[&'’]", " ", p["n"]); short = re.sub(r"\b(State|National|Historic|Historical|Site|Park|Recreation|Area|Scenic|Byway|Natural|Museum|overlook|waterfront|Preserve|at .*|the|of|and)\b", " ", n); out = []
    for q in ([own[i]] if own else [f"{n} {s}", n, f"{short} {s}", f"{short} {p['t']}"]):
        for m in look(q):
            if all(m["f"] != o["f"] for o in out): out.append(m)
        if len(out) >= 4: break
    keep = []
    for m in out[:4 if not own else 8]:
        os.makedirs(os.path.join(M, i), exist_ok=True)
        try: open(os.path.join(M, i, f"{len(keep)}.img"), "wb").write(raw(m["url"]))
        except Exception as e: print("  skipped", m["f"][:50], e); continue
        m["local"] = f"more/{i}/{len(keep)}.img"; keep.append(m)
    T[i] = keep; json.dump(T, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(k, i, len(keep), flush=True)
print("done")
