"""Two-year time-skip (Cap, 5 Dec: "simulate 2 years of them working together... just to boost this up").
Relationships, shared memories, in-jokes and grudges only. NO bets, picks, ledger, ages, dates or roster
changes: the calendar stays at today, everyone keeps their real age, and nobody retires or gets hired or fired.
Fair and reproducible (seeded). 104 weeks. Each week everyone has a few interactions, mostly with roommates
and sometimes across rooms (break room, parties, night shifts, comps). Who clicks comes only from the
character sheets: 'clicks'/'clashes', shared hobbies, shared or rival teams, same room, similar age, and
mentoring pairs. Scores move at most 1 per pair per week, stay within -5..+5, and drift back a little when
people don't see each other. Grudges can heal and friendships can sour, like real life.
Writes: den.json cross_room + <room>/memory.json relationships (score, note, timeskip history),
history/timeline.md, history/legends.md, and 'Moments I remember' in people/<me>/_me.md.
  python3 crew/history/timeskip.py"""
import json,os,re,random,glob
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rnd=random.Random("den-timeskip-2y")
d=json.load(open(f"{H}/den.json")); cards=json.load(open(f"{H}/sheets/_cards.json"))
C=json.load(open('/tmp/cands.json'))
FOLD={"nfl":"nfl-directors","nba":"nba-interviews","tennis":"tennis-interviews","nrl":"nrl-interviews","mlb":"mlb-interviews","nhl":"nhl-interviews","cricket":"cricket-interviews","racing":"racing-interviews","ufc":"ufc-interviews","soccer":"soccer-interviews","boardroom":"accountant-interviews","lobby":"hr-interviews"}
staff=sorted(set(d['morale']['now'])|{"boss.tash","mlb.gus"})
def nm(k): return {"jiwoo":"Ji-woo","remy":"Rémy","lucia":"Lucía","marc":"Marc-André"}.get(k.split('.')[1],k.split('.')[1].capitalize())
def cand(w):
    r,s=w.split('.'); k=f"{FOLD.get(r)}/{s}"
    if k in C: return C[k]
    for kk,v in C.items():
        if kk.split('/')[1]==s: return v
    return {}
P={}
for w in staff:
    c=cand(w); card=cards.get(w,"")
    hob=[h.lower() for h in (c.get('hobbies') or [])]
    teams=[(t.get('t') if isinstance(t,dict) else str(t)) for t in (c.get('teams') or [])] or re.findall(r"Teams: ([^.]*)\.",card)[:1]
    age=next((b.get('age') for b in d['birthdays'] if b['who']==w),40)
    P[w]=dict(room=w.split('.')[0],hob=hob,teams=[t for t in teams if t],clicks=str(c.get('clicks','')),clashes=str(c.get('clashes','')),age=age or 40)
ROOMMATE={"boss":["boardroom"],"boardroom":["boss"],"lobby":[]}
def same(a,b): return P[a]['room']==P[b]['room'] or P[b]['room'] in ROOMMATE.get(P[a]['room'],[])
def mentions(txt,w): return nm(w).lower() in txt.lower()
RIVAL=[("Saints","Falcons"),("Celtics","Lakers"),("Knicks","Celtics"),("Arsenal","Tottenham"),("Rabbitohs","Roosters"),("Eels","Tigers"),("India","Pakistan"),("Australia","England"),("Canadiens","Maple Leafs"),("Cowboys","Eagles"),("Liverpool","Manchester United"),("Steelers","Ravens")]
def affinity(a,b):
    A,B=P[a],P[b]; s=0.0
    if mentions(A['clicks'],b) or mentions(B['clicks'],a): s+=1.6
    if mentions(A['clashes'],b) or mentions(B['clashes'],a): s-=1.6
    sh=len(set(A['hob'])&set(B['hob'])); s+=0.5*sh
    kw=lambda L:{x for h in L for x in re.findall(r"[a-z]{5,}",h)}
    s+=0.25*len(kw(A['hob'])&kw(B['hob']))
    ta=" ".join(A['teams']); tb=" ".join(B['teams'])
    if set(A['teams'])&set(B['teams']): s+=0.6
    for x,y in RIVAL:
        if (x in ta and y in tb) or (y in ta and x in tb): s-=0.5
    s-=0.012*abs(A['age']-B['age'])
    return s+rnd.gauss(0,0.45)   # chemistry nobody can predict
