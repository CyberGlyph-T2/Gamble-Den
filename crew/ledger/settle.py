"""Settle bets from real box-score stats (Cilla's tool). No guessing: feed it the real numbers.
Usage: python3 crew/ledger/settle.py stats.json
stats.json = {"Jayson Tatum": {"Points": 31, "Rebounds": 7, "Assists": 5, "Made Threes": 3, "played": true}, ...}
Leg milestone text like "20+ Points", "To Score 20+ Points", "To Record 6+ Rebounds", "30+ Pts+Reb+Ast" is parsed automatically.
A player with played=false (or missing minutes) makes that leg VOID: it drops out, and the price is divided by that leg's est. price (1/est_hit, shaded).
Only bets whose every leg has stats get settled. Others stay pending. Then run ledger.py."""
import json, re, sys, os
H=os.path.dirname(os.path.abspath(__file__))
stats=json.load(open(sys.argv[1]))
p=os.path.join(H,'bets.json'); d=json.load(open(p))
ALIAS={"points":"Points","pts":"Points","rebounds":"Rebounds","reb":"Rebounds","assists":"Assists","ast":"Assists","made threes":"Made Threes","threes":"Made Threes","3pm":"Made Threes","blocks":"Blocks","steals":"Steals"}
def need(ms):
    m=re.search(r"(\d+)\+\s*(.+)$",ms); n=int(m.group(1)); stat=m.group(2).strip().lower()
    return n,stat
def actual(pl,stat):
    s=stats.get(pl)
    if s is None: return None
    if s.get('played') is False: return 'void'
    if 'pts+reb+ast' in stat or stat=='pra': return s.get('Points',0)+s.get('Rebounds',0)+s.get('Assists',0)
    key=ALIAS.get(stat,stat.title())
    return s.get(key)
changed=0
for b in d['bets']:
    if b['status']!='pending': continue
    res=[]
    for l in b['legs']:
        if b['room'] in ('racing','ufc') or not re.search(r"\d+\+",l['milestone']): res=None; break  # settled by hand from official results
        n,stat=need(l['milestone']); a=actual(l['player'],stat)
        if a is None: res=None; break
        res.append(('void',None) if a=='void' else (('hit' if a>=n else 'miss'),a))
    if res is None: continue
    price=b.get('actual_price') or b['est_price']
    for l,(r,a) in zip(b['legs'],res):
        l['result']=r; l['actual']=a
        if r=='void': price=price/max(1.01,(1/max(l.get('est_hit',0.5),0.01))*0.9)
    live=[r for r,_ in res if r!='void']
    if not live: b['status']='void'; b['returned']=b['stake']
    elif all(r=='hit' for r in live): b['status']='won'; b['returned']=round(b['stake']*max(1.0,price),2)
    else: b['status']='lost'; b['returned']=0
    b['settled_price']=round(price,2); b['settled_at']=__import__('datetime').datetime.utcnow().strftime('%Y-%m-%dT%H:%M:00Z'); changed+=1
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print("settled",changed)
