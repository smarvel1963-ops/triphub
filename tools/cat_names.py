import json,sys; sys.stdout.reconfigure(encoding="utf-8",errors="replace")
T=json.load(open("C:/MarvelApps/triphub/tools/more/more.json",encoding="utf-8"))
for a in " ".join(sys.argv[1:]).split():
    i,*n=a.split(":"); 
    for k,m in enumerate(T.get(i,[])):
        if not n or str(k) in n[0]: print(i,k,m["f"][:95],"|",m["lic"],"|",(m.get("cam") or ""))
