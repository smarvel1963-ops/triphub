"""SAVE AS: places_build.py   LOCATION: C:/MarvelApps/triphub/tools/places_build.py
Packs the Don't Miss It places for the app: places/places.json, places/p/<id>.webp (the photo) and places/t/<id>.webp (the small round one).
Order: places_lookup.py -> places_photos.py -> LOOK at the contact sheets (places_sheet.py) -> words in places_text.py -> this.
RUN:  python places_build.py          (add "sites" to ask every website again if it still answers)"""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from PIL import Image, ImageOps
from places_lookup_lib import HERE as H, C, OKLIC
from places_text import P, E
from places_text50 import P50, KINDOF
try: from places_food import FOOD, GONE                  # the restaurants (Scott's own list + the Arkansas drive-ins), checked open one by one
except ImportError: FOOD, GONE = [], set()
from places_food_more import FOOD_MORE                  # 1,384 more, about 25 or more in every state (12/15): open, right branch and spot checked; see food_more*.py
OUT = os.path.join(H, "..", "places"); [os.makedirs(os.path.join(OUT, d), exist_ok=True) for d in ("p", "t")]
SITE = {"fl-key-west": "https://www.cityofkeywest-fl.gov/", "oh-eat-skyline-chili": "https://www.skylinechili.com/", "ms-tishomingo": "https://www.mdwfp.com/parks-destinations/park/tishomingo-state-park", "ms-emerald-mound": "https://www.nps.gov/places/emerald-mound.htm", "vt-quechee": "https://www.vtstateparks.com/parks/quechee", "or-multnomah": "https://www.fs.usda.gov/r06/columbiarivergorge/recreation/multnomah-falls"}   # the page had an old address
SITE.update({"al-barber-vintage-motorsports-museum": "https://www.barbermuseum.org/", "de-zwaanendael-museum": "https://history.delaware.gov/zwaanendael-museum/", "id-sawtooth-national-recreation-area": "https://www.fs.usda.gov/r04/sawtooth", "il-shawnee-national-forest": "https://www.fs.usda.gov/r09/shawnee", "in-mccormick-s-creek-state-park": "https://www.in.gov/dnr/state-parks/parks-lakes/mccormicks-creek-state-park/", "ky-national-corvette-museum": "https://www.corvettemuseum.org/", "la-kisatchie-national-forest": "https://www.fs.usda.gov/r08/kisatchie", "la-audubon-aquarium": "https://audubonnatureinstitute.org/aquarium", "ms-de-soto-national-forest": "https://www.fs.usda.gov/r08/mississippi", "ms-buccaneer-state-park": "https://www.mdwfp.com/parks-destinations/park/buccaneer-state-park", "ne-toadstool-geologic-park": "https://www.fs.usda.gov/r02/nebraska", "nc-linville-gorge-wilderness": "https://www.fs.usda.gov/r08/northcarolina", "nd-devils-lake": "https://www.devilslakend.com/", "oh-headlands-beach-state-park": "https://ohiodnr.gov/go-and-do/plan-a-visit/find-a-property/headlands-beach-state-park", "or-oregon-dunes-national-recreation-area": "https://www.fs.usda.gov/r06/siuslaw", "pa-allegheny-national-forest": "https://www.fs.usda.gov/r09/allegheny", "sc-south-carolina-aquarium": "https://scaquarium.org/", "vt-green-mountain-national-forest": "https://www.fs.usda.gov/r09/gmfl", "wa-mount-st-helens-national-volcanic-monument": "https://www.fs.usda.gov/r06/giffordpinchot", "wa-wallace-falls-state-park": "https://parks.wa.gov/find-parks/state-parks/wallace-falls-state-park", "wi-chequamegon-nicolet-national-forest": "https://www.fs.usda.gov/r09/chequamegon-nicolet", "wy-flaming-gorge-national-recreation-area": "https://www.fs.usda.gov/r04/ashley", "ms-delta-blues": "https://www.deltabluesmuseum.org/", "az-wupatki-national-monument": "https://www.nps.gov/wupa/", "mi-motown-museum": "https://www.motownmuseum.org/"})   # Scott's attractions: newer addresses
BOX = {k: tuple(map(float, v.split("/"))) for k, v in (x.split("=") for x in "AL=30.1/35.1/-88.5/-84.8 AK=54/72/-180/-129 AZ=31.3/37.1/-114.9/-109 AR=33/36.6/-94.7/-89.6 CA=32.5/42.1/-124.5/-114.1 CO=36.9/41.1/-109.1/-102 CT=40.9/42.1/-73.8/-71.7 DE=38.4/39.9/-75.8/-75 FL=24.4/31.1/-87.7/-80 GA=30.3/35.1/-85.7/-80.8 HI=18.8/22.3/-160.3/-154.7 ID=41.9/49.1/-117.3/-111 IL=36.9/42.6/-91.6/-87 IN=37.7/41.8/-88.1/-84.7 IA=40.3/43.6/-96.7/-90.1 KS=36.9/40.1/-102.1/-94.5 KY=36.4/39.2/-89.6/-81.9 LA=28.9/33.1/-94.1/-88.8 ME=43/47.5/-71.1/-66.9 MD=37.8/39.8/-79.5/-75 MA=41.2/42.9/-73.6/-69.9 MI=41.6/48.3/-90.5/-82.1 MN=43.4/49.4/-97.3/-89.4 MS=30.1/35.1/-91.7/-88 MO=35.9/40.7/-95.8/-89 MT=44.3/49.1/-116.1/-104 NE=39.9/43.1/-104.1/-95.3 NV=35/42.1/-120.1/-114 NH=42.6/45.4/-72.6/-70.6 NJ=38.9/41.4/-75.6/-73.8 NM=31.3/37.1/-109.1/-103 NY=40.4/45.1/-79.8/-71.8 NC=33.8/36.6/-84.4/-75.4 ND=45.9/49.1/-104.1/-96.5 OH=38.4/42/-84.9/-80.5 OK=33.6/37.1/-103.1/-94.4 OR=41.9/46.3/-124.6/-116.4 PA=39.7/42.3/-80.6/-74.6 RI=41.1/42.1/-71.9/-71.1 SC=32/35.3/-83.4/-78.5 SD=42.4/46/-104.1/-96.4 TN=34.9/36.7/-90.4/-81.6 TX=25.8/36.6/-106.7/-93.5 UT=36.9/42.1/-114.1/-109 VT=42.7/45.1/-73.5/-71.4 VA=36.5/39.5/-83.7/-75.2 WA=45.5/49.1/-124.8/-116.9 WV=37.2/40.7/-82.7/-77.7 WI=42.4/47.2/-92.9/-86.7 WY=40.9/45.1/-111.1/-104".split())}
LL = {"ia-field-of-dreams": [42.4979, -91.0545], "ma-salem": [42.52374, -70.89116], "nh-kancamagus": [43.99395, -71.39615], "ri-cliff-walk": [41.46454, -71.30338], "vt-ben-jerry": [44.3527, -72.7402], "ky-bourbon-trail": [37.80925, -85.4669]}   # looked up one by one
found = json.load(open(os.path.join(H, "found.json"), encoding="utf-8")); more = json.load(open(os.path.join(H, "more", "more.json"), encoding="utf-8"))
SF = os.path.join(H, "sites.json"); sites = json.load(open(SF, encoding="utf-8")) if os.path.exists(SF) and "sites" not in sys.argv else {}
bad = []
def site(u):                                        # its own website still answers, and where it really lives now
    if u not in sites:
        time.sleep(.4); r = None
        for v in ([u.replace("http://", "https://"), u] if u.startswith("http://") else [u]):
            try:
                q = urllib.request.urlopen(urllib.request.Request(v, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) link check"}), timeout=25, context=C); r = [q.status, q.geturl()]; break
            except urllib.error.HTTPError as e: r = [e.code, v]
            except Exception as e: r = [0, f"{v} {e}"]
        sites[u] = r; json.dump(sites, open(SF, "w", encoding="utf-8"), indent=1)
    return sites[u]
def pic(pid, i, src):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB"); p = ImageOps.contain(im, (720, 560))
    p.save(os.path.join(OUT, "p", pid + ".webp"), quality=62, method=6)
    w, h = im.size; s = min(w, h); fx = {"ar-whitaker-point": .72}.get(pid, .5); x = int((w - s) * fx); y = int((h - s) * (.35 if h > w else .5))
    im.crop((x, y, x + s, y + s)).resize((120, 120), Image.LANCZOS).save(os.path.join(OUT, "t", pid + ".webp"), quality=60, method=6)
    by = re.sub(r"\s*\((assumed|talk|User talk).*?\)", "", i["by"]).strip(" .,") or "Unknown"
    return {"by": by, "lic": i["lic"], "licu": (i["licu"] or "").replace("http://", "https://"), "page": i["page"], "w": p.width, "h": p.height}
PF = os.path.join(H, "pick.json"); PICK = json.load(open(PF, encoding="utf-8")) if os.path.exists(PF) else {}      # a better photo than the first one, picked by eye
out = []; nopic = []
for pid, st, page, ph, n, t, w, u, ll in P + P50:
    f = found.get(f"{st}|{page}", {}) if page else {}; ll = ll or LL.get(pid) or [round(f["lat"], 5), round(f["lon"], 5)]; ph = PICK.get(pid, ph)
    if isinstance(ph, int): i = f["imgs"][ph] if ph < len(f.get("imgs", [])) else {}; src = os.path.join(H, "work", i.get("local") or "-")
    else: a, b = ph.split(":"); i = more[a][int(b)] if int(b) < len(more.get(a, [])) else {}; src = os.path.join(H, i.get("local") or "-")
    r = {"id": pid, "st": st, "k": KINDOF[pid], "n": n, "t": t, "w": w, "ll": ll}
    if os.path.exists(src): assert OKLIC.match(i["lic"]), (pid, i["lic"]); r["ph"] = pic(pid, i, src)
    else: nopic.append(pid)
    u = SITE.get(pid) or (u if u is not None else f.get("site"))
    if u:
        s = site(u)
        if s[0] in (200, 202, 401, 403, 405, 406, 429): r["site"] = s[1].replace("http://", "https://") if s[0] == 200 else u.replace("http://", "https://")
        if s[0] != 200: bad.append((pid, s))
    if page: r["wiki"] = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(f["title"].replace(" ", "_"), safe="()',._&")
    out.append(r)
# Scott's 1,250 attractions (12/13): his list, our words (places_cat_text.py), spots + free photos found one by one, looked at by a person
from places_cat_spots import wrong, REDO
J = lambda f, d: json.load(open(os.path.join(H, f), encoding="utf-8")) if os.path.exists(os.path.join(H, f)) else d
CF, CL, CP, CO = J("cat_found.json", {}), J("cat_ll.json", {}), J("cat_pick.json", {}), J("cat_out.json", {}); have = {r["id"] for r in out}; MOVED = {"nc-great-smoky-mountains-national-park": [35.51308, -83.3061], "tn-great-smoky-mountains-national-park": [35.68566, -83.53657], "wy-beartooth-highway": [44.96904, -109.47131], "mt-beartooth-highway": [45.1859, -109.24706], "md-muddy-creek-falls": [39.50116, -79.41735], "la-jean-lafitte-national-historical-park-and-preserve": [29.8076, -90.14176], "sd-roughlock-falls": [44.34987, -103.94303], "sd-spearfish-falls": [44.35285, -103.92985], "oh-lake-erie-coastal-ohio-trail": [41.4585, -82.7144]}   # they sat on top of another place
# his list's groups -> the app's groups (dontmiss.js DM_KINDS): road = a scenic drive there, "drive" = mostly viewpoints, "odd" = a roadside wonder
DRV = set("ak-hatcher-pass ak-turnagain-arm ak-thompson-pass co-independence-pass mi-brockway-mountain-drive mi-pierce-stocking-scenic-drive ny-whiteface-mountain-veterans-memorial-highway ny-storm-king-highway vt-mount-equinox-skyline-drive".split())
SEEN = {"ut-homestead-crater": "water", **{i: "road" for i in "co-royal-gorge-bridge-and-park id-perrine-memorial-bridge mi-mackinac-bridge nm-rio-grande-gorge-bridge".split()}, **{i: "park" for i in "ut-goblin-valley-state-park ne-toadstool-geologic-park nm-bisti-de-na-zin-wilderness pa-hickory-run-state-park wy-sinks-canyon-state-park ok-great-salt-plains-state-park nv-berlin-ichthyosaur-state-park pa-kinzua-bridge-state-park ks-mushroom-rock-state-park".split()}, **{i: "drive" for i in DRV}}
kind = lambda i, k: SEEN.get(i) or {"road": "drive", "drive": "park", "odd": "road"}.get(k, k)
RENAMED = {"or-evergreen-aviation-space-museum": "North American Aerospace Museum"}; nospot = []; only = [a for a in sys.argv[1:] if len(a) == 2]
assert not (set(SEEN) | set(MOVED) | set(RENAMED)) - set(J("cat_plan.json", {})), sorted((set(SEEN) | set(MOVED) | set(RENAMED)) - set(J("cat_plan.json", {})))
for pid, p in J("cat_plan.json", {}).items():
    if pid in CO or (only and p["st"] not in only): continue
    assert pid not in have, pid
    f = CF.get(pid, {}); off = wrong(p); ll = p["ll"] if p["ll"] and not off and pid not in REDO else (CL.get(pid) or [None])[:2]
    ll = MOVED.get(pid, ll)
    if len(ll) < 2: nospot.append(pid); continue
    r = {"id": pid, "st": p["st"], "k": kind(pid, p["k"]), "n": RENAMED.get(pid, p["n"]), "t": p["t"], "w": p["w"], "ll": [round(ll[0], 5), round(ll[1], 5)]}; n = CP.get(pid, 0)
    if isinstance(n, str) and ":" in n: a, b = n.split(":"); i = more.get(a, [])[int(b)]; fp = os.path.join(H, i["local"])
    else: i = (f.get("imgs") or [None] * 9)[n] if isinstance(n, int) and n < len(f.get("imgs") or []) else None; fp = os.path.join(H, "work", "cat", f"{pid}-{n}.img")
    if i and os.path.exists(fp) and not (off and isinstance(n, int)): assert OKLIC.match(i["lic"]), (pid, i["lic"]); r["ph"] = pic(pid, i, fp)
    else: nopic.append(pid)
    if not off:
        if f.get("title"): r["wiki"] = "https://en.wikipedia.org/wiki/" + urllib.parse.quote(f["title"].replace(" ", "_"), safe="()',._&")
        u = SITE.get(pid) or f.get("site")
        if u:
            s = site(u)
            if s[0] in (200, 202, 401, 403, 405, 406, 429): r["site"] = s[1].replace("http://", "https://") if s[0] == 200 else u.replace("http://", "https://")
            if s[0] != 200: bad.append((pid, s))
    out.append(r)
print(len(nospot), "attractions without a spot yet:", nospot)
E = [(pid, "AR", *x) for pid, *x in E if pid not in GONE] + FOOD + FOOD_MORE
for pid, st, kind, n, t, a, w, u, ll in E:
    r = {"id": pid, "st": st, "eat": kind, "n": n, "t": t, "a": a, "w": w, "ll": ll}
    u = SITE.get(pid) or u
    if u:
        s = site(u)
        if s[0] in (200, 202, 401, 403, 405, 406, 429): r["site"] = s[1].split("?")[0].replace("http://", "https://") if s[0] == 200 else u.replace("http://", "https://")
        if s[0] != 200: bad.append((pid, s))
    out.append(r)
from places_library import apply as library_apply          # 12/25 Scott's Facebook Messenger places: the videos + new places (places_library.py)
lib_v, lib_n, lib_todo = library_apply(out); print(f"library: {lib_n} new places, {lib_v} videos", *[f"\n  NEW ROW: {t}" for t in lib_todo])
for r in out:
    b = BOX[r["st"]]; assert b[0] <= r["ll"][0] <= b[1] and b[2] <= r["ll"][1] <= b[3], ("not in its state", r["id"], r["ll"])
    assert len(r["n"]) <= 60 and "<" not in json.dumps(r, ensure_ascii=False), r["id"]
keep = {r["id"] + ".webp" for r in out if "ph" in r}
for d in ("p", "t"):
    for x in os.listdir(os.path.join(OUT, d)):
        if x not in keep: os.remove(os.path.join(OUT, d, x))
json.dump({"file": "SAVE AS: places.json, LOCATION: C:/MarvelApps/triphub/places/places.json (made by tools/places_build.py)", "checked": "2026-12-15", "places": out}, open(os.path.join(OUT, "places.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
size = lambda d: sum(os.path.getsize(os.path.join(OUT, d, x)) for x in os.listdir(os.path.join(OUT, d))) // 1024
print("no photo yet:", nopic)
print(len(out), "places;", len(keep), "photos", size("p"), "KB + small", size("t"), "KB; list", os.path.getsize(os.path.join(OUT, "places.json")) // 1024, "KB")
for b in bad: print("  website:", b)
for r in out:
    if "ph" in r: print("   ", r["id"], "|", r["ph"]["by"], "|", r["ph"]["lic"]) if len(r["ph"]["by"]) > 40 or not r["ph"]["licu"] else None