pairs={}
def key(a,b): return tuple(sorted((a,b)))
# seed with today's scores
for x in d['cross_room']: pairs[key(x['a'],x['b'])]=dict(score=x['score'],start=x['score'],hist=[])
for mf in glob.glob(f"{H}/*/memory.json"):
    room=mf.split('/')[-2]; m=json.load(open(mf))
    for x in m.get('relationships',[]):
        a=x['a'] if '.' in x['a'] else f"{room}.{x['a']}"; b=x['b'] if '.' in x['b'] else f"{room}.{x['b']}"
        if a in P and b in P: pairs[key(a,b)]=dict(score=x.get('score',0),start=x.get('score',0),hist=[])
AFF={}
MENT=[("mlb.gus","mlb.cody"),("nhl.marc","nhl.matty"),("nfl.priya","nfl.theo"),("nfl.earl","nfl.theo"),("nrl.raine","nrl.jarrah"),("tennis.lucia","tennis.yuki")]
def aff(a,b):
    k=key(a,b)
    if k not in AFF: AFF[k]=affinity(a,b)+(0.8 if k in [key(*m) for m in MENT] else 0)+(0.3 if same(a,b) else 0)+(0.9 if {a,b}=={"boss.tash","lobby.kiko"} else 0)
    return AFF[k]
EV_UP=["covered {b}'s shift when {b} was crook, no questions asked","backed {b} in a room argument, and {b} turned out to be right","shared a 2am pizza with {b} on the night desk","helped {b} rebuild a model that broke the night before a big slate","talked {b} down after a horror losing week","found out they both love {h}. They lost an hour to it in the break room","carpooled with {b} for a month while {b}'s car was in the shop","teamed up with {b} at quiz night and won the pink trophy","went to a game with {b} on a day off","sent {b} a meme at exactly the right moment","remembered {b}'s mum's name and asked after her","stayed late to help {b} hit a deadline"]
EV_DOWN=["argued with {b} over a call and it got personal","felt {b} took credit for their research","clashed with {b} over the office aircon. It got petty","got sledged by {b} after a bad week and didn't laugh","{b} ate their clearly labelled lunch from the fridge","fell out with {b} over a fantasy trade","felt {b} talked over them in a meeting, twice","bickered with {b} about {t}, and neither backed down"]
EV_MEND=["finally cleared the air with {b} over a beer (lemon squash for some)","apologised to {b}, properly","laughed with {b} about the old fight. Water under the bridge"]
weeks=104; events=[]
for wk in range(weeks):
    mon=f"Y{wk//52+1} M{(wk%52)*12//52+1}"
    for a in staff:
        for _ in range(2):
            pool=[b for b in staff if b!=a and (same(a,b) if rnd.random()<0.7 else not same(a,b))]
            if not pool: continue
            b=rnd.choice(pool); k=key(a,b); pr=pairs.setdefault(k,dict(score=0,start=0,hist=[]))
            if pr.get('wk')==wk: continue
            pr['wk']=wk
            p_up=0.5+0.18*aff(a,b)-0.04*pr['score']   # strong friendships plateau, grudges can soften
            r=rnd.random()
            if r<0.10:   # most interactions don't move anything
                pass
            if rnd.random()<0.22:
                if rnd.random()<p_up:
                    if pr['score']<0 and rnd.random()<0.5: t=rnd.choice(EV_MEND)
                    else: t=rnd.choice(EV_UP)
                    ch=1
                else: t=rnd.choice(EV_DOWN); ch=-1
                new=max(-5,min(5,pr['score']+ch))
                if new!=pr['score']:
                    sh=sorted(set(P[a]['hob'])&set(P[b]['hob'])) or P[b]['hob'] or ["footy"]
                    txt=t.format(b=nm(b),h=sh[0],t=(P[b]['teams'] or ["sport"])[0])
                    pr['score']=new; pr['hist'].append(dict(when=mon,change=ch,why=f"{nm(a)} {txt}"))
                    events.append((wk,mon,a,b,ch,new,txt))
    if wk%26==25:   # people who don't see each other drift a little toward 0
        for k,pr in pairs.items():
            if not same(*k) and pr['score']!=0 and rnd.random()<0.25: pr['score']-=1 if pr['score']>0 else -1
LV=d['friendship']['levels']
def note(k,pr):
    a,b=k; h=pr['hist']
    lv=LV[str(pr['score'])]
    best=[x['why'] for x in h if x['change']>0][-2:]; worst=[x['why'] for x in h if x['change']<0][-1:]
    bits=[]
    if best: bits.append("Good times: "+"; ".join(best)+".")
    if worst: bits.append("Rough patch: "+worst[0]+".")
    return f"{lv} after two years. "+" ".join(bits) if bits else f"{lv}. Two years of nodding in the corridor."
