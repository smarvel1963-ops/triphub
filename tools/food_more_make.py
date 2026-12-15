"""
SAVE AS: food_more_make.py   LOCATION: C:/MarvelApps/triphub/tools/food_more_make.py
Last step for the extra places to eat (more/*.txt): checks every street address against the US Census address finder (free), reads what each place's own
website said (work/more_sites.json), and writes places_food_more.py for places_build.py. What isn't sure is listed, not added.
RUN: python food_more_pick.py ; python food_more.py sites ; python food_more_make.py
"""
import csv, io, json, os, re, sys, urllib.request, uuid
import food_more as f, food_more_pick as p
H = f.H; J = f.J; OK = J(os.path.join(H, "work", "more_ok.json")); S = J(os.path.join(H, "work", "more_sites.json")); LF = os.path.join(H, "work", "more_census.json"); L = J(LF)
TRUST = set(open(os.path.join(H, "more", "trust.txt"), encoding="utf-8").read().split("\n")) if os.path.exists(os.path.join(H, "more", "trust.txt")) else set()   # looked up by hand, open
LINKOK = set("""CO|Mahogany Grille|Durango
IL|Frontera Grill|Chicago
NM|Owl Bar & Cafe|San Antonio
NC|Beasley's Chicken + Honey|Raleigh
OR|Beckie's Cafe|Prospect
WA|The Elk Public House|Spokane
WY|Miners and Stockmen's Steakhouse|Hartville
LA|Dong Phuong Bakery|New Orleans
SD|Deadwood Social Club|Deadwood""".split("\n"))     # right page, though its title uses another name
STATES = {v: k for k, v in f.NAMES.items()}
def clean(a):
    "street, City, ST zip - no unit numbers or notes"
    m = re.match(r"^(.*), ([^,]+), ([A-Z]{2}) (\d{5})?$", a.strip()); s, c, st, z = m.groups()
    s = re.sub(r"\s*(?:,|\s)\s*(?:#|Ste\b|Suite\b|Unit\b|Bldg\b|Fl\b|Level\b|Apt\b|Sect).*$", "", s).split(",")[0]; s = re.sub(r"\s*#.*$", "", s).strip(" .,"); s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\b(US|State|Rte|Route|Hwy|Highway)\b-?", lambda x: x[0], s); return s, c.strip(), st, z
