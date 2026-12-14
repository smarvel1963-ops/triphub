"""SAVE AS: places_sheet.py   LOCATION: C:/MarvelApps/triphub/tools/places_sheet.py
Contact sheets so a person (or Claude) looks at EVERY photo before it ships. RUN: python places_sheet.py FL|AR|...|more"""
import json, os, sys
from PIL import Image, ImageDraw, ImageOps
H = os.path.dirname(os.path.abspath(__file__)); which = sys.argv[1]; T = []
if which == "more":
    for k, L in json.load(open(os.path.join(H, "more", "more.json"), encoding="utf-8")).items(): T += [(f"{k} {n}  {i['w']}x{i['h']}", os.path.join(H, i["local"])) for n, i in enumerate(L)]
else:
    for k, f in json.load(open(os.path.join(H, "found.json"), encoding="utf-8")).items():
        if k.startswith(which + "|"): T += [(f"{k[3:]} #{n}", os.path.join(H, "work", i["local"])) for n, i in enumerate(f["imgs"]) if i.get("local")]
W, HH, C = 300, 215, 6; R = -(-len(T) // C); S = Image.new("RGB", (W * C, HH * R), "white"); d = ImageDraw.Draw(S)
for n, (t, p) in enumerate(T):
    x, y = n % C * W, n // C * HH
    try: im = ImageOps.contain(Image.open(p).convert("RGB"), (W - 8, HH - 24))
    except Exception as e: d.text((x + 4, y + 30), "BAD " + str(e)[:40], "red"); im = None
    if im: S.paste(im, (x + 4, y + 18))
    d.text((x + 4, y + 3), t[:48], "black")
o = os.path.join(H, f"sheet_{which}.jpg"); S.save(o, quality=80); print(o, S.size, len(T))
