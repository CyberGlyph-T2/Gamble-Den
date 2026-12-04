"""Backtests the pricing model (slates/<room>/price.py: normal approximation with a CV per stat) on the
real game logs in <room>/players.json, walk-forward: each game is predicted only from that player's
EARLIER games (needs 5+ prior games), for every rung of the milestone ladder. Compares CVs and reports:
  - Brier score per stat for each CV tried (lower is better), and the best CV
  - calibration buckets (said 60-70% -> actually hit x%)
Writes crew/slates/<room>/backtest.md. Feed the best CVs back into price.py (and say so in the room).
  python3 crew/backtest.py nba"""
import json,math,os,sys
H=os.path.dirname(os.path.abspath(__file__)); room=sys.argv[1] if len(sys.argv)>1 else "nba"
sys.path.insert(0,H); from players_db import LADDERS
def ncdf(z): return 0.5*(1+math.erf(z/math.sqrt(2)))
def p_over(m,thr,cv): sd=max(1.2,cv*m); return 1-ncdf((thr-0.5-m)/sd)
def val(g,s): return g['pts']+g['reb']+g['ast'] if s=="pra" else g.get(s)
P=json.load(open(f"{H}/{room}/players.json"))['players']
CVS=[0.20,0.24,0.28,0.30,0.34,0.38,0.42,0.45,0.50,0.60]
res={}; cal={}
for name,e in P.items():
    logs=sorted(e.get('logs',[]),key=lambda g:g['date'])
    for s,ladder in LADDERS[room].items():
        if s in("blk","3pm"): continue          # low counts: normal approx is wrong there, use log rates
        xs=[val(g,s) for g in logs]
        if any(x is None for x in xs): continue
        for i in range(5,len(xs)):
            m=sum(xs[:i])/i
            for k in ladder:
                if abs(k-m)>m*0.6: continue        # only rungs near the player's range (the ones we'd bet)
                hit=xs[i]>=k
                for cv in CVS:
                    p=p_over(m,k,cv); r=res.setdefault(s,{}).setdefault(cv,[0,0]); r[0]+=(p-hit)**2; r[1]+=1
                p=p_over(m,k,{"pts":.30,"reb":.38,"ast":.45,"pra":.24}[s]); b=min(9,int(p*10))
                c=cal.setdefault(b,[0,0]); c[0]+=hit; c[1]+=1
L=[f"# Pricing model backtest ({room.upper()})\n","Walk-forward on real game logs: every game is predicted only from the player's earlier games. Brier score, lower is better.\n","| Stat | Samples | "+" | ".join(f"CV {c}" for c in CVS)+" | Best | Current |","|---|---|"+"---|"*len(CVS)+"---|---|"]
best={}
CUR={"pts":.30,"reb":.38,"ast":.45,"pra":.24}
for s,d in res.items():
    sc={cv:v[0]/v[1] for cv,v in d.items()}; b=min(sc,key=sc.get); best[s]=b
    L.append(f"| {s} | {d[CVS[0]][1]} | "+" | ".join(f"{sc[c]:.4f}" for c in CVS)+f" | **{b}** | {CUR[s]} |")
L+=["\n## Calibration of the current model\n","| Model said | Legs | Actually hit |","|---|---|---|"]
for b in sorted(cal):
    h,n=cal[b]; L.append(f"| {b*10}–{b*10+10}% | {n} | {100*h/n:.0f}% |")
L.append("\nCaveats: ~20 games per player and only "+str(len(P))+" players, so treat a CV change under 0.04 as noise. Season means early in the year are jumpy (the first 5 games are skipped). Re-run as logs grow.")
open(f"{H}/slates/{room}/backtest.md","w").write("\n".join(L)+"\n"); print("\n".join(L)); json.dump(best,open(f"/tmp/best_cv_{room}.json","w"))
