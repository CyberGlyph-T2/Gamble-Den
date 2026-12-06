"""Creates crew/people/<me>/_me.md (an agent's own memory page) for anyone who doesn't have one yet.
Never overwrites: once it exists, the agent writes it in first person after each session.
Seeds it from what's actually on record: room relationships (<room>/memory.json), cross-room pairs (den.json),
birthday/retirement, morale, and their open threads (lessons file, mentoring, HR notes, comp entries).
  python3 crew/me_files.py"""
import json,os,glob
H=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(f"{H}/den.json")); LV=d['friendship']['levels']; cards=json.load(open(f"{H}/sheets/_cards.json"))
B={b['who']:b for b in d['birthdays']}; mor=d['morale']['now']
rel={}
def add(a,b,sc,note):
    rel.setdefault(a,[]).append((b,sc,note)); rel.setdefault(b,[]).append((a,sc,note))
for x in d['cross_room']: add(x['a'],x['b'],x['score'],x.get('note',''))
for mf in glob.glob(f"{H}/*/memory.json"):
    room=mf.split('/')[-2]
    try: m=json.load(open(mf))
    except Exception: continue
    for x in m.get('relationships',[]):
        a=x['a'] if '.' in x['a'] else f"{room}.{x['a']}"; b=x['b'] if '.' in x['b'] else f"{room}.{x['b']}"
        add(a,b,x.get('score',0),x.get('note',''))
def nm(k): return k.split('.')[1].capitalize()
made=0
for who in sorted(set(mor)|{"boss.tash","mlb.gus"}):
    p=f"{H}/people/{who}/_me.md"
    if os.path.exists(p) or not os.path.isdir(f"{H}/people/{who}"): continue
    card=cards.get(who,""); title=card.split('**')[1] if card.count('**')>=2 else nm(who)
    b=B.get(who,{})
    L=[f"# {title}: my memories","",f"*My own page. I read it before every session and write to it after, in first person. Only what really happened in a log goes here.*","",
       "## Me right now",f"- Morale: {mor.get(who,'?')}/10",f"- Birthday {b.get('date','?')} (age {b.get('age','?')}), retire {b.get('retires_in','?')}" if b else "- Birthday: see den.json",""]
    L.append("## How I feel about...")
    seen=set()
    for o,sc,note in sorted(rel.get(who,[]),key=lambda x:-abs(x[1])):
        if o in seen or o==who: continue
        seen.add(o); L.append(f"- **{nm(o)}** ({LV.get(str(sc),'?')}, {sc:+d}): {note}")
    if not seen: L.append("- Nobody yet. I've only just walked in.")
    L+=["","## My open threads"]
    lf=f"{H}/lessons/{who}.md"
    if os.path.exists(lf): L.append(f"- My lessons file: `crew/lessons/{who}.md` (reread before every slate)")
    if os.path.exists(f"{H}/mentoring/{who}.md"): L.append(f"- Mentoring log: `crew/mentoring/{who}.md`")
    hr=open(f"{H}/hr/complaints.md").read() if os.path.exists(f"{H}/hr/complaints.md") else ""
    if who in hr: L.append("- There's an HR note with my name on it (crew/hr/complaints.md). Grace says it's small. Is it?")
    L+=["- Thursday Quiz Night and the FIFA ladder are open. Do I want in?","","## Moments I remember","- (first person, dated, from real logs only)",""]
    open(p,"w").write("\n".join(L)); made+=1
print("created",made,"_me.md files")
