"""
SAVE AS: food_more_wiki.py   LOCATION: C:/MarvelApps/triphub/tools/food_more_wiki.py
One more "has it closed?" check: every pick that has a Wikipedia page, and what the page's first lines and its closing dates say. Prints only the ones that
talk about closing. Saves work/more_wiki.json.   RUN: python food_more_wiki.py
"""
import json, os, re, time, urllib.parse, urllib.request
import food_more as f, food_more_pick as p
f.NAMES["AR"] = "Arkansas"; W = os.path.join(f.H, "work"); R = f.J(os.path.join(W, "more_rep.json")); D = f.J(os.path.join(W, "more_wiki.json")); U = {"User-Agent": "TripMap/1.0 (private, light use)"}
P = json.load(open(os.path.join(f.H, "..", "places", "places.json"), encoding="utf-8"))["places"]
A = {k: (v["n"], v["t"], f.NAMES[v["st"]]) for k, v in R.items() if not v["why"]} | {"LIVE|" + r["id"]: (r["n"], r["t"], f.NAMES[r["st"]]) for r in P if r.get("eat")}; T = {}
for k, (n, t, s) in A.items():
    b = re.sub(r"^The ", "", n); T[k] = list(dict.fromkeys([n, b, n.replace("&", "and"), n + " (restaurant)", b + " (restaurant)", f"{b} ({t})", n.replace("'", "’"), re.sub(r" (Restaurant|Cafe|Café|Diner|Bakery)$", "", n)]))
need = [x for x in dict.fromkeys(y for v in T.values() for y in v) if x not in D]; print(len(need), "titles")
for i in range(0, len(need), 50):
    c = need[i:i + 50]; q = {"action": "query", "format": "json", "redirects": 1, "prop": "revisions", "rvprop": "content", "rvslots": "main", "titles": "|".join(c), "formatversion": 2}
    for tr in range(4):
        try: r = json.load(urllib.request.urlopen(urllib.request.Request("https://en.wikipedia.org/w/api.php", data=urllib.parse.urlencode(q).encode(), headers=U), timeout=60, context=f.C)); break
        except Exception as e: print("  wait", e); time.sleep(20)
    m = {x["from"]: x["to"] for x in r["query"].get("normalized", []) + r["query"].get("redirects", [])}; pg = {x["title"]: (x.get("revisions") or [{}])[0].get("slots", {}).get("main", {}).get("content", "") for x in r["query"]["pages"]}
    for x in c:
        y = x
        for _ in range(3): y = m.get(y, y)
        D[x] = pg.get(y, "")[:60000]
    time.sleep(1)
f.save(os.path.join(W, "more_wiki.json"), D); n = 0
for k, ts in T.items():
    nm, t, s = A[k]
    for x in ts:
        b = D.get(x) or ""
        if not b or not (t in b or s in b) or re.match(r"(?i)#redirect", b): continue
        n += 1; c = re.sub(r"<ref[^>]*/>|<ref.*?</ref>|\{\{[Cc]ite.*?\}\}", " ", b, flags=re.S); c = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", c); hit = []
        z = re.search(r"\|\s*(?:closed|closing-?date|current-owner|defunct)\s*=\s*([^\n|]+)", c)
        if z and z[0].split("=")[0].strip("| ").startswith(("clos", "defunct")) and z[1].strip(): hit.append("closed = " + z[1].strip()[:40])
        z = re.search(r"'''[^\n]{0,160}?\b(was|were) (?:a|an|the|one)\b[^\n]{0,90}", c)
        if z: hit.append(z[0][:170])
        for z in re.finditer(r"[^.\n]{0,110}\b(clos(?:ed|ing|ure)|shut(?:tered)?|fire|relocat\w+|moved)\b[^.\n]{0,60}\b202[3-6]\b[^.\n]{0,60}|[^.\n]{0,60}\b202[3-6]\b[^.\n]{0,60}\b(clos(?:ed|ing|ure)|shut(?:tered)?|fire|relocat\w+)\b[^.\n]{0,80}", c): hit.append("» " + z[0].strip()[:230])
        if hit: print(k, "|", x, "|", " ## ".join(hit[:4]))
        break
print(n, "have a page")
