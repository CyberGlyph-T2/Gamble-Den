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
        if l['result'] in('hit','miss'):
            r['lt']+=1; r['lh']+=l['result']=='hit'
            r.setdefault('brier',[]).append((l.get('est_hit',0.5)-(1 if l['result']=='hit' else 0))**2)
            r.setdefault('exp',[]).append(l.get('est_hit',0.5))
import os as _os
SIDE={}
_sp=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"side_book.json")
if _os.path.exists(_sp):
    for e in json.load(open(_sp)).get("entries",[]): SIDE[e["who"]]=SIDE.get(e["who"],0)+e.get("pnl",0)
_tp=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"treasury.json")
TOPUP={}
if _os.path.exists(_tp):
    for t in json.load(open(_tp)).get("transactions",[]):
        if t.get("kind")=="topup": TOPUP[t["to"]]=TOPUP.get(t["to"],0)+t["amount"]
_pp=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"payroll.json")
PAY=json.load(open(_pp)) if _os.path.exists(_pp) else {"swept":{},"pay_packets":{}}
def name(w): return w.split(".")[0].upper()+" room bank (joint bets)" if w.endswith('.team') else w.split('.')[1].capitalize()
out=["# Analyst leaderboard (Cilla's ledger)","","Pretend money only (Cap's paper period). Every analyst started with a $1,000 bankroll. Each room's joint bets use a separate $1,000 room bank. Every bet was logged before the start. Ranked by bankroll, then leg hit rate.","",
"| # | Analyst | Room | Bankroll | In play | Slates | Won-Lost | Slate hit % | Break-even % | Beating the price? | Legs hit | P/L | ROI | Pay packet |","|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
def key(x):
    r=x[1]; return (-(r['ret']-r['staked']), x[0].endswith('.team'), -(r['lh']/r['lt'] if r['lt'] else 0))
for i,(w,r) in enumerate(sorted(rows.items(),key=key),1):
    settled=r['won']+r['lost']; pl=r['ret']-r['staked']
    be_v=(sum(1/o for o in r['odds'])/len(r['odds'])) if r['odds'] else None
    be=f"{100*be_v:.0f}%" if be_v else "-"
    beat="-" if not settled else ("YES" if r['won']/settled>be_v else "not yet")
    bal=1000+TOPUP.get(w,0)+pl+SIDE.get(w,0)-PAY['swept'].get(w,0)-r['held']; bust=" (BUST)" if bal+r['held']<1 else ""
    out.append(f"| {i} | {name(w)} | {r['room'].upper()} | ${bal:.2f}{bust} | ${r['held']:.2f} | {r['n']} | {r['won']}-{r['lost']} | {(100*r['won']/settled if settled else 0):.0f}% | {be} | {beat} | {r['lh']}/{r['lt']} | {'+' if pl>=0 else '-'}${abs(pl):.2f} | {(100*pl/r['staked'] if r['staked'] else 0):+.0f}% | ${PAY['pay_packets'].get(w,0):.2f} |")
out+=["","## Calibration (are their hit estimates honest?)","","Expected leg hits (from their own est. %) vs actual. A Brier score under 0.20 is good, and lower is better. Over-confident analysts hit fewer legs than they expected.","","| Analyst | Legs | Expected hits | Actual hits | Brier |","|---|---|---|---|---|"]
for w,r in rows.items():
    if r.get('brier'): out.append(f"| {name(w)} | {r['lt']} | {sum(r['exp']):.1f} | {r['lh']} | {sum(r['brier'])/len(r['brier']):.3f} |")
out+=["","Break-even % is the hit rate you need at your average price (the average of 1/odds; @1.50 needs 67%, @3.00 needs 33%). Short prices are fine: what matters is beating your own break-even. Leg hit rate is the fairest early signal. Slate results swing a lot on small samples (Matej's rule: no conclusions before about 30 slates each)."]
ROOMS=["nfl","nba","tennis","nrl","mlb","nhl","cricket","racing","ufc","soccer"]
from datetime import datetime, timedelta, timezone
now=datetime.now(timezone.utc)
def agg(bets):
    dep={}
    for b in bets:
        d=dep.setdefault(b['room'],dict(staked=0.0,ret=0.0,won=0,lost=0,odds=[],n=0)); d['n']+=1
        if b['status'] in('won','lost'):
            d['staked']+=b['stake']; d['ret']+=b.get('returned') or 0; d[b['status']]+=1; d['odds'].append(b.get('actual_price') or b['est_price'])
    return dep
def roi(d): return (d['ret']-d['staked'])/d['staked'] if d['staked'] else 0
def line(i,k,d):
    st=d['won']+d['lost']; pl=d['ret']-d['staked']
    be=f"{100*sum(1/o for o in d['odds'])/len(d['odds']):.0f}%" if d['odds'] else "-"
    return f"| {i} | {k.upper()} | {d['n']} | {d['won']}-{d['lost']} | {(100*d['won']/st if st else 0):.0f}% | {be} | {100*roi(d):+.0f}% | {'+' if pl>=0 else '-'}${abs(pl):.2f} |"
H2="| # | Room | Bets | Won-Lost | Hit % | Break-even % | ROI | P/L |"; SEP="|---|---|---|---|---|---|---|---|"
week=[b for b in B if datetime.fromisoformat(b['logged_at'].replace('Z','+00:00'))>=now-timedelta(days=7)]
dw=agg(week); act=sorted([k for k in dw if dw[k]['n']],key=lambda k:-roi(dw[k]))
out+=["","## Departments: current week (in-season rooms only, ranked by ROI)","","Only rooms with games and bets in the last 7 days are ranked, so it's fair (Cap's rule). Ranked by ROI, not raw dollars.","",H2,SEP]
out+=[line(i,k,dw[k]) for i,k in enumerate(act,1)] or ["| - | none yet | | | | | | |"]
dy=agg(B); allr=sorted(ROOMS,key=lambda k:-roi(dy.get(k,dict(staked=0,ret=0))))
out+=["","## Departments: full-year standings (every room, all season long)","","Every room is on the table all year. Off-season rooms sit at 0 until their season starts. Ranked by ROI.","",H2,SEP]
z=dict(staked=0.0,ret=0.0,won=0,lost=0,odds=[],n=0)
out+=[line(i,k,dy.get(k,z)) for i,k in enumerate(allr,1)]
out+=["","Cap checks these tables. The directors of lagging rooms should be ready to explain what's going on."]
open(os.path.join(H,'leaderboard.md'),'w').write("\n".join(out)+"\n")
print("\n".join(out))
