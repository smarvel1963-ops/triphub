"""SAVE AS: own_run.py   LOCATION: C:/MarvelApps/triphub/tools/own_run.py   Runs places_cat_more.py with better search words, 12 places at a time.   RUN: python -u own_run.py work/own3.txt"""
import os, subprocess, sys
s = {}
for l in open(sys.argv[1], encoding="utf-8"):
    if "=" in l: s[l.split("=")[0]] = l.strip()
L = list(s.values())
for i in range(0, len(L), 12): subprocess.run([sys.executable, "-u", "places_cat_more.py"] + L[i:i + 12], env={**os.environ, "PYTHONIOENCODING": "utf-8:replace"})
print("ALLDONE")
