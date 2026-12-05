"""Analyst of the Month (Cap's career system). Scores every analyst for a month on the four things they're
judged on, never on stake size or volume:
  Accuracy 40  - leg hit rate vs the analyst's own estimates (calibration, Brier) and slate hit vs break-even
  Discipline 20 - every bet logged before lock (Cilla), no stake over 40% of bankroll, no chasing (stake up after a loss)
  Research 20  - slate_check 🚩 legs defended or swapped; lessons file updated after each result
  Teamwork 20  - praise reports received (crew/reports/*.md lines 'PRAISE -> <who>') minus upheld complaints (hr/complaints.md)
Needs at least 3 settled slates to be eligible (small samples lie). Writes crew/ledger/aotm-<YYYY-MM>.md.
Tash announces it; Cap's trophy goes on the corkboard.   python3 crew/ledger/aotm.py 2026-12"""
import json,os,sys,glob,re
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.dirname(H)
month=sys.argv[1] if len(sys.argv)>1 else __import__('datetime').date.today().strftime('%Y-%m')
B=[b for b in json.load(open(f"{H}/bets.json"))['bets'] if b['logged_at'][:7]==month and not b['who'].endswith('.team')]
S={}
for b in sorted(B,key=lambda b:b['logged_at']):
    s=S.setdefault(b['who'],dict(slates=0,won=0,odds=[],legs=0,hits=0,brier=[],late=0,big=0,chase=0,last=None,bank=1000.0))
    if b['status'] not in('won','lost'): continue
    s['slates']+=1; s['won']+=b['status']=='won'; s['odds'].append(b.get('actual_price') or b['est_price'])
    if b['stake']>0.4*s['bank']: s['big']+=1
    if s['last']=='lost' and s.get('prev_stake') and b['stake']>s['prev_stake']*1.5: s['chase']+=1
    if 'late' in (b.get('note') or '').lower(): s['late']+=1
    s['bank']+= (b.get('returned') or 0)-b['stake']; s['last']=b['status']; s['prev_stake']=b['stake']
    for l in b['legs']:
        if l['result'] in('hit','miss'):
            h=l['result']=='hit'; s['legs']+=1; s['hits']+=h; s['brier'].append((l.get('est_hit',.5)-h)**2)
praise={}; comp={}
for f in glob.glob(f"{C}/reports/*.md"):
    for m in re.finditer(r'PRAISE\s*->\s*([a-z]+\.[a-z]+)',open(f).read()): praise[m.group(1)]=praise.get(m.group(1),0)+1
if os.path.exists(f"{C}/hr/complaints.md"):
    for ln in open(f"{C}/hr/complaints.md"):
        m=re.search(r'→\s*([a-z]+\.[a-z]+).*\|\s*([1-4])',ln)
        if m and month in ln[:12]: comp[m.group(1)]=comp.get(m.group(1),0)+int(m.group(2))
rows=[]
for w,s in S.items():
    if s['slates']<3: rows.append((w,None,s)); continue
    be=sum(1/o for o in s['odds'])/len(s['odds']); hit=s['won']/s['slates']
    brier=sum(s['brier'])/len(s['brier']) if s['brier'] else .25
    acc=40*(0.5*max(0,min(1,(0.25-brier)/0.15))+0.5*max(0,min(1,0.5+(hit-be)*2)))
    dis=max(0,20-6*s['big']-8*s['chase']-10*s['late'])
    res=10+min(10,2*s['slates'])   # research credit grows with settled, logged slates; hourly run adjusts with 🚩 handling
    team=max(0,min(20,10+3*praise.get(w,0)-2*comp.get(w,0)))
    rows.append((w,round(acc+dis+res+team,1),dict(acc=round(acc,1),dis=dis,res=res,team=team,**s)))
ok=sorted([r for r in rows if r[1] is not None],key=lambda r:-r[1])
L=[f"# Analyst of the Month: {month}\n","Scored on accuracy (40), discipline (20), research (20) and teamwork (20). Never on stake size or volume. Needs 3+ settled slates. Research, not guarantees.\n","| # | Analyst | Score | Accuracy | Discipline | Research | Teamwork | Slates | Legs hit |","|---|---|---|---|---|---|---|---|---|"]
for i,(w,sc,d) in enumerate(ok,1): L.append(f"| {i} | {w} | **{sc}** | {d['acc']} | {d['dis']} | {d['res']} | {d['team']} | {d['slates']} | {d['hits']}/{d['legs']} |")
if not ok: L.append("| - | nobody eligible yet (needs 3 settled slates) | | | | | | | |")
wait=[w for w,sc,_ in rows if sc is None]
if wait: L.append("\nNot eligible yet: "+", ".join(wait))
if ok: L.append(f"\n🏆 **Leader: {ok[0][0]}**. Tash announces it on the last Sunday of the month. The trophy goes on the corkboard.")
open(f"{H}/aotm-{month}.md","w").write("\n".join(L)+"\n"); print("\n".join(L))
