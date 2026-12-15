"""
SAVE AS: food_more_pick.py   LOCATION: C:/MarvelApps/triphub/tools/food_more_pick.py
Matches each pick (more/*.txt) with its line in work/more_ov.json. Keeps it only when the list says open, in the right town, with a street address.
Prints what needs a person's eye; more/fix.json holds what was settled by hand ({"AL|name|town": {"a":…, "ll":…, "u":…, "t":…} or {"out": "why"}}).
RUN: python food_more_pick.py            -> work/more_ok.json (kept) + the list of what's left to look at
"""
import json, math, os, re, sys
import food_more as f
H = f.H; O = f.J(os.path.join(H, "work", "more_ov.json")); FIX = f.J(os.path.join(H, "more", "fix.json"))
for L in open(os.path.join(H, "more", "at.txt"), encoding="utf-8"):
    if L.count("|") == 3: key, at = L.strip().rsplit("|", 1); FIX.setdefault(key, {})["at"] = at    # more/at.txt = which branch
FOOD = re.compile(r"restaurant|food|cafe|coffee|bar|pub|bakery|diner|ice_cream|dessert|deli|sandwich|pizza|burger|steak|seafood|brew|hotel|inn|lodg|candy|grocery|market|dairy|donut|doughnut|chocolat|winery|farm|eat|lounge|tavern|barbecue|butcher|smokehouse|gastropub|venue|entertain|museum|attraction|resort|casino|pharmacy|store|shop", re.I)
km = lambda a, b: math.hypot((a[0] - b[0]) * 111, (a[1] - b[1]) * 111 * math.cos(math.radians(a[0])))
TAIL = r"(restaurants?|ristorante|cafe|cafeteria|delicatessen|deli|bakery|seafood|barbq|barbque|barbeque|barbecue|bbq|steakhouse|steaks|diner|tavern|grille|grill|bar|company|co|pizzeria|pizza|inn|saloon|brewing|brewery|drivein|lounge|lodge|kitchen|house|original|inc|llc|icecream|burgers|hamburgers)+$"
sq = lambda x: re.sub(r"^(the|original|ye)+", "", f.plain(re.sub(r"(?i)\band\b|&", " ", x)).replace(" ", ""))
def tier(a, b, town=""):
    b = re.sub(r"\s+[-|(@].*$|,.*$|\(.*$", "", b) or b
    a, b = sq(a), sq(b); t = sq(town)
    if b.endswith(t) and len(b) > len(t) + 3: b = b[:-len(t)] if not a.endswith(t) else b
    if a == b: return 3
    c, d = re.sub(TAIL, "", a), re.sub(TAIL, "", b)
    if len(c) > 3 and c == d: return 2
    return 1 if min(len(a), len(b)) > 4 and (a.startswith(b) or b.startswith(a) or (len(c) > 6 and c in b)) else 0
def rank(name, town, L, at=None, nt=None):
    out = []
    for r in L:
        a = r["a"] or {}
        if not f.same(name, r["n"]): continue
        loc = f.plain(a.get("locality") or ""); t = f.plain(town); near = bool(loc == t or t in loc or (loc and loc in t))
        if f.plain(town) == "new york city": near = loc in ("new york", "brooklyn", "queens", "bronx", "staten island", "manhattan") or loc.endswith("new york")
        near = near or bool(nt) and (loc or "none") == f.plain(nt)
        exact = f.plain(name).replace(" ", "") == f.plain(r["n"]).replace(" ", "")
        out.append((near, bool(at) and (a.get("freeform") or "").lower().startswith(at.lower()), r["st"] == "open", tier(name, r["n"], town), exact + (r["conf"] or 0) * 2 + bool(r["webs"]) * .5 + bool(re.match(r"\d", a.get("freeform") or "")) * .5 + bool(FOOD.search(r["cat"] or "")) * .5, r))
    return sorted(out, key=lambda x: x[:5], reverse=True)
