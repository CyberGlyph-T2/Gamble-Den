import sys,json; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import draft
picks,ros=draft.run(draft.TRADES)
def lineup(r):
    s=sorted(r,key=lambda p:-p["proj"]); used=set(); L=[]
    for pos,k in [("QB",1),("RB",2),("WR",2),("TE",1),("DEF",1)]:
        for p in [x for x in s if x["pos"]==pos][:k]: L.append(p); used.add(p["name"])
    fl=[x for x in s if x["pos"] in("RB","WR","TE") and x["name"] not in used][0]; L.append(fl)
    return round(sum(p["proj"] for p in L),2),[p["name"] for p in L]
print("ORDER",draft.order)
for p in picks: print(p["pick"],p["owner"],p["player"],p["pos"],p["team"],p.get("via",""),"" if p["why"]=="best available" else p["why"]+" (best "+p["best"]+")")
for m,r in ros.items(): print(m,len(r),lineup(r))
json.dump({"picks":picks,"rosters":{m:[{k:p[k] for k in("name","pos","team","proj")} for p in r] for m,r in ros.items()},"lineups":{m:lineup(r) for m,r in ros.items()},"order":draft.order},open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'out.json'),'w'),indent=1)
