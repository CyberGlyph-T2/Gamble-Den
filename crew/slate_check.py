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
    if re.search(r'Points \+ Rebounds \+ Assists|PRA',ms): return 'pra',int(re.search(r'(\d+)\+',ms).group(1))
    m=re.search(r'(\d+)\+\s*([A-Za-z\-0-9]+)',ms); n=int(m.group(1)); s=m.group(2).lower()
    return STAT.get(s,s),n
def hits(logs,legs):  # legs=[(stat,n)] all must hit
    ok=sum(1 for g in logs if all((g.get(s) if s!='pra' else g['pts']+g['reb']+g['ast'])>=n for s,n in legs if g.get(s) is not None or s=='pra'))
    return ok,len(logs)
def main(room,date):
    P=json.load(open(f"{H}/{room}/players.json"))['players']
    B=[b for b in json.load(open(f"{H}/ledger/bets.json"))['bets'] if date.replace('-','') in b['id'] and b['room']==room]
    out=[f"# Slate check, {room.upper()} {date}\n","Model est. vs what the game logs say. 🚩 = model >10 pts more optimistic than the season log rate. Joint = legs on the same player all hit in the same game.\n"]
    for b in B:
        out.append(f"\n## {b['id']} ({b['who']}, ${b['stake']} @ {b['est_price']})\n\n| Leg | Model | Season | L10 | L5 | |\n|---|---|---|---|---|---|")
        byp={}; p_log=1.0
        for l in b['legs']:
            s,n=(l['stat'],l['threshold']) if l.get('stat') and l.get('threshold') is not None else parse(l['milestone']); byp.setdefault(l['player'],[]).append((s,n))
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
        # teammates: legs on the same team, checked together on the dates they both played (shots/boards are shared)
        byteam={}
        for pl,legs in byp.items():
            t=P.get(pl,{}).get('team')
            if t: byteam.setdefault(t,[]).append(pl)
        for t,pls in byteam.items():
            if len(pls)<2: continue
            dates=None
            for pl in pls:
                d={g['date'] for g in P[pl].get('logs',[])}; dates=d if dates is None else dates&d
            if not dates: continue
            ok=0; ind=1.0
            for dt in dates:
                ok+=all(all(((g['pts']+g['reb']+g['ast']) if st=='pra' else g.get(st,0))>=n for st,n in byp[pl]) for pl in pls for g in P[pl]['logs'] if g['date']==dt)
            for pl in pls:
                gs=[g for g in P[pl]['logs'] if g['date'] in dates]
                ind*=sum(all((((g['pts']+g['reb']+g['ast']) if st=='pra' else g.get(st,0))>=n) for st,n in byp[pl]) for g in gs)/len(gs)
            tag="they move together" if ok/len(dates)>ind+0.05 else ("they compete (shared shots/boards)" if ok/len(dates)<ind-0.05 else "roughly independent")
            out.append(f"\nTeammates {t} ({', '.join(pls)}): all their legs hit together in {ok}/{len(dates)} shared games vs {ind:.0%} if independent → {tag}")
        fair=1/p_log if p_log else math.inf
        verdict="value" if b['est_price']>fair else "no value"
        out.append(f"\nLog-based chance (players independent, smoothed): **{p_log:.0%}**, fair price ${fair:.2f} vs ${b['est_price']} → **{verdict}**")
    path=f"{H}/slates/{room}/{date}-check.md"; open(path,'w').write("\n".join(out)+"\n"); print("\n".join(out))
if __name__=="__main__": main(sys.argv[1],sys.argv[2])
