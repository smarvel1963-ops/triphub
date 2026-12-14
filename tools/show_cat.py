"""SAVE AS: show_cat.py   LOCATION: C:/MarvelApps/triphub/tools/show_cat.py
Prints the new attractions of some states with the first facts found about each, so the words can be written.   RUN: python show_cat.py AR OK 150"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); D = json.load(open("cat_found.json", encoding="utf-8")); S = json.load(open("work/cat_same.json")); L = json.load(open("TripHub_Attraction_Catalog.json", encoding="utf-8"))["attractions"]
n = int(next((a for a in sys.argv[1:] if a.isdigit()), 150)); sts = [a for a in sys.argv[1:] if not a.isdigit()]
for st in sts:
    print("##", st)
    for x in L:
        if x["state"] != st or x["id"] in S: continue
        d = D.get(x["id"]); t = re.sub(r"\s+", " ", re.sub(r"\([^)]*\)", "", (d or {}).get("x") or "")); t = re.sub(r"^.*? (is|was|are|were) ", "", t, count=1)
        print(x["name"], "|", x["city"], "|", "?" if not d else "NONE" if not d["title"] else ("~" + d["title"] if d["how"] == "search" else "") + ("" if d["lat"] else " NOSPOT"), "|", t[:n])
