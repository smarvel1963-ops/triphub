"""
SAVE AS: food_more_write.py   LOCATION: C:/MarvelApps/triphub/tools/food_more_write.py
Last step of "more places to eat": takes the checked picks (work/more_rep.json, made by food_more_make.py), puts in the plain words (more/words.txt where a
year couldn't be confirmed), drops any website that isn't safe or doesn't answer over https, and writes places_food_more.py, which places_build.py adds to the map.
RUN: python food_more_write.py
"""
import concurrent.futures, json, os, re, sys
import food_more as f, food_more_pick as p, sites_safe as z
H = f.H; W = os.path.join(H, "work"); J = f.J
R = J(os.path.join(W, "more_rep.json")); WORDS = {x.rsplit("|", 1)[0]: x.rsplit("|", 1)[1].strip() for x in open(os.path.join(H, "more", "words.txt"), encoding="utf-8") if x.strip()}; FIX = J(os.path.join(H, "more", "fix.json"))
P = json.load(open(os.path.join(H, "..", "places", "places.json"), encoding="utf-8"))["places"]; old = [r for r in P if not r.get("more")]; HT = J(os.path.join(W, "https.json"))
NEW = J(os.path.join(W, "new_ids.json")); have = {r["id"] for r in P} - set(NEW)                                                                     # ids made by an earlier run of this file don't count as taken
keep = [(k, v) for k, v in R.items() if not v["why"]]
def link(u):
    u = re.sub(r"[?#].*$", "", u).replace(":443/", "/"); return u.replace("http://", "https://", 1)
need = sorted({link(v["link"]) for k, v in keep if v["link"]} - set(HT))
with concurrent.futures.ThreadPoolExecutor(12) as ex:
    for u, r in zip(need, ex.map(z.look, need)): HT[u] = r | {"ssl": not (r.get("to") or "").startswith("http://")}
f.save(os.path.join(W, "https.json"), HT)
out, ids, nolink = [], set(), []
for k, v in keep:
    fx = FIX.get(k, {}); a = re.sub(r"\s+", " ", re.sub(r"\s*#\s*\w+|\s+(?:Ste|Suite|Unit|Bldg|Apt)\.? \w+(?=,)", "", fx.get("a") or v["a"])).replace(" ,", ","); ll = fx.get("ll") or v["ll"]
    assert re.match(r"^[^,]+(?:, [^,]+)?, [^,]+, [A-Z]{2} \d{5}$", a), (k, a)
    s = re.sub(r"[^a-z0-9]+", "-", f.plain(v["n"]).replace("'", "").replace("’", "")).strip("-"); pid = f"{v['st'].lower()}-eat-{re.sub(r'^the-', '', s)}"[:60].strip("-")
    if pid in ids or pid in have: pid = (pid + "-" + re.sub(r"[^a-z]", "", f.plain(v["t"])))[:60]
    assert pid not in ids and pid not in have, pid; ids.add(pid)
    u = link(v["link"]) if v["link"] else None; h = HT.get(u) or {}
    if u and (not h.get("ssl") or not (h.get("s") in (200, 202, 401, 403, 405, 406, 429)) or (h.get("bad", 0) >= 2 and not set(h.get("words", [])) <= {"slot", "xxx", "toto", "scatter"}) or h.get("park")): nolink.append((k, u, h.get("s"), h.get("e"))); u = None
    w = WORDS.get(k) or v["w"]; assert len(w) <= 130 and "<" not in w, (k, len(w)); out.append((pid, v["st"], v["k"], v["n"], v["t"], a, w, u, [round(ll[0], 5), round(ll[1], 5)]))
miss = [k for k in WORDS if k not in {x for x, _ in keep}]
open(os.path.join(H, "places_food_more.py"), "w", encoding="utf-8", newline="\n").write('"""SAVE AS: places_food_more.py   LOCATION: C:/MarvelApps/triphub/tools/places_food_more.py\nMade by food_more_write.py (words in more/a-e.txt and more/words.txt, checks by food_more_pick.py + food_more_make.py). Don\'t edit by hand."""\nFOOD_MORE = [\n' + "".join(repr(x) + ",\n" for x in out) + "]\n")
f.save(os.path.join(W, "new_ids.json"), sorted(ids)); SF = os.path.join(H, "sites.json"); S = J(SF)
for x in out:
    if x[7]: h = HT[x[7]]; S[x[7]] = [h["s"], x[7]]
json.dump(S, open(SF, "w", encoding="utf-8"), indent=1)
print(len(out), "written;", sum(1 for x in out if x[7]), "with a website;", len(nolink), "websites dropped (no safe https answer)"); print("words for places left out:", miss)
for n in nolink: print("  ", *n)
for x in out:
    for r in old:
        if r["id"] not in ids and r["st"] == x[1] and p.km(r["ll"], x[8]) < .12 and (p.sq(r["n"])[:5] == p.sq(x[3])[:5] or r.get("eat")): print("  NEAR", x[0], x[3], x[5], "|", r["id"], r["n"], r.get("a"))
