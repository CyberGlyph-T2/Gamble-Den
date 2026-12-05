"""Backfills Weeks 1-13 of the Late Bloomers league for the two-year time-skip (Cap, 5 Dec).
The rosters are the real ones from the draft (kept as is). The weekly scores are SIMULATED, not real
player stats: each team's mean is its Week 14 projected starting total, with normal week-to-week
variance (sd 18 points, which is typical for fantasy), seeded and reproducible. Head-to-head round-robin
schedule (11 opponents, then re-meets). Ladder: wins, then points for. From Week 14 on, the league scores
REAL Sleeper stats again. Playoffs: top 4, Week 15 semis (1v4, 2v3), Week 16 final, Week 17 for 3rd and a
lolly 'toilet bowl'.
  python3 crew/comps/fantasy_backfill.py"""
import json,os,random
H=os.path.dirname(os.path.abspath(__file__)); p=f"{H}/nfl-fantasy-2026.json"
L=json.load(open(p)); rnd=random.Random("late-bloomers-wk1-13")
M=[m['who'] for m in L['managers']]; mean={m['who']:m['week14_projected_starters'] for m in L['managers']}; team={m['who']:m['team'] for m in L['managers']}
n=len(M); rot=M[1:]; sched=[]
for w in range(13):
    r=[M[0]]+rot; sched.append([(r[i],r[n-1-i]) for i in range(n//2)]); rot=rot[-1:]+rot[:-1]
rec={w:dict(w=0,l=0,pf=0.0,pa=0.0,streak="") for w in M}; weeks=[]
for wk,games in enumerate(sched,1):
    res=[]
    for a,b in games:
        sa=round(max(45,rnd.gauss(mean[a],18)),2); sb=round(max(45,rnd.gauss(mean[b],18)),2)
        win,lose=(a,b) if sa>=sb else (b,a)
        rec[win]['w']+=1; rec[lose]['l']+=1
        for x,s,o in((a,sa,sb),(b,sb,sa)): rec[x]['pf']+=s; rec[x]['pa']+=o
        rec[win]['streak']=("W"+str(int(rec[win]['streak'][1:])+1)) if rec[win]['streak'].startswith("W") else "W1"
        rec[lose]['streak']=("L"+str(int(rec[lose]['streak'][1:])+1)) if rec[lose]['streak'].startswith("L") else "L1"
        res.append(dict(a=a,a_pts=sa,b=b,b_pts=sb,winner=win))
    hi=max([(g['a'],g['a_pts']) for g in res]+[(g['b'],g['b_pts']) for g in res],key=lambda x:x[1])
    weeks.append(dict(week=wk,simulated=True,games=res,high=dict(who=hi[0],pts=hi[1])))
lad=sorted(M,key=lambda w:(-rec[w]['w'],-rec[w]['pf']))
L['format']['weeks']=list(range(1,18)); L['format']['standings']="Head-to-head W-L, then points for. Top 4 make the playoffs (Week 15 semis, Week 16 final, Week 17 for 3rd place and the lolly toilet bowl)."
L['status']="Two-year time-skip (Cap, 5 Dec): Weeks 1-13 simulated on the real rosters. Week 14 onward is scored from REAL Sleeper stats."
L['history_weeks']=weeks
L['standings']=[dict(rank=i+1,who=w,team=team[w],w=rec[w]['w'],l=rec[w]['l'],pf=round(rec[w]['pf'],2),pa=round(rec[w]['pa'],2),streak=rec[w]['streak']) for i,w in enumerate(lad)]
L['weekly_high']={str(x['week']):x['high'] for x in weeks}
r=[M[0]]+rot; L['week14_matchups']=[dict(a=r[i],b=r[n-1-i]) for i in range(n//2)]
json.dump(L,open(p,'w'),indent=1,ensure_ascii=False)
nm=lambda k:k.split('.')[1].capitalize()
T=["# Late Bloomers League: ladder after Week 13 (time-skip)\n","Weeks 1–13 simulated on the real drafted rosters (seeded, `comps/fantasy_backfill.py`). Week 14 onward uses real stats. Top 4 make the playoffs.\n","| # | Manager | Team | W-L | Points for | Points against | Streak |","|---|---|---|---|---|---|---|"]
for s in L['standings']: T.append(f"| {s['rank']}{' 🏈' if s['rank']<=4 else ''} | {nm(s['who'])} | {s['team']} | {s['w']}-{s['l']} | {s['pf']:.1f} | {s['pa']:.1f} | {s['streak']} |")
T.append("\n## Week 14 matchups (real stats)"); T+=[f"- {nm(m['a'])} v {nm(m['b'])}" for m in L['week14_matchups']]
hs=max(weeks,key=lambda x:x['high']['pts'])['high']; T.append(f"\nSeason-high week: {nm(hs['who'])}, {hs['pts']} pts.")
open(f"{H}/nfl-fantasy-2026-ladder.md","w").write("\n".join(T)+"\n"); print("\n".join(T))
