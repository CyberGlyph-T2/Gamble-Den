"""Soccer player database seed + scorer map from ESPN league leaders (free, via WebFetch).
  python3 crew/soccer/leaders.py EPL goals.txt assists.txt      rows "Name|Team|Apps|N"
Anytime-goalscorer estimate = Poisson on goals per appearance, shrunk toward 0.20 by sample size
(k=3 apps), because 6-game hot streaks lie. Writes crew/soccer/players.json and crew/soccer/scorer-map-<league>.md.
Arsenal players are flagged (Cap's loose fandom; Samira is the room's only Arsenal fan, recusal rules apply)."""
import sys,json,math,os
H=os.path.dirname(os.path.abspath(__file__)); lg,gf,af=sys.argv[1:4]
p0=f"{H}/players.json"; P=json.load(open(p0)) if os.path.exists(p0) else {"players":{}}
for f,key in((gf,'g'),(af,'a')):
    for l in open(f):
        n,t,ap,x=l.strip().split('|'); e=P['players'].setdefault(n,{"league":lg}); e.update(team=t,apps=max(int(ap),e.get('apps',0))); e[key]=int(x)
for n,e in P['players'].items():
    ap=e['apps'] or 1; g=e.get('g',0); a=e.get('a',0)
    rate=(g+0.20*3)/(ap+3)
    e['g_per_app']=round(g/ap,2); e['ga_per_app']=round((g+a)/ap,2); e['anytime_est']=round(1-math.exp(-rate),2)
json.dump(P,open(p0,'w'),indent=1,ensure_ascii=False)
L=[f"# {lg} scorer map\n","Anytime estimate: goals per appearance, shrunk toward a 0.20 baseline (3-game prior). Assists show 0 when a player is outside the top-assists list, then Poisson. It doesn't know minutes, penalties, the opponent or rotation, so check team news before lock. Pre-game only. Research, not guarantees. Gambling Help Online 1800 858 858.\n","| Player | Team | Apps | G | A | G/app | Anytime est | Fair $ |","|---|---|---|---|---|---|---|---|"]
for n,e in sorted(P['players'].items(),key=lambda x:-x[1]['anytime_est']):
    if e.get('league')!=lg: continue
    fl=" (Arsenal: Samira recuses)" if e['team']=="Arsenal" else ""
    L.append(f"| {n}{fl} | {e['team']} | {e['apps']} | {e.get('g',0)} | {e.get('a',0)} | {e['g_per_app']} | {e['anytime_est']:.0%} | ${1/e['anytime_est']:.2f} |")
open(f"{H}/scorer-map-{lg}.md","w").write("\n".join(L)+"\n"); print("\n".join(L[4:10]))
