"""SAVE AS: sites_check.py   LOCATION: C:/MarvelApps/triphub/tools/sites_check.py
Opens every website link on the map once and reads its page title, to catch old addresses that were taken over (ads, casinos, for sale). Saves work/site_titles.json.   RUN: python -u sites_check.py"""
import concurrent.futures as cf, html, json, os, re, sys, urllib.parse, urllib.request
from places_lookup_lib import HERE as H, C
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D = json.load(open(os.path.join(H, "..", "places", "places.json"), encoding="utf-8"))["places"]; F = os.path.join(H, "work", "site_titles.json"); T = json.load(open(F, encoding="utf-8")) if os.path.exists(F) else {}
U = {}
for r in D:
    if r.get("site") and not re.search(r"//[^/]*\.(gov|edu|mil)(/|$)", r["site"]): U.setdefault(r["site"], []).append(r["id"])
def get(u):
    try:
        q = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) link check"}), timeout=25, context=C); b = q.read(200000).decode("utf-8", "replace")
        t = re.search(r"<title[^>]*>(.*?)</title>", b, re.S | re.I); return [q.status, html.unescape(re.sub(r"\s+", " ", t.group(1)).strip())[:160] if t else "", bool(re.search(r"casino|slot gacor|\bslots?\b|betting|viagra|togel|judi|domain (is|may be) for sale|buy this domain|porn|escort", b, re.I)), q.geturl()]
    except Exception as e: return [getattr(e, "code", 0), str(e)[:80], False, u]
todo = [u for u in U if u not in T]; print(len(U), "addresses,", len(todo), "to open", flush=True)
with cf.ThreadPoolExecutor(10) as x:
    for k, (u, r) in enumerate(zip(todo, x.map(get, todo))): T[u] = r; (k % 100 == 99) and print(k + 1, flush=True)
json.dump(T, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
N = {r["id"]: r["n"] for r in D}; words = lambda s: set(re.findall(r"[a-z]{4,}", s.lower())) - {"state", "park", "national", "museum", "historic", "site", "center", "falls"}
for u, ids in U.items():
    s, t, junk, g = T[u]
    if junk: print("JUNK?", ids, u, "|", t)
    elif s == 200 and not words(t) & words(N[ids[0]]) and not words(u) & words(N[ids[0]]): print("look", ids[0], "|", u, "|", t)
