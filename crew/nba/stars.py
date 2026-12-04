"""'Let a star be a star' board (Cap's NBA philosophy). For every player in nba/players.json with logs,
finds the safest core lines: the highest milestone on each ladder that hit in >=85% of games (season) and
>=8/10 of the last 10. Those are the anchor legs for Cap-style 2-leg star SGMs. Writes nba/stars.md.
  python3 crew/nba/stars.py"""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(H))
from players_db import rate,LADDERS
P=json.load(open(f"{H}/players.json"))['players']; vol={(v.get('name') or v.get('player') or '') if isinstance(v,dict) else v for v in json.load(open(f"{H}/memory.json")).get('volatile_players',[])}
L=["# Star board: the safest core lines (from real game logs)\n","A line qualifies when it hit in **≥85% of the season** AND **≥8 of the last 10**. The highest qualifying rung per stat is shown. These are anchors, not locks: check injuries and minutes before lock. Research, not guarantees. Gambling Help Online 1800 858 858.\n","| Player | Team | GP | Pts | Reb | Ast | 3PM | PRA |\n|---|---|---|---|---|---|---|---|"]
for n,e in sorted(P.items()):
    logs=sorted(e.get('logs',[]),key=lambda g:g['date'],reverse=True)
    if len(logs)<8: continue
    cells=[]
    for s in ["pts","reb","ast","3pm","pra"]:
        best=""
        for k in LADDERS['nba'][s]:
            h,t=rate(logs,s,k); h10,t10=rate(logs[:10],s,k)
            if t and h/t>=0.85 and h10>=8: best=f"{k}+ ({h}/{t})"
        cells.append(best or "–")
    flag=" ⚠️ volatile" if any(v in n for v in vol) else ""
    L.append(f"| {n}{flag} | {e.get('team','')} | {len(logs)} | "+" | ".join(cells)+" |")
open(f"{H}/stars.md","w").write("\n".join(L)+"\n"); print("\n".join(L))