if __name__ == "__main__":
    for v in OK.values(): v["s"] = clean(v["a"])
    need = [(i, v) for i, v in enumerate(OK.values()) if v["a"] not in L]
    if need:
        buf = "\n".join(f'{i},"{v["s"][0]}","{v["s"][1]}",{v["st"]},{v["s"][3] or ""}' for i, v in need).encode(); b = uuid.uuid4().hex
        body = (f'--{b}\r\nContent-Disposition: form-data; name="addressFile"; filename="a.csv"\r\nContent-Type: text/csv\r\n\r\n').encode() + buf + (f'\r\n--{b}\r\nContent-Disposition: form-data; name="benchmark"\r\n\r\nPublic_AR_Current\r\n--{b}--\r\n').encode()
        r = urllib.request.urlopen(urllib.request.Request("https://geocoding.geo.census.gov/geocoder/locations/addressbatch", data=body, headers={"Content-Type": "multipart/form-data; boundary=" + b, "User-Agent": "TripPlacesLookup/1.0"}), timeout=580, context=f.C).read().decode(); by = dict(need)
        for x in csv.reader(io.StringIO(r)):
            v = by[int(x[0])]
            if x[2] == "Match": lo, la = x[5].split(","); L[v["a"]] = [round(float(la), 5), round(float(lo), 5), x[4]]
            else: L[v["a"]] = [None, None, x[2]]
        f.save(LF, L)
    have = {(r["st"], p.sq(r["n"])) for r in json.load(open(os.path.join(H, "..", "places", "places.json"), encoding="utf-8"))["places"] if "eat" in r and "-eat-" in r["id"] and not r.get("more")}
    rep, keep = [], []; SAFE = J(os.path.join(H, "work", "safe.json")); rd = lambda n: [x.strip() for x in open(os.path.join(H, "more", n), encoding="utf-8") if x.strip()]
    OUT = {x.rsplit("|", 1)[0]: x.rsplit("|", 1)[1] for x in rd("out.txt")}; CEN = {"CA|Hog Island Oyster Co.|Marshall", "NH|Markey's Lobster Pool|Seabrook", "SD|State Game Lodge|Custer"}   # the Census spot is the right one
    WEAKW = set("restaurant cafe bakery diner grill house pizza kitchen cream drive company tavern original famous barbecue".split())
    for key, v in OK.items():
        R = p.rank(v["n"], v["t"], p.O.get(key, []), p.FIX.get(key, {}).get("at"), p.FIX.get(key, {}).get("near")); src = R[0][5]["src"] if R else []; meta = any(x.startswith("meta") for x in src)
        s = S.get(v["u"] or "", {}); z = SAFE.get(v["u"] or "", {}); c = L.get(v["a"]) or [None]; d = p.km(v["ll"], c) if c[0] else None; num = v["s"][0].split(" ")[0]; nums = set(s.get("nums", []))
        words = [w for w in re.findall(r"[a-z]{4,}", f.plain(v["n"])) if w not in WEAKW] or [p.sq(v["n"])[:6]]; mine = any(w in p.sq((z.get("title") or "") + " " + s.get("title", "")) or w in p.sq(s.get("u", "")) for w in words)
        junk = (z.get("bad", 0) >= 2 and not set(z.get("words", [])) <= {"slot", "xxx", "toto", "scatter"}) or z.get("park") or (s.get("s") == 200 and not mine and key not in LINKOK)
        up = s.get("s") in (401, 403, 405, 406, 429) or (s.get("s") == 200 and not junk); fresh = up and bool(nums & {"2025", "2026"}); shut = s.get("shut") and not junk and key not in TRUST
        sure = (v["conf"] or 0) >= .9 and (meta or fresh)
        v.update(web=up, num=num in nums and up, d=d, why=[], src=src[0] if src else "")
        if shut: v["why"].append("site: " + s["shut"][0][:120])
        if not sure and key not in TRUST: v["why"].append("not sure it's open")
        if d is not None and d > 1.5 and key not in TRUST: v["why"].append(f"census {d:.1f} km")
        if d is None and not v["num"] and not (meta and (v["conf"] or 0) >= .95) and key not in TRUST: v["why"].append("address not confirmed")
        if key in OUT: v["why"] = ["left out: " + OUT[key]]
        if (v["st"], p.sq(v["n"])) in have: v["why"] = ["already on the map"]
        if key in CEN: v["ll"] = c[:2]
        v["link"] = None if not up else (s["u"] if s.get("s") == 200 and p.sq(s["u"]).count("http") == 1 else v["u"]); v["junk"] = bool(junk); rep.append((key, v))
        if not v["why"]: keep.append((key, v))
    f.save(os.path.join(H, "work", "more_rep.json"), dict(rep)); import collections
    print(len(keep), "ready of", len(rep), "|", sum(1 for k, v in keep if v["link"]), "with a link |", sum(1 for k, v in rep if v["junk"]), "taken-over addresses not linked"); n = collections.Counter(v["st"] for k, v in keep); print({s: n[s] + sum(1 for h in have if h[0] == s) for s in sorted(n)})
    for k, v in rep:
        if v["why"]: print(k, "#", "; ".join(v["why"]), "#", v["a"], "#", v["u"], "#", v["conf"] and round(v["conf"], 2), v["src"][:22])
        elif v["junk"]: print("NO LINK", k, v["u"], "->", s and S.get(v["u"], {}).get("u"), S.get(v["u"], {}).get("title", "")[:60])