NOT = r"facebook|instagram|fb\.me|doordash|grubhub|ubereats|opentable|resy\.com|tripadvisor|yelp|goldbelly|groupon|eventseeker|cityseekr|hub\.biz|order\.online|toasttab|menufy|slicelife|clover|square\.site|olo\.com|chownow|msn\.com|linktr|google|mapquest|allmenus|singleplatform|foursquare|wikipedia|seamless|postmates|exploretock|3guysfrom|restaurantji|zmenu|yellowpages|business\.site|roadfood|twitter|tiktok|youtube|roadtrippers|bit\.ly"
for L in open(os.path.join(H, "more", "near.txt"), encoding="utf-8"):
    if L.count("|") == 3: key, at = L.strip().rsplit("|", 1); FIX.setdefault(key, {})["near"] = at    # more/near.txt = the town the list files it under
for L in open(os.path.join(H, "more", "site.txt"), encoding="utf-8"):
    if L.count("|") == 3: key, at = L.strip().rsplit("|", 1); FIX.setdefault(key, {})["u"] = at       # more/site.txt = a better address for its own website
KIND = set(open(os.path.join(H, "more", "kind.txt"), encoding="utf-8").read().split("\n"))            # more/kind.txt = filed as a hotel or such, but it is the place meant
def own(webs, n):
    "The place's own website: never a delivery, booking, review or social page."
    c = [w if "//" in w else "http://" + w for w in (webs or []) if not re.search(NOT, w, re.I)]
    return re.sub(r"[?#].*$", "", c[0]).strip() if c else None
if __name__ == "__main__":
    ok, look = {}, []
    for st, k, n, t, w in f.picks():
        key = f"{st}|{n}|{t}"; fx = FIX.get(key, {})
        if fx.get("out"): continue
        R = rank(n, t, O.get(key, []), fx.get("at"), fx.get("near")); g = R[0] if R else None; why = ""
        if g:
            r = g[5]; a = r["a"]
            shut = [x for x in R if x[0] and x[5]["st"] != "open"]
            if not g[0]: why = "other town"
            elif fx.get("at") and not g[1]: why = "street not found"
            elif not g[3]: why = "other name"
            elif r["st"] != "open": why = r["st"] or "no status"
            elif (r["conf"] or 0) < .6: why = f"weak {r['conf']:.2f}"
            elif not re.match(r"[\dNSEW]", a.get("freeform") or ""): why = "no street"
            elif not FOOD.search(r["cat"] or "") and key not in KIND: why = "kind " + str(r["cat"])
            elif (r["conf"] or 0) < .9 and shut: why = "also listed closed"
            elif any((x[5]["a"] or {}).get("freeform", "").split(" ")[0] == (a.get("freeform") or "").split(" ")[0] and (x[5]["conf"] or 0) >= .95 for x in shut if (x[5]["a"] or {}).get("freeform")): why = "same street number, listed closed"
        else: why = "not found"
        if why and not fx.get("a"): look.append((key, why, g and g[5], len(R))); continue
        r = g[5] if g else {}; a = r.get("a") or {}
        ok[key] = {"st": st, "k": k, "n": n, "t": fx.get("t") or t, "w": w, "a": fx.get("a") or f"{a['freeform'].strip()}, {a['locality']}, {st} {(a.get('postcode') or '')[:5]}", "ll": fx.get("ll") or [round(r["lat"], 5), round(r["lon"], 5)], "u": fx.get("u") if "u" in fx else own(r.get("webs"), n), "on": r.get("n"), "conf": r.get("conf"), "same": sum(1 for x in R if x[0] and x[2])}
    f.save(os.path.join(H, "work", "more_ok.json"), ok); by = {}
    for v in ok.values(): by[v["st"]] = by.get(v["st"], 0) + 1
    print(len(ok), "kept", by)
    f.save(os.path.join(H, "work", "more_look.json"), [{"key": key, "why": why, "u": own(r["webs"], "") if r else None, "r": r} for key, why, r, n in look])
    for key, why, r, n in look: print(key, "#", why, "#", "" if not r else f"{r['n']} | {(r['a'] or {}).get('freeform')}, {(r['a'] or {}).get('locality')} | {r['cat']} {r['conf'] or 0:.2f} {r['st']} | {(r['webs'] or [''])[0][:60]}")
