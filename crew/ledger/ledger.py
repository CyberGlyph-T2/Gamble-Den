"""Builds crew/ledger/leaderboard.md from crew/ledger/bets.json. Run after logging or settling any bet.
Bet status: pending | won | lost | void. A leg result: pending | hit | miss | void (player didn't play).
A void leg comes out of the multi (Dabble-style). Settle with: returned_u = stake * price on the remaining legs if all hit."""
import json, os
H=os.path.dirname(os.path.abspath(__file__))
B=json.load(open(os.path.join(H,'bets.json')))['bets']
rows={}
for b in B:
    r=rows.setdefault(b['who'],dict(room=b['room'],n=0,won=0,lost=0,pend=0,lh=0,lt=0,staked=0.0,ret=0.0,held=0.0,odds=[]))
    r['n']+=1
    if b['status']=='pending': r['pend']+=1; r['held']+=b['stake']
    else:
        r['staked']+=b['stake']; r['ret']+=b.get('returned') or 0
        if b['status'] in('won','lost'): r['odds'].append(b.get('actual_price') or b['est_price'])
        if b['status']=='won': r['won']+=1
        elif b['status']=='lost': r['lost']+=1
    for l in b['legs']:
        if l['result'] in('hit','miss'): r['lt']+=1; r['lh']+=l['result']=='hit'
def name(w): return w.split(".")[0].upper()+" room bank (joint bets)" if w.endswith('.team') else w.split('.')[1].capitalize()
out=["# Analyst leaderboard (Cilla's ledger)","","Pretend money only (Cap's paper period). Every analyst started with a $100 bankroll. Each room's joint bets use a separate $100 room bank. Every bet was logged before the start. Ranked by bankroll, then leg hit rate.","",
"| # | Analyst | Room | Bankroll | In play | Slates | Won-Lost | Slate hit % | Break-even % | Beating the price? | Legs hit | P/L | ROI |","|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
def key(x):
    r=x[1]; return (-(r['ret']-r['staked']), x[0].endswith('.team'), -(r['lh']/r['lt'] if r['lt'] else 0))
for i,(w,r) in enumerate(sorted(rows.items(),key=key),1):
    settled=r['won']+r['lost']; pl=r['ret']-r['staked']
    be_v=(sum(1/o for o in r['odds'])/len(r['odds'])) if r['odds'] else None
    be=f"{100*be_v:.0f}%" if be_v else "-"
    beat="-" if not settled else ("YES" if r['won']/settled>be_v else "not yet")
    bal=100+pl-r['held']; bust=" (BUST)" if bal+r['held']<1 else ""
    out.append(f"| {i} | {name(w)} | {r['room'].upper()} | ${bal:.2f}{bust} | ${r['held']:.2f} | {r['n']} | {r['won']}-{r['lost']} | {(100*r['won']/settled if settled else 0):.0f}% | {be} | {beat} | {r['lh']}/{r['lt']} | {'+' if pl>=0 else '-'}${abs(pl):.2f} | {(100*pl/r['staked'] if r['staked'] else 0):+.0f}% |")
out+=["","Break-even % is the hit rate you need at your average price (the average of 1/odds; @1.50 needs 67%, @3.00 needs 33%). Short prices are fine: what matters is beating your own break-even. Leg hit rate is the fairest early signal. Slate results swing a lot on small samples (Matej's rule: no conclusions before about 30 slates each)."]
open(os.path.join(H,'leaderboard.md'),'w').write("\n".join(out)+"\n")
print("\n".join(out))
