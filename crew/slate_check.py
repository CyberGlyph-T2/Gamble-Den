"""Slate checker: tests every leg of a slate against the room's player database (real game logs), before lock.
For each leg it shows the model's est. hit vs the actual season / L10 / L5 hit rate, flags legs where the
model is >10 points more optimistic than the logs, and gives the same-player joint hit rate from the logs
(e.g. Tatum 20+ pts AND 6+ reb happened in x of y games), so correlated legs are priced honestly.
  python3 crew/slate_check.py nba 2026-12-06      # all bets in the ledger with that date in the id
Writes crew/slates/<room>/<date>-check.md"""
import json,re,sys,os,math
H=os.path.dirname(os.path.abspath(__file__))
STAT={"points":"pts","rebounds":"reb","assists":"ast","threes":"3pm","3-pointers":"3pm","blocks":"blk","pts":"pts","reb":"reb","ast":"ast"}
def parse(ms):
    m=re.search(r'(\d+)\+\s*([A-Za-z\-0-9]+)',ms); n=int(m.group(1)); s=m.group(2).lower()
    return STAT.get(s,s),n
def hits(logs,legs):  # legs=[(stat,n)] all must hit
    ok=sum(1 for g in logs if all((g.get(s) if s!='pra' else g['pts']+g['reb']+g['ast'])>=n for s,n in legs if g.get(s) is not None or s=='pra'))
    return ok,len(logs)
def main(room,date):
    P=json.load(open(f"{H}/{room}/players.json"))['players']
    B=[b for b in json.load(open(f"{H}/ledger/bets.json"))['bets'] if date.replace('-','') in b['id']]
    out=[f"# Slate check, {room.upper()} {date}\n","Model est. vs what the game logs say. 🚩 = model >10 pts more optimistic than the season log rate. Joint = legs on the same player all hit in the same game.\n"]
    for b in B:
        out.append(f"\n## {b['id']} ({b['who']}, ${b['stake']} @ {b['est_price']})\n\n| Leg | Model | Season | L10 | L5 | |\n|---|---|---|---|---|---|")
        byp={}; p_log=1.0
        for l in b['legs']:
            s,n=parse(l['milestone']); byp.setdefault(l['player'],[]).append((s,n))
            logs=sorted(P.get(l['player'],{}).get('logs',[]),key=lambda g:g['date'],reverse=True)
            if not logs: out.append(f"| {l['player']} {n}+ {s} | {l.get('est_hit','?')} | no logs | | | |"); continue
            se,l10,l5=hits(logs,[(s,n)]),hits(logs[:10],[(s,n)]),hits(logs[:5],[(s,n)])
            r=se[0]/se[1]; flag="🚩" if l.get('est_hit',0)-r>0.10 else ""
            out.append(f"| {l['player']} {n}+ {s} | {l.get('est_hit','?'):.0%} | {se[0]}/{se[1]} ({r:.0%}) | {l10[0]}/{l10[1]} | {l5[0]}/{l5[1]} | {flag} |")
        for pl,legs in byp.items():
            logs=P.get(pl,{}).get('logs',[])
            if logs:
                j=hits(logs,legs); p_log*= (j[0]+1)/(j[1]+2)   # Laplace-smoothed
                if len(legs)>1: out.append(f"\nJoint {pl} ({' & '.join(f'{n}+ {s}' for s,n in legs)}): {j[0]}/{j[1]} games")
        fair=1/p_log if p_log else math.inf
        verdict="value" if b['est_price']>fair else "no value"
        out.append(f"\nLog-based chance (players independent, smoothed): **{p_log:.0%}**, fair price ${fair:.2f} vs ${b['est_price']} → **{verdict}**")
    path=f"{H}/slates/{room}/{date}-check.md"; open(path,'w').write("\n".join(out)+"\n"); print("\n".join(out))
if __name__=="__main__": main(sys.argv[1],sys.argv[2])
