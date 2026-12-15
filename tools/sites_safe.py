"""
SAVE AS: sites_safe.py   LOCATION: C:/MarvelApps/triphub/tools/sites_safe.py
Looks at every website the Don't Miss It map links to (places/places.json) and every one about to be added (work/more_ok.json): an old address that now
belongs to a gambling page, a store selling something else, a parked or for-sale page must never be linked. Writes work/safe.json {address: {...}}.
RUN: python sites_safe.py          (12 at a time, one visit each)
"""
import concurrent.futures, html, json, os, re, sys, urllib.request
import food_more as f
H = f.H; OUT = os.path.join(H, "work", "safe.json")
BAD = re.compile(r"\b(slot|slot88|slots? online|togel|toto|gacor|situs|judi|bandar|maxwin|scatter|rtp|pragmatic|sbobet|taruhan|deposit pulsa|pkv|domino ?qq|poker online|casino online|online casino|sportsbook|viagra|cialis|escort|porn|xxx|payday loan|essay writing|replica watch)\b", re.I)
PARK = re.compile(r"domain (?:name )?(?:is|may be) for sale|buy this domain|this domain is|parked free|parkingcrew|sedoparking|hugedomains|dan\.com|is for sale|coming soon 🚀|account (?:has been )?suspended", re.I)
def look(u):
    for v in dict.fromkeys((u, u.replace("https://", "http://"))):
        try:
            q = urllib.request.urlopen(urllib.request.Request(v, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) link check", "Accept": "text/html,*/*"}), timeout=25, context=f.C)
            b = q.read(700000).decode("utf-8", "replace"); ti = re.search(r"(?is)<title[^>]*>(.*?)</title>", b); t = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", b)))
            w = [x.lower() for x in BAD.findall((ti[1] if ti else "") + " " + t)]; return {"s": q.status, "to": q.geturl(), "title": html.unescape(ti[1]).strip()[:110] if ti else "", "bad": len(w), "words": sorted(set(w))[:8], "park": bool(PARK.search(t[:4000])), "len": len(t)}
        except urllib.error.HTTPError as e: r = {"s": e.code}
        except Exception as e: r = {"s": 0, "e": str(e)[:100]}
    return r
if __name__ == "__main__":
    D = f.J(OUT); P = json.load(open(os.path.join(H, "..", "places", "places.json"), encoding="utf-8"))["places"]
    us = [r["site"] for r in P if r.get("site")] + [v["u"] for v in f.J(os.path.join(H, "work", "more_ok.json")).values() if v["u"]]; us = [u for u in dict.fromkeys(us) if u not in D]; print(len(us), "to look at", flush=True)
    with concurrent.futures.ThreadPoolExecutor(12) as ex:
        for i, (u, r) in enumerate(zip(us, ex.map(look, us)), 1):
            D[u] = r
            if i % 100 == 0: f.save(OUT, D); print(i, flush=True)
    f.save(OUT, D); print("DONE")
    for r in P:
        s = D.get(r.get("site") or "", {})
        if s.get("bad", 0) >= 2 or s.get("park"): print("LIVE", r["id"], r["site"], s.get("to"), s.get("title"), s.get("words"))
