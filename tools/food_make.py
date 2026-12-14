"""
SAVE AS: food_make.py   LOCATION: C:/MarvelApps/triphub/tools/food_make.py
Puts Scott's restaurant list together: the words (places_food_text.py) + what was checked one by one on 12/13 (food_check.json: address, its own
website, open / closed) + the spot on the map (US Census address finder, free; OpenStreetMap for the few it can't place). Writes places_food.py.
A place that's closed for good, closed with no date, or can't be confirmed is left out and listed.   RUN: python food_make.py
"""
import csv, io, json, os, re, ssl, sys, time, urllib.parse, urllib.request, uuid
import certifi
from places_food_text import T, X
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.abspath(__file__)); C = ssl.create_default_context(cafile=certifi.where())
CK = json.load(open(os.path.join(H, "food_check.json"), encoding="utf-8")); LF = os.path.join(H, "food_ll.json"); LL = json.load(open(LF)) if os.path.exists(LF) else {}
rows, out = [], []; st = ""; i = 0
for l in T.strip().splitlines():
    if len(l) == 2: st = l; i = 0; continue
    i += 1
    if l[0] == "=": continue
    kind, name, words = l.split("|"); rows.append((f"{st}{i}", st, kind, name, None, words))
for l in X.strip().splitlines():
    k, kind, name, town, words = l.split("|"); rows.append((k, "AR", kind, name, town, words))
keep, gone = [], []
for k, st, kind, name, town, words in rows:
    c = CK.get(k) or {}
    if kind == "-": gone.append(f"{st} {name}: {words}"); continue
    if not c.get("a") or c.get("out") or words == "?": gone.append(f"{st} {name}: {c.get('out') or 'not confirmed'}"); continue
    m = re.match(r"^(.*?), ([^,]+), ([A-Z]{2}) (\d{5})$", c["a"]); assert m and m[3] == st, (k, name, c["a"])
    keep.append((k, st, kind, name, town or c.get("t") or m[2], words, c["a"], c.get("u") or None, m))
need = [r for r in keep if r[6] not in LL]
if need:
    buf = "\n".join(f'{r[0]},"{re.sub(r" (#|Ste|Unit|Pier).*", "", r[8][1].split(",")[0])}",{r[8][2]},{r[1]},{r[8][4]}' for r in need).encode(); b = uuid.uuid4().hex
    body = (f'--{b}\r\nContent-Disposition: form-data; name="addressFile"; filename="a.csv"\r\nContent-Type: text/csv\r\n\r\n').encode() + buf + (f'\r\n--{b}\r\nContent-Disposition: form-data; name="benchmark"\r\n\r\nPublic_AR_Current\r\n--{b}--\r\n').encode()
    r = urllib.request.urlopen(urllib.request.Request("https://geocoding.geo.census.gov/geocoder/locations/addressbatch", data=body, headers={"Content-Type": "multipart/form-data; boundary=" + b, "User-Agent": "TripPlacesLookup/1.0"}), timeout=300, context=C).read().decode()
    by = {x[0]: x for x in need}
    for row in csv.reader(io.StringIO(r)):
        if row[2] == "Match" and row[4][-5:] == by[row[0]][8][4]: lon, lat = row[5].split(","); LL[by[row[0]][6]] = [round(float(lat), 5), round(float(lon), 5), "census"]
    for x in need:
        if x[6] in LL: continue
        for q in (f"{x[3]}, {x[8][2]}, {x[1]}", x[6], f"{x[8][1].split(',')[0]}, {x[8][4]}", f"{x[4]}, {x[1]}"):
            time.sleep(1.2)
            try: v = json.loads(urllib.request.urlopen(urllib.request.Request("https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "json", "limit": 1, "countrycodes": "us"}), headers={"User-Agent": "TripPlacesLookup/1.0"}), timeout=30, context=C).read())
            except Exception as e: v = []; print("  ", e)
            if v: LL[x[6]] = [round(float(v[0]["lat"]), 5), round(float(v[0]["lon"]), 5), "osm: " + v[0]["display_name"][:90]]; print(f"  {x[3]} <- {q} = {v[0]['display_name'][:90]}"); break
        else: print("  NO SPOT", x[3], x[6])
    json.dump(LL, open(LF, "w"), indent=1)
ids = set()
for k, st, kind, name, town, words, a, u, m in keep:
    if a not in LL: gone.append(f"{st} {name}: no spot"); continue
    s = re.sub(r"[^a-z0-9]+", "-", name.lower().replace("é", "e").replace("ü", "u").replace("'", "")).strip("-"); pid = f"{st.lower()}-eat-{re.sub(r'^the-', '', s)}"[:60]; pid = pid if pid not in ids else pid + "-" + re.sub(r"[^a-z]", "", town.lower()); assert pid not in ids, pid; ids.add(pid)
    out.append((pid, st, kind, name, town, a, words, u, LL[a][:2]))
with open(os.path.join(H, "places_food.py"), "w", encoding="utf-8") as f:
    f.write('"""SAVE AS: places_food.py   LOCATION: C:/MarvelApps/triphub/tools/places_food.py\nMade by food_make.py (words in places_food_text.py, checks in food_check.json). Don\'t edit by hand."""\nGONE = set()\nFOOD = [\n' + "".join(repr(x) + ",\n" for x in out) + "]\n")
print(len(out), "places to eat;", len(gone), "left out:"); [print("  ", g) for g in gone]
