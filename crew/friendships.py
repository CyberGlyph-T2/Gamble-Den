"""Builds the friendship hierarchy board and morale bars.
Reads crew/den.json (cross_room, morale, friendship levels) and crew/<room>/memory.json (room relationships).
Writes crew/friendships.md and crew/friends.json. Run after every session that changes a score or morale."""
import json, os, glob
H=os.path.dirname(os.path.abspath(__file__))
den=json.load(open(os.path.join(H,'den.json')))
LV={int(k):v for k,v in den['friendship']['levels'].items()}
def bar(score,lo=-5,hi=5,n=10):
    f=round((score-lo)/(hi-lo)*n); return "█"*f+"░"*(n-f)
pairs=[]
for f in sorted(glob.glob(os.path.join(H,'*','memory.json'))):
    m=json.load(open(f)); room=m.get('room')
    for r in m.get('relationships',[]):
        a=r['a'] if '.' in r['a'] else f"{room}.{r['a']}"; b=r['b'] if '.' in r['b'] else f"{room}.{r['b']}"
        pairs.append(dict(a=a,b=b,score=r['score'],note=r.get('note',''),scope=room))
for r in den['cross_room']:
    pairs.append(dict(a=r['a'],b=r['b'],score=r['score'],note=r.get('note',''),scope='cross-room'))
NAMES={}
def nm(x): return NAMES.get(x, x.split('.')[1].capitalize().replace('Remy','Rémy').replace('Lucia','Lucía').replace('Jiwoo','Ji-woo'))
morale=den['morale']['now']
people=sorted(set(morale)|{p['a'] for p in pairs}|{p['b'] for p in pairs})
out=["# Friendship hierarchy and morale bars","","Built by `crew/friendships.py` from den.json and each room's memory. Scores run from -5 (Nemesis) to +5 (Best friends). They only move when something real happens.","",
 "Levels: "+" · ".join(f"{k:+d} {v}" for k,v in sorted(LV.items(),reverse=True)),"","## Top friendships in the den",""]
for p in sorted(pairs,key=lambda p:-p['score'])[:15]:
    if p['score']<=0: break
    out.append(f"- `{bar(p['score'])}` **{nm(p['a'])} & {nm(p['b'])}**: {LV[p['score']]} ({p['score']:+d}). {p['note']}")
out+=["","## Rivalries and frosty pairs",""]
for p in sorted(pairs,key=lambda p:p['score']):
    if p['score']>=0: break
    out.append(f"- `{bar(p['score'])}` **{nm(p['a'])} & {nm(p['b'])}**: {LV[p['score']]} ({p['score']:+d}). {p['note']}")
out+=["","## Morale bars (1 to 10)",""]
for who in sorted(morale,key=lambda w:(-morale[w],w)):
    out.append(f"- `{bar(morale[who],0,10)}` {morale[who]:>2} **{nm(who)}** ({who.split('.')[0]})")
out+=["","## Everyone's circle (best first)",""]
site={"levels":{str(k):v for k,v in LV.items()},"people":{}}
for who in people:
    mine=[]
    for p in pairs:
        if who in (p['a'],p['b']):
            o=p['b'] if p['a']==who else p['a']; mine.append((p['score'],o,p['note']))
    mine.sort(key=lambda x:-x[0])
    site["people"][who]={"name":nm(who),"morale":morale.get(who),"friends":[{"with":o,"name":nm(o),"score":s,"level":LV[s],"note":n} for s,o,n in mine]}
    if not mine: continue
    out.append(f"**{nm(who)}** ({who.split('.')[0]}, morale {morale.get(who,'?')}/10)")
    for s,o,n in mine: out.append(f"- `{bar(s)}` {LV[s]} with {nm(o)}")
    out.append("")
open(os.path.join(H,'friendships.md'),'w').write("\n".join(out)+"\n")
json.dump(site,open(os.path.join(H,'friends.json'),'w'),indent=1,ensure_ascii=False)
print(len(pairs),"pairs,",len(people),"people")
