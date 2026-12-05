"""Per-agent relationship folders (Cap's standing order).
crew/people/<agent-id>/<other-agent-id>.md holds how <agent> feels about <other>, plus EVERY conversation they were both in.
A conversation with 3+ people is copied into each participant's file for each other participant.
Run right after archive_conversations.py. It reads the current feeds and is safe to re-run (dedupes by block key).
Agents edit the '## How I feel' section by hand. This script only appends conversations."""
import json, os, glob
H=os.path.dirname(os.path.abspath(__file__))
den=json.load(open(os.path.join(H,'den.json')))
FULL={k.split('.')[1]:k for k in den['morale']['now']}
FULL.update({"tash":"boss.tash","kiko":"lobby.kiko","cilla":"boardroom.cilla"})
def full(short,room):
    return FULL.get(short) or f"{room}.{short}"
def nice(fid): return fid.split('.')[1].capitalize()
P=os.path.join(H,'people')
for fp in sorted(glob.glob(os.path.join(H,'feeds','*.json'))):
    f=json.load(open(fp)); room=f.get('room')
    key=f"<!-- {room} s{f.get('session')} {f.get('postedAt')} -->"
    N={s['id']:s['name'] for s in f.get('speakers',[])}
    ch=f.get('chatter',[])
    who=sorted({full(c['who'],room) for c in ch})
    if len(who)<2: continue
    block="\n".join([key,f"### {f.get('when','')}: {f.get('title','')} ({room}). Present: {', '.join(nice(w) for w in who)}"]+[f"- **{N.get(c['who'],c['who'])}:** {c['text']}" for c in ch])
    for a in who:
        for b in who:
            if a==b: continue
            d=os.path.join(P,a); os.makedirs(d,exist_ok=True)
            out=os.path.join(d,f"{b}.md")
            old=open(out).read() if os.path.exists(out) else f"# {nice(a)} about {nice(b)}\n\n## How I feel\n- (first impressions pending: write in first person)\n\n## Conversations we've been in together (newest last)\n"
            if key in old: continue
            open(out,'w').write(old+"\n"+block+"\n")
print("ok")
