"""NHL player database seed + prop map from ESPN's season leaders (free page, via WebFetch).
Rows: "Name|TEAM|POS|GP|G|A|PTS|S|PPG". Stores crew/nhl/players.json and writes crew/nhl/prop-map.md with
Poisson estimates for the common pre-game props: anytime goal, 1+ point, 2+ points, 3+ shots on goal.
VGK players are flagged (Cap's team: the room's fan recusal rules apply).
  python3 crew/nhl/leaders.py rows.txt"""
import sys,json,math,os
H=os.path.dirname(os.path.abspath(__file__))
def pge(lam,k): return 1-sum(math.exp(-lam)*lam**i/math.factorial(i) for i in range(k))
P={"source":"ESPN NHL season leaders (top 50 by points), 2026-27","players":{}}
p0=f"{H}/players.json"
if os.path.exists(p0): P=json.load(open(p0)); P.setdefault('players',{})
for l in open(sys.argv[1]):
    n,t,pos,gp,g,a,pts,s,ppg=l.strip().split('|'); gp=int(gp)
    e=dict(team=t,pos=pos,gp=gp,g=int(g),a=int(a),pts=int(pts),shots=int(s),ppg=int(ppg))
    e['g_pg']=round(e['g']/gp,2); e['pts_pg']=round(e['pts']/gp,2); e['sog_pg']=round(e['shots']/gp,1)
    e['est']={"anytime_goal":round(pge(e['g']/gp,1),2),"1+_pt":round(pge(e['pts']/gp,1),2),"2+_pts":round(pge(e['pts']/gp,2),2),"3+_sog":round(pge(e['shots']/gp,3),2)}
    P['players'].setdefault(n,{}).update(e)
json.dump(P,open(p0,'w'),indent=1,ensure_ascii=False)
L=["# NHL prop map (season leaders)\n","Poisson on per-game rates. Real points are streakier than Poisson (linemates, power-play time, back-to-backs), so treat these as a starting point and check lines and goalies before lock. Pre-game only. Research, not guarantees. Gambling Help Online 1800 858 858.\n",
"| Player | Team | Pos | GP | G/g | Pts/g | SOG/g | Anytime goal | 1+ pt | 2+ pts | 3+ SOG |","|---|---|---|---|---|---|---|---|---|---|---|"]
for n,e in sorted(P['players'].items(),key=lambda x:-x[1]['est']['1+_pt']):
    f=" (VGK: recusal rules)" if e['team']=="VGK" else ""
    x=e['est']; L.append(f"| {n}{f} | {e['team']} | {e['pos']} | {e['gp']} | {e['g_pg']} | {e['pts_pg']} | {e['sog_pg']} | {x['anytime_goal']:.0%} | {x['1+_pt']:.0%} | {x['2+_pts']:.0%} | {x['3+_sog']:.0%} |")
open(f"{H}/prop-map.md","w").write("\n".join(L)+"\n"); print(len(P['players']),"players"); print("\n".join(L[3:9]))
