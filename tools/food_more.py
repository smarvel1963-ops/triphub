"""
SAVE AS: food_more.py   LOCATION: C:/MarvelApps/triphub/tools/food_more.py
More places to eat for every state, toward 25 each (Scott's "Top 25 Dining Guide for every state", 12/13; never a made-up rating).
The picks and our own words: more/a.txt to e.txt, one line each  kind|name|town|what it's known for  (town "-" = left out on purpose).
  python food_more.py find    each place on OpenStreetMap: is it there, its spot, address and website (one question every 1.6 s, kept in work/more_osm.json)
  python food_more.py sites   its own website: does it answer, does it say it's closed (work/more_sites.json)
"""
import concurrent.futures, html, json, math, os, re, ssl, sys, time, unicodedata, urllib.parse, urllib.request
import certifi
sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
H = os.path.dirname(os.path.abspath(__file__)); C = ssl.create_default_context(cafile=certifi.where()); UA = "TripMap/1.0 (private, light use)"
OF, SF = os.path.join(H, "work", "more_osm.json"), os.path.join(H, "work", "more_sites.json")
KINDS = {"bbq", "burger", "diner", "steak", "sea", "pizza", "mex", "sweet", "eat"}; SKIP = {"-", "skip", "closed", "check", "dup", "VT"}
NAMES = dict(x.split(":") for x in "AL:Alabama,AK:Alaska,AZ:Arizona,CA:California,CO:Colorado,CT:Connecticut,DE:Delaware,FL:Florida,GA:Georgia,HI:Hawaii,ID:Idaho,IL:Illinois,IN:Indiana,IA:Iowa,KS:Kansas,KY:Kentucky,LA:Louisiana,ME:Maine,MD:Maryland,MA:Massachusetts,MI:Michigan,MN:Minnesota,MS:Mississippi,MO:Missouri,MT:Montana,NE:Nebraska,NV:Nevada,NH:New Hampshire,NJ:New Jersey,NM:New Mexico,NY:New York,NC:North Carolina,ND:North Dakota,OH:Ohio,OK:Oklahoma,OR:Oregon,PA:Pennsylvania,RI:Rhode Island,SC:South Carolina,SD:South Dakota,TN:Tennessee,TX:Texas,UT:Utah,VT:Vermont,VA:Virginia,WA:Washington,WV:West Virginia,WI:Wisconsin,WY:Wyoming".split(","))
J = lambda f: json.load(open(f, encoding="utf-8")) if os.path.exists(f) else {}
def save(f, d): json.dump(d, open(f + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=0); os.replace(f + ".tmp", f)
def picks():
    out = []
    for x in "abcde":
        st = ""
        for l in open(os.path.join(H, "more", x + ".txt"), encoding="utf-8"):
            l = l.strip()
            if len(l) == 2: st = l; continue
            if not l: continue
            k, n, t, w = l.split("|"); assert k in KINDS, l
            if t != "-" and w not in SKIP: out.append((st, k, n, t, w))
    return out
plain = lambda s: re.sub(r"[^a-z0-9 ]+", "", unicodedata.normalize("NFKD", s.lower().replace("&", " and ").replace("-", " ")).encode("ascii", "ignore").decode())
WEAK = set("the a an and of at in on restaurant cafe bar grill co company inn house kitchen diner pub tavern bbq barbecue barbeque barbque bakery pizza pizzeria steakhouse steak eatery shop lounge drivein drive".split())
words = lambda s: [w for w in plain(s).replace("bar b q", "bbq").replace("bar b que", "bbq").replace("drive in", "drivein").split()]
def same(a, b):
    A, B = set(words(a)), set(words(b)); SA, SB = A - WEAK, B - WEAK
    if not SA or not SB: return A == B or plain(a).replace(" ", "") == plain(b).replace(" ", "")
    return SA <= SB or SB <= SA and len(SB) >= max(1, len(SA) - 1) or plain(a).replace(" ", "") in plain(b).replace(" ", "")
def ask(q):
    for n in range(4):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request("https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q, "format": "jsonv2", "limit": 6, "countrycodes": "us", "addressdetails": 1, "extratags": 1, "layer": "poi"}), headers={"User-Agent": UA}), timeout=40, context=C).read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 503): w = max(45, int(e.headers.get("Retry-After") or 60)); print("asked to slow down, waiting", w); time.sleep(w); continue
            print("  ", e, q); return []
        except Exception as e: print("  ", e); time.sleep(10)
    raise SystemExit("OpenStreetMap isn't answering, stopping here (run again to go on)")
FOODY = {"restaurant", "fast_food", "cafe", "pub", "bar", "ice_cream", "biergarten", "food_court", "nightclub", "bakery", "confectionery", "deli", "seafood", "butcher", "chocolate", "pastry", "convenience", "general", "supermarket", "farm", "cheese", "dairy", "hotel", "motel", "brewery", "marketplace", "attraction", "supper_club", "guest_house", "gift", "theatre", "wine", "winery", "museum", "pharmacy", "fuel", "pier", "events_venue", "greengrocer", "alcohol", "craft", "food", "chemist", "houseware", "camp_site", "marina", "resort", "casino"}
if __name__ == "__main__" and sys.argv[1:2] == ["find"]:
    D = J(OF); P = picks(); n = 0; t0 = time.time(); sf = os.path.join(H, "work", "second.txt")
    ONLY = set(open(sf, encoding="utf-8").read().split("\n")) if os.path.exists(sf) else None    # just the ones the first list didn't settle
    for st, k, name, town, w in P:
        key = f"{st}|{name}|{town}"
        if key in D or (ONLY and key not in ONLY): continue
        got = None
        for q in (f"{name}, {town}, {NAMES[st]}", f"{name}, {NAMES[st]}"):
            time.sleep(1.6); R = ask(q)
            R = [r for r in R if (r.get("address") or {}).get("ISO3166-2-lvl4") == "US-" + st and same(name, r.get("name") or r["display_name"].split(",")[0])]
            F = [r for r in R if r.get("type") in FOODY] or []
            if F: got = F; break
        D[key] = [{"n": r.get("name"), "ll": [round(float(r["lat"]), 5), round(float(r["lon"]), 5)], "type": r["type"], "id": r["osm_type"][0] + str(r["osm_id"]), "a": r["address"], "x": {a: b for a, b in (r.get("extratags") or {}).items() if re.match(r"website|contact:website|url|opening_hours|check_date|wikidata|phone|cuisine|start_date|disused|description|note|brand$", a)}, "q": q} for r in (got or [])]
        n += 1
        if n % 25 == 0: save(OF, D); print(f"{n} asked, {sum(1 for v in D.values() if v)} of {len(D)} found, {int(time.time() - t0)} s")
    save(OF, D); print("DONE", len(D), "found", sum(1 for v in D.values() if v))
# ---- its own website: does it answer, and does it say it's closed
SHUT = re.compile(r"(permanently clos|closed permanently|clos(?:ed|ing) (?:our|its|their) doors|(?:we|has|have|is|are) (?:now |officially |sadly )?closed (?:for good|forever|after|its|our)|we(?:'|’)?(?:re| are) closing|last day of (?:business|service)|final day of (?:business|service)|no longer (?:open|in business)|out of business|thank you for (?:the )?(?:\w+ ){1,4}(?:wonderful |great |amazing )?years|domain (?:name )?(?:is|may be) for sale|buy this domain|this domain is|parked (?:free|domain)|temporarily closed|closed (?:until further notice|for renovation|due to (?:the )?fire)|website (?:is )?(?:expired|no longer available)|account (?:has been )?suspended)", re.I)
def get(u, deep=True):
    for v in dict.fromkeys((u, u.replace("http://", "https://"), re.sub(r"^https?://(www\.)?", "https://www.", u))):
        try:
            q = urllib.request.urlopen(urllib.request.Request(v, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) link check", "Accept": "text/html,*/*"}), timeout=25, context=C)
            b = q.read(600000).decode("utf-8", "replace"); b = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", b); ti = re.search(r"(?is)<title[^>]*>(.*?)</title>", b)
            t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", b))); t0 = t
            if deep:
                for h in list(dict.fromkeys(x for x in re.findall(r'(?i)href="([^"#]+)"', b) if re.search(r"about|story|history|heritage|contact|location|visit|hours|direction", x, re.I) and not re.search(r"^(mailto|tel|javascript)|facebook|instagram|google", x, re.I)))[:4]:
                    try: t2 = html.unescape(re.sub(r"<[^>]+>", " ", urllib.request.urlopen(urllib.request.Request(urllib.parse.urljoin(q.geturl(), h), headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) link check"}), timeout=20, context=C).read(600000).decode("utf-8", "replace"))); t0 += " " + re.sub(r"\s+", " ", re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\\1>", " ", t2))
                    except Exception: pass
            return {"s": q.status, "u": q.geturl(), "nums": sorted(set(re.findall(r"\b[NSEW]?\d{1,5}\b", t0)))[:900], "since": list(dict.fromkeys(t0[max(0, m.start() - 45):m.end() + 12].strip() for m in re.finditer(r"(?i)(?:since|established|est\.?|founded|opened|began|started|born|in)\s+(?:in\s+)?(?:1[678]\d\d|19\d\d)\b", t0)))[:12], "title": html.unescape(ti[1]).strip()[:120] if ti else "", "len": len(t), "shut": [t[max(0, m.start() - 70):m.end() + 70].strip() for m in SHUT.finditer(t)][:3]}
        except urllib.error.HTTPError as e: r = {"s": e.code, "u": v}
        except Exception as e: r = {"s": 0, "u": v, "e": str(e)[:120]}
        if r["s"] in (401, 403, 405, 406, 429): return r
    return r
if __name__ == "__main__" and sys.argv[1:2] == ["sites"]:
    S = J(SF); us = []
    for v in J(os.path.join(H, "work", "more_ok.json")).values():
        if v["u"]: us.append(v["u"])
    us += [x["u"] for x in J(os.path.join(H, "work", "more_look.json")) if x["u"]]; us = [u for u in dict.fromkeys(us) if u not in S]; print(len(us), "websites to look at")
    with concurrent.futures.ThreadPoolExecutor(12) as ex:
        for i, (u, r) in enumerate(zip(us, ex.map(get, us)), 1):
            S[u] = r
            if i % 50 == 0: save(SF, S); print(i)
    save(SF, S); print("DONE", len(S), "answering", sum(1 for r in S.values() if r["s"] == 200), "say closed or for sale:", sum(1 for r in S.values() if r.get("shut")))