# write back
crk={key(x['a'],x['b']):x for x in d['cross_room']}
for k,pr in pairs.items():
    if not pr['hist'] and k not in crk: continue
    a,b=k
    if same(a,b) and P[a]['room']==P[b]['room'] and P[a]['room'] not in("lobby","boss","boardroom"): continue
    x=crk.get(k)
    if not x: x={"a":a,"b":b,"score":0,"note":"","history":[]}; d['cross_room'].append(x); crk[k]=x
    x['score']=pr['score']; x['note']=note(k,pr) if pr['hist'] else x.get('note','')
    x.setdefault('history',[]).extend([{"date":f"timeskip {e['when']}","change":e['change'],"why":e['why']} for e in pr['hist'][-6:]])
json.dump(d,open(f"{H}/den.json","w"),indent=1,ensure_ascii=False)
for mf in glob.glob(f"{H}/*/memory.json"):
    room=mf.split('/')[-2]; m=json.load(open(mf)); rel={}
    for x in m.get('relationships',[]):
        rel[key(x['a'] if '.' in x['a'] else f"{room}.{x['a']}", x['b'] if '.' in x['b'] else f"{room}.{x['b']}")]=x
    for k,pr in pairs.items():
        a,b=k
        if P[a]['room']==room and P[b]['room']==room:
            x=rel.get(k) or {"a":a.split('.')[1],"b":b.split('.')[1],"score":0,"note":""}
            x['score']=pr['score']; x['note']=note(k,pr) if pr['hist'] else x.get('note',''); x['timeskip']=[e for e in pr['hist'][-6:]]
            rel[k]=x
    m['relationships']=list(rel.values()); m.setdefault('running_jokes',[])
    json.dump(m,open(mf,"w"),indent=1,ensure_ascii=False)
# timeline + legends
by={}
for e in events: by.setdefault(e[1],[]).append(e)
T=["# The two-year time-skip: timeline\n","The story: the crews have worked together since late 2024 and made plenty of picks along the way (results unremarkable, nobody remembers them). The real ledger starts fresh today. Relationships only. No bets, no picks, no dates or ages changed. Seeded and reproducible (`history/timeskip.py`). Y1 M1 is the first month the crews worked together, and Y2 M12 is the month before now.\n"]
for mon,es in by.items():
    big=sorted(es,key=lambda e:-abs(e[5]))[:4]
    T.append(f"\n### {mon}"); T+= [f"- {nm(a)} {txt} ({'↑' if ch>0 else '↓'} now {LV[str(new)]})" for _,_,a,b,ch,new,txt in big]
open(f"{H}/history/timeline.md","w").write("\n".join(T)+"\n")
fin=sorted(pairs.items(),key=lambda kv:-kv[1]['score'])
G=["# Den legends after two years\n","## Best friends and close mates"]
G+=[f"- **{nm(a)} & {nm(b)}**: {LV[str(p['score'])]} ({p['score']:+d}), up from {p['start']:+d}" for (a,b),p in fin if p['score']>=4][:20]
G+=["\n## Rivalries, frost and bad blood"]+[f"- **{nm(a)} & {nm(b)}**: {LV[str(p['score'])]} ({p['score']:+d}). {next((h['why'] for h in p['hist'][::-1] if h['change']<0),'')}" for (a,b),p in fin[::-1] if p['score']<=-2][:15]
G+=["\n## Biggest turnarounds"]+[f"- **{nm(a)} & {nm(b)}**: {p['start']:+d} → {p['score']:+d}" for (a,b),p in sorted(pairs.items(),key=lambda kv:-abs(kv[1]['score']-kv[1]['start']))[:10]]
open(f"{H}/history/legends.md","w").write("\n".join(G)+"\n")
# memories in _me.md
for w in staff:
    p=f"{H}/people/{w}/_me.md"
    if not os.path.exists(p): continue
    mine=[e for e in events if w in (e[2],e[3])]
    top=sorted(mine,key=lambda e:-abs(e[5]))[:5]
    s=open(p).read()
    if "## Two years together" in s: continue
    lines=["","## Two years together (time-skip memories)"]
    for _,mon,a,b,ch,new,txt in sorted(top):
        lines.append(f"- {mon}: "+(f"I {txt}." if a==w else f"{nm(a)} "+txt.replace(nm(w)+"'s","my").replace("felt "+nm(w),"felt I").replace(nm(w)+" turned","I turned").replace(nm(w)+" was","I was").replace(nm(w),"me")+"."))
    open(p,"w").write(s.rstrip()+"\n"+"\n".join(lines)+"\n")
dist={}
for p in pairs.values(): dist[p['score']]=dist.get(p['score'],0)+1
print("events",len(events),"pairs",len(pairs),"dist",dict(sorted(dist.items())))
