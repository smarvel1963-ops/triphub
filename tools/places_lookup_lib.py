"""SAVE AS: places_lookup_lib.py   LOCATION: C:/MarvelApps/triphub/tools/places_lookup_lib.py
The polite web reader the three places_*.py tools share (see places_lookup.py)."""
import json, os, re, ssl, sys, time, urllib.error, urllib.parse, urllib.request
import certifi
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
HERE = os.path.dirname(os.path.abspath(__file__))
C = ssl.create_default_context(cafile=certifi.where()); UA = {"User-Agent": "TripPlacesLookup/1.0 (small one-time lookup)"}
OKLIC = re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? \d)", re.I)
def raw(u):
    for i in range(6):
        time.sleep(2)
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40, context=C).read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            w = int(e.headers.get("Retry-After") or 60); print(f"  asked to slow down, waiting {w} s", flush=True); time.sleep(w + 5)
    raise SystemExit("Still too many requests. Run it again later; nothing is lost.")
def api(host, **q): return json.loads(raw(f"https://{host}/w/api.php?" + urllib.parse.urlencode({"format": "json", **q})))
