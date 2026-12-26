"""SAVE AS: places_library.py   LOCATION: C:/MarvelApps/triphub/tools/places_library.py
PLACES FROM SCOTT'S FACEBOOK MESSENGER (Scott 12/25, relayed by Desktop: "in my fb messenber i want place uniquily incorporated into my
travel app and recipes and also same use vids as well for that").
- Desktop files the places into C:/MarvelDesktop/libraries/trip_spots.json every day (read here, never written).
- "Uniquely": each place is in Don't Miss It ONCE. A place we already have gets the video added to it (MATCH); a place we don't have is
  written below in our own words (NEW). Nothing is added twice: a video already on a place is not added again.
- "Use vids": a place's "v" = [{"u": the post or reel link, "by": the page's name}]. The app shows "Watch the video" with the name beside
  it and opens Facebook. The video is never downloaded, copied or shown inside the app (the library's rules).
- CHECK rows (no confirmed town yet) and rows that aren't one place in the US stay out (SKIP says why).
- places_build.py calls apply() as its last step. To add new rows without a full build:   python places_library.py
  A row that is in none of the three lists is printed as NEW ROW: give it a line in MATCH, NEW or SKIP.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = r"C:/MarvelDesktop/libraries/trip_spots.json"
OUT = os.path.join(HERE, "..", "places", "places.json")

# library id -> the place we already have
MATCH = {
    "792403a487": "ny-fort-ticonderoga",                 # Fort Ticonderoga
    "54bd62e9c1": "ny-watkins-glen-state-park",          # Watkins Glen gorge in winter
    "ba007bd149": "ut-arches",                           # Arches National Park road trip
    "ac3a7afefd": "ny-niagara",                          # New York waterfalls, Niagara first
    "28f1d860e8": "or-multnomah",                        # Multnomah Falls
    "04c2b30e86": "co-royal-gorge-bridge-and-park",      # the holiday train runs through the Royal Gorge, under the bridge
    "00874ac79b": "fl-overseas-highway",                 # Florida Keys winter drive down the Overseas Highway
    "13cac0aff9": "fl-silver-springs",                   # Silver Springs State Park
    "c042870f1b": "va-great-falls-park",                 # Great Falls Park on the Potomac
}

# library id -> a place we didn't have. Our own words; the spot from its Wikipedia page (looked up once, 12/25); its website checked 12/25.
NEW = {
    "29f6d68b81": {"id": "ny-bannerman-castle", "st": "NY", "k": "hist", "n": "Bannerman Castle", "t": "Beacon",
                   "w": "The ruins of a castle-style storehouse built in the early 1900s on a small island in the Hudson River. You reach it only on a guided boat or kayak tour.",
                   "ll": [41.45531, -73.98887], "site": "https://bannermancastle.org/", "wiki": "https://en.wikipedia.org/wiki/Pollepel_Island"},
}

# library id -> why it stays out
SKIP = {
    "3188da207f": "CHECK: the town isn't named yet ('Christmas Town' in North Carolina)",
    "775efd4fd0": "CHECK: the place isn't named (a getaway near Dallas)",
    "3a59065dae": "CHECK: the venue isn't confirmed (North Carolina lantern show)",
    "3c14804cd2": "CHECK: a list, not one place (Arkansas drive-ins are already in Places to eat)",
    "0aef2b7dde": "CHECK: a list, not one place (Arkansas barbecue is already in Places to eat)",
    "c884559651": "CHECK: a room to rent, not a place to see",
    "c7b7ccbe1d": "older row: the town isn't given (an indoor go-kart track somewhere in New Jersey)",
    "d2a7b86946": "outside the United States (Zhangjiajie, China)",
    "73a45e31ec": "a pass, not a place (the Senior Pass is in Senior Hub)",
    "5c33d8a9e4": "older row: the Lone Cypress (Pebble Beach) isn't one of our places yet",
    "f4479fc0b0": "a guide to a whole area (Black Hills), not one place",
}


def apply(places):
    """Adds the videos and the new places to the list the build made. Returns (videos added, places added, rows not handled)."""
    lib = json.load(open(LIB, encoding="utf-8"))
    by_id = {p["id"]: p for p in places}
    vids = adds = 0
    todo = []
    for it in lib.get("items", []):
        rid = it.get("id")
        if rid in SKIP:
            continue
        if rid not in MATCH and rid not in NEW:
            todo.append(f"{rid} {it.get('verdict')} {it.get('title')} | {it.get('where')}")
            continue
        if it.get("verdict") != "GOOD":
            todo.append(f"{rid} is {it.get('verdict')} now: check it before it ships")
            continue
        if rid in NEW:
            row = dict(NEW[rid], lib=1)     # lib = added from the library: the only rows a re-run takes out again
            if row["id"] in by_id:
                raise SystemExit(f"{row['id']} is already a place: move {rid} to MATCH")
            if any(p["n"].lower() == row["n"].lower() and p["st"] == row["st"] for p in places):
                raise SystemExit(f"{row['n']} ({row['st']}) is already a place under another id: move {rid} to MATCH")
            places.append(row); by_id[row["id"]] = row; adds += 1
            pid = row["id"]
        else:
            pid = MATCH[rid]
            if pid not in by_id:
                raise SystemExit(f"{rid}: place {pid} isn't in the list any more")
        src = it.get("source") or {}
        url, by = (src.get("url") or "").strip(), (src.get("credit") or "").strip()
        if not url.startswith("https://"):
            continue
        p = by_id[pid]
        v = p.setdefault("v", [])
        if any(x["u"] == url for x in v):
            continue
        v.append({"u": url, "by": by[:60]}); vids += 1
    return vids, adds, todo


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    D = json.load(open(OUT, encoding="utf-8"))
    for p in D["places"]:                       # start from the build's own list: this file decides every video and every place it adds
        p.pop("v", None)
    D["places"] = [p for p in D["places"] if not p.get("lib")]
    vids, adds, todo = apply(D["places"])
    json.dump(D, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(f"{adds} new places, {vids} videos; {len(D['places'])} places in all; {sum(1 for p in D['places'] if p.get('v'))} with a video")
    for t in todo:
        print("  NEW ROW:", t)
