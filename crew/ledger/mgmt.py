"""Management meters: performance-based all the way to the top (Cap, 6 Dec).
  python3 crew/ledger/mgmt.py  -> ledger/mgmt.md + mgmt.json   (run after trust.py)
DIRECTOR score (0-100) = 30% own trust (trust.json)
                       + 40% room results: 50 + shrunk room ROI (all room slips incl. team bank) + (avg analyst trust - 50)
                       + 15% room discipline: 70 - 10 per motivation-list entry - 15 per breach in the room + 10 if director notes cover every analyst this week
                       + 15% people: average room morale x 10
FLOOR HEAD score = 70% average of their 5 directors' scores + 30% diligence (50 + 5 per audit logged in hr/audits.json in the last 7 days, max 100)
TASH score = 50% average floor-head score + 30% floor results (50 + shrunk floor ROI) + 20% floor morale x 10
Who watches whom: Cap watches Tash, Tash watches the two floor heads, floor heads watch their directors, directors watch their analysts."""
import json,os,re,datetime as dt
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.dirname(H)
T=json.load(open(os.path.join(H,"trust.json"))); B=json.load(open(os.path.join(H,"bets.json")))["bets"]
S=json.load(open(os.path.join(C,"staff.json"))); D=json.load(open(os.path.join(C,"den.json")))
M=D["morale"]["now"]
def jl(p,d): p=os.path.join(C,p); return json.load(open(p)) if os.path.exists(p) else d
BR=jl("hr/breaches.json",{"breaches":[]})["breaches"]; AUD=jl("hr/audits.json",{"audits":[]})["audits"]
ML=open(os.path.join(C,"hr/motivation-list.md")).read() if os.path.exists(os.path.join(C,"hr/motivation-list.md")) else ""
DIRS={"nfl":"nfl.remy","nba":"nba.zara","tennis":"tennis.kwame","nrl":"nrl.paddy","mlb":"mlb.rafi","nhl":"nhl.matty","cricket":"cricket.marlon","racing":"racing.wazza","ufc":"ufc.ray","soccer":"soccer.luis"}
OFF={k for k,v in jl("ledger/room_status.json",{"rooms":{}})["rooms"].items() if v.get("state")=="off_season"}
FH={k:v["oversees"] for k,v in S.items() if v.get("oversees")}
now=dt.datetime.now(dt.timezone.utc)
def roi(bets,prior):
    done=[b for b in bets if b["status"] in("won","lost")]
    st=sum(b["stake"] for b in done); pl=sum((b.get("returned") or 0)-b["stake"] for b in done)
    return pl/(st+prior), st, pl
out={"directors":{},"floor_heads":{},"tash":{}}
for room,d in DIRS.items():
    rb=[b for b in B if b["room"]==room]; r,st,pl=roi(rb,5000)
    an=[w for w in T if w.startswith(room+".") and w!=d]
    avg=sum(T[w]["trust"] for w in an)/len(an) if an else 50
    results=max(0,min(100,50+200*r+(avg-50)))
    if room in OFF: results=50.0   # summit, 6 Dec: off-season rooms are frozen on results and judged on prep until their season starts
    ml=len(re.findall(r"\| "+room+r"\.",ML))
    br=sum(1 for x in BR if x["who"].startswith(room+"."))
    notes=os.path.join(C,"hr/notes",room+".md"); wk=(now-dt.timedelta(days=7)).date().isoformat()
    noted=set(re.findall(r"^- (\d{4}-\d\d-\d\d) [+\->] (\w+)",open(notes).read(),re.M)) if os.path.exists(notes) else set()
    covered={n for day,n in noted if day>=wk}
    disc=max(0,min(100,70-10*ml-15*br+(10 if all(w.split(".")[1] in covered for w in an) else 0)))
    staffm=[M.get(w,7) for w in S if w.startswith(room+".")]; people=10*sum(staffm)/len(staffm)
    own=T.get(d,{}).get("trust",60)
    score=0.3*own+0.4*results+0.15*disc+0.15*people
    out["directors"][d]={"room":room,"score":round(score,1),"own_trust":own,"room_results":round(results,1),"room_pl":round(pl,2),"discipline":disc,"people":round(people,1),"motivation_entries":ml}
for fh,rooms in FH.items():
    ds=[out["directors"][DIRS[r]]["score"] for r in rooms]
    aud=sum(1 for a in AUD if a.get("by")==fh and a.get("date","")>=(now-dt.timedelta(days=7)).date().isoformat())
    dil=min(100,50+5*aud)
    out["floor_heads"][fh]={"rooms":rooms,"score":round(0.7*sum(ds)/len(ds)+0.3*dil,1),"directors_avg":round(sum(ds)/len(ds),1),"diligence":dil,"audits_7d":aud}
fr,_,fpl=roi(B,20000)
fhs=[v["score"] for v in out["floor_heads"].values()] or [60]
mor=sum(M.values())/len(M)
out["tash"]={"score":round(0.5*sum(fhs)/len(fhs)+0.3*max(0,min(100,50+200*fr))+0.2*mor*10,1),"floor_pl":round(fpl,2),"floor_morale":round(mor,1)}
json.dump(out,open(os.path.join(H,"mgmt.json"),"w"),indent=1)
nm=lambda w: {"remy":"Rémy","margo":"Margo","tony":"Tony"}.get(w.split(".")[1],w.split(".")[1].capitalize())
L=["# Management meters","","*Cap: \"I want it all performance-based, all the way to the top.\" Cap watches Tash, Tash watches the floor heads, floor heads watch their directors, directors watch their analysts. Rebuilt after every settlement (after trust.py).*","",
f"## Tash: **{out['tash']['score']}**","",f"Floor P/L ${out['tash']['floor_pl']:+,.2f} · floor morale {out['tash']['floor_morale']}/10","","## Floor heads","","| Floor head | Rooms | Score | Directors' average | Diligence (audits, 7 days) |","|---|---|---|---|---|"]
for fh,v in out["floor_heads"].items(): L.append(f"| {nm(fh)} | {', '.join(r.upper() for r in v['rooms'])} | **{v['score']}** | {v['directors_avg']} | {v['diligence']} ({v['audits_7d']}) |")
L+=["","## Directors","","| Director | Room | Score | Own trust | Room results | Discipline | People | Motivation-list entries |","|---|---|---|---|---|---|---|---|"]
for d,v in sorted(out["directors"].items(),key=lambda x:-x[1]["score"]): L.append(f"| {nm(d)} | {v['room'].upper()} | **{v['score']}** | {v['own_trust']:.0f} | {v['room_results']} | {v['discipline']} | {v['people']} | {v['motivation_entries']} |")
open(os.path.join(H,"mgmt.md"),"w").write("\n".join(L)+"\n"); print("mgmt ok")
