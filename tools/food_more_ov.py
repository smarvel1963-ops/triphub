"""
SAVE AS: food_more_ov.py   LOCATION: C:/MarvelApps/triphub/tools/food_more_ov.py
Finds every picked restaurant (more/*.txt) and every one already on the map in Overture Maps' free list of places (overturemaps.org, the open
part of Meta's, Microsoft's and Foursquare's lists, licence CDLA-Permissive-2.0): open or closed, address, website, spot. Writes work/more_ov.json.
Needs the duckdb library (kept out of the PC's own Python: a small venv in the scratch folder).   RUN: <venv python> food_more_ov.py
"""
import duckdb, json, os, re, sys, time
sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); U = "s3://overturemaps-us-west-2/release/2026-11-18.0/theme=places/type=place/*"
import food_more as f
squash = lambda s: re.sub(r"^the", "", f.plain(re.sub(r"\band\b", "&", s)).replace(" and ", " ").replace(" ", ""))
rows = [(f"{st}|{n}|{t}", st, t, n) for st, k, n, t, w in f.picks()] + [(r["id"], r["st"], r["t"], r["n"]) for r in json.load(open(os.path.join(H, "..", "places", "places.json"), encoding="utf-8"))["places"] if "eat" in r]
TAIL = r"(restaurant|cafe|cafeteriaanddelicatessen|cafeteria|delicatessen|bakery|seafood|barbq|barbque|barbecue|bbq|steakhouse|diner|tavern|grill|bar|company|co|pizzeria|pizza|inn|saloon|sweetshop|brewing|brewery|drivein|lounge)+$"
def key(n): k = squash(n); s = re.sub(TAIL, "", k); return s if len(s) >= 6 else k
c = duckdb.connect(); c.execute("SET memory_limit='1500MB'; SET threads=6; SET preserve_insertion_order=false; LOAD httpfs; SET s3_region='us-west-2'")
c.execute("CREATE TABLE k(id VARCHAR, region VARCHAR, key VARCHAR)"); c.executemany("INSERT INTO k VALUES (?,?,?)", [(i, "US-" + st, key(n)) for i, st, t, n in rows]); t0 = time.time()
NORM = "regexp_replace(regexp_replace(lower(strip_accents(p.name)), '\\band\\b|&', ' ', 'g'), '[^a-z0-9]', '', 'g')"
q = f"""SELECT k.id, p.name, p.cat, p.conf, p.st, p.a, p.webs, p.lat, p.lon, p.socials, p.phones, p.src FROM (SELECT names.primary AS name, basic_category AS cat, confidence AS conf, operating_status AS st, addresses[1] AS a, websites AS webs, bbox.ymin AS lat, bbox.xmin AS lon, socials, phones,
 list_transform(sources, lambda x: x.dataset || ' ' || coalesce(x.update_time, '')) AS src FROM read_parquet('{U}') WHERE bbox.xmin BETWEEN -179 AND -66 AND bbox.ymin BETWEEN 18.5 AND 71.5 AND addresses[1].country = 'US') p JOIN k ON p.a.region = k.region AND contains({NORM}, k.key)"""
out = {}; n = 0
for r in c.execute(q).fetchall():
    out.setdefault(r[0], []).append(dict(zip(("n", "cat", "conf", "st", "a", "webs", "lat", "lon", "soc", "ph", "src"), r[1:]))); n += 1
f.save(os.path.join(H, "work", "more_ov.json"), out); print("DONE", n, "rows,", len(out), "of", len(rows), "found,", int(time.time() - t0), "s")
