"""Office comps that aren't betting: Thursday Den Quiz Night and the weekend FIFA/2K ladder (Elo).
Data: crew/comps/quiz.json, crew/comps/ladder.json. Writes crew/comps/COMMUNITY.md (tables + trophy holders).
  python3 crew/comps/community.py quiz 2026-12-10 "Team name:member,member,member,member:score" ...
  python3 crew/comps/community.py match 2026-12-12 nfl.theo soccer.samira 3-1 [game]
  python3 crew/comps/community.py render
Teams for quiz night are drawn from a hat (mixed rooms) with draw() so it's fair:
  python3 crew/comps/community.py draw 2026-12-10   (seeded by the date, reproducible)"""
import json,os,sys,random
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.dirname(H)
def ld(f,d): p=f"{H}/{f}"; return json.load(open(p)) if os.path.exists(p) else d
def sv(f,o): json.dump(o,open(f"{H}/{f}","w"),indent=1,ensure_ascii=False)
Q=ld("quiz.json",{"nights":[]}); Lr=ld("ladder.json",{"elo":{},"matches":[]})
def nm(k): return k.split('.')[1].capitalize()
cmd=sys.argv[1] if len(sys.argv)>1 else "render"
if cmd=="draw":
    staff=sorted(json.load(open(f"{C}/den.json"))['morale']['now'])
    staff=[s for s in staff if not s.startswith('boss.')]   # Tash hosts
    rnd=random.Random(sys.argv[2]); rnd.shuffle(staff); staff.sort(key=lambda x:x.split('.')[0])  # stable: shuffled within each room
    nt=len(staff)//4; teams=[[] for _ in range(nt)]
    for i,x in enumerate(staff): teams[i%nt].append(x)   # deal room by room so every team is mixed
    for i,t in enumerate(teams,1): print(f"Team {i}: "+", ".join(nm(x)+f" ({x.split('.')[0]})" for x in t))
    sys.exit()
if cmd=="quiz":
    night={"date":sys.argv[2],"teams":[]}
    for a in sys.argv[3:]:
        n,m,s=a.split(':'); night["teams"].append({"name":n,"members":m.split(','),"score":int(s)})
    Q["nights"].append(night); sv("quiz.json",Q)
if cmd=="match":
    d,a,b,sc=sys.argv[2:6]; g=sys.argv[6] if len(sys.argv)>6 else "FIFA"
    x,y=map(int,sc.split('-')); E=Lr["elo"]; ra,rb=E.get(a,1000),E.get(b,1000)
    ea=1/(1+10**((rb-ra)/400)); res=1 if x>y else (0 if x<y else .5)
    E[a]=round(ra+32*(res-ea)); E[b]=round(rb-32*(res-ea)); Lr["matches"].append({"date":d,"a":a,"b":b,"score":sc,"game":g}); sv("ladder.json",Lr)
L=["# Den comps (not betting, just office life)\n","## Den Quiz Night (Thursdays, break room, Tash hosts)\n"]
if Q["nights"]:
    wins={}
    for n in Q["nights"]:
        w=max(n["teams"],key=lambda t:t["score"])
        for m in w["members"]: wins[m]=wins.get(m,0)+1
        L.append(f"- {n['date']}: **{w['name']}** won ({', '.join(nm(m) for m in w['members'])}) with {w['score']}")
    last=max(Q["nights"][-1]["teams"],key=lambda t:t["score"])
    L.append(f"\n🩷 Pink trophy holders this week: {', '.join(nm(m) for m in last['members'])}")
    L.append("Most quiz wins: "+", ".join(f"{nm(k)} {v}" for k,v in sorted(wins.items(),key=lambda x:-x[1])[:5]))
else: L.append("- First quiz night: Thu 10 Dec, 8pm. Teams drawn from a hat with `community.py draw <date>`.")
L.append("\n## FIFA/2K ladder (weekends, Elo, everyone starts at 1000)\n")
if Lr["elo"]:
    L+=["| # | Player | Elo | Played |","|---|---|---|---|"]
    pl={}
    for m in Lr["matches"]: pl[m['a']]=pl.get(m['a'],0)+1; pl[m['b']]=pl.get(m['b'],0)+1
    for i,(k,v) in enumerate(sorted(Lr["elo"].items(),key=lambda x:-x[1]),1): L.append(f"| {i} | {nm(k)} ({k.split('.')[0]}) | {v} | {pl.get(k,0)} |")
    L.append("\nRecent: "+"; ".join(f"{nm(m['a'])} {m['score']} {nm(m['b'])} ({m['game']})" for m in Lr["matches"][-5:]))
else: L.append("- Opens Sat 5 Dec. Challenge someone from another room; log it with `community.py match`.")
open(f"{H}/COMMUNITY.md","w").write("\n".join(L)+"\n"); print("\n".join(L))
