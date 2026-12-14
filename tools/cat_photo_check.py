"""SAVE AS: cat_photo_check.py   LOCATION: C:/MarvelApps/triphub/tools/cat_photo_check.py
Is each chosen photo really of THIS place? Asks the photo site for each photo's own description, groups and map spot, 50 at a time,
and lists the ones that don't say the right state and have no spot nearby, so a person can look again.   RUN: python -u cat_photo_check.py"""
import json, math, os, re, sys, time, urllib.parse, urllib.request
from places_lookup_lib import HERE as H, C
from places_cat_spots import wrong, REDO
from places_cat_more_states import *
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
J = lambda f: json.load(open(os.path.join(H, f), encoding="utf-8"))
P, CF, CL, CP, more = J("cat_plan.json"), J("cat_found.json"), J("cat_ll.json"), J("cat_pick.json"), J("more/more.json")
NAMES = "AL Alabama,AK Alaska,AZ Arizona,AR Arkansas,CA California,CO Colorado,CT Connecticut,DE Delaware,FL Florida,GA Georgia,HI Hawaii,ID Idaho,IL Illinois,IN Indiana,IA Iowa,KS Kansas,KY Kentucky,LA Louisiana,ME Maine,MD Maryland,MA Massachusetts,MI Michigan,MN Minnesota,MS Mississippi,MO Missouri,MT Montana,NE Nebraska,NV Nevada,NH New Hampshire,NJ New Jersey,NM New Mexico,NY New York,NC North Carolina,ND North Dakota,OH Ohio,OK Oklahoma,OR Oregon,PA Pennsylvania,RI Rhode Island,SC South Carolina,SD South Dakota,TN Tennessee,TX Texas,UT Utah,VT Vermont,VA Virginia,WA Washington,WV West Virginia,WI Wisconsin,WY Wyoming"
ST = dict(x.split(" ", 1) for x in NAMES.split(","))
MF = os.path.join(H, "work", "cat_meta.json"); M = json.load(open(MF, encoding="utf-8")) if os.path.exists(MF) else {}
pick = {}
for pid, p in P.items():
    off = wrong(p); n = CP.get(pid, 0)
    if isinstance(n, str) and ":" in n: a, b = n.split(":"); i = more.get(a, [])[int(b)]; fp = os.path.join(H, i["local"])
    else: i = (CF.get(pid, {}).get("imgs") or [None] * 9)[n] if isinstance(n, int) and n < len(CF.get(pid, {}).get("imgs") or []) else None; fp = os.path.join(H, "work", "cat", f"{pid}-{n}.img"); i = None if off else i
    if i and os.path.exists(fp): pick[pid] = i["f"].replace("_", " ")
need = sorted({f for f in pick.values() if f not in M})
for k in range(0, len(need), 50):
    b = need[k:k + 50]
    d = urllib.parse.urlencode({"action": "query", "format": "json", "formatversion": 2, "prop": "imageinfo|categories|coordinates", "cllimit": "max", "colimit": "max", "iiprop": "extmetadata", "iiextmetadatafilter": "ImageDescription|ObjectName|GPSLatitude|GPSLongitude|Categories", "titles": "|".join("File:" + f for f in b)}).encode()
    for t in range(5):
        try: r = json.load(urllib.request.urlopen(urllib.request.Request("https://commons.wikimedia.org/w/api.php", d, {"User-Agent": "TripMap/1.0 (private, light use)"}), timeout=60, context=C)); break
        except Exception as e: print("wait", e); time.sleep(60 * (t + 1))
    for p in r["query"]["pages"]:
        m = (p.get("imageinfo") or [{}])[0].get("extmetadata", {}); v = lambda x: re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", str(m.get(x, {}).get("value", ""))))
        c = (p.get("coordinates") or [{}])[0]
        M[p["title"][5:]] = {"d": v("ImageDescription")[:900], "o": v("ObjectName"), "c": v("Categories")[:900], "g": [c["lat"], c["lon"]] if c else ([float(v("GPSLatitude")), float(v("GPSLongitude"))] if re.match(r"-?\d", v("GPSLatitude")) else None)}
    json.dump(M, open(MF, "w", encoding="utf-8"), ensure_ascii=False); print(k, len(M), flush=True); time.sleep(4)
def mi(a, b): return 69 * math.hypot(a[0] - b[0], (a[1] - b[1]) * math.cos(math.radians(a[0])))
bad = []; weak = []
for pid, f in pick.items():
    p = P[pid]; m = M.get(f)
    if not m: bad.append((pid, f, "no facts")); continue
    txt = " ".join([f, m["d"], m["c"], m["o"]]); has = [s for s, n in ST.items() if re.search(r"(?<!West )\b" + n + r"\b", txt)]
    ll = p["ll"] if p["ll"] and not wrong(p) and pid not in REDO else (CL.get(pid) or [None])[:2]
    far = mi(m["g"], ll) if m["g"] and ll[0] else None
    if far is not None and far <= 40: continue
    if p["st"] in has and (far is None or far < 120): continue
    (bad if [s for s in has if s != p["st"]] or far else weak).append((pid, p["t"], f[:80], m["d"][:150], f"{far:.0f} miles" if far else "", " ".join(has)))
print(len(pick), "photos checked;", len(bad), "say another place;", len(weak), "don't say where")
for x in bad: print("XX", *x, sep=" | ")
for x in weak: print("??", *x, sep=" | ")
