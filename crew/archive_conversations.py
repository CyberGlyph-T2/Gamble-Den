"""Permanently archives every feed's chatter (Cap: save every conversation, never delete).
Appends to crew/conversations/<room>/<YYYY-MM-DD>.md, one block per feed session. Safe to re-run (it skips blocks already archived).
Run in every session BEFORE overwriting a feed, and again after writing it."""
import json, os, glob
H=os.path.dirname(os.path.abspath(__file__))
for fp in sorted(glob.glob(os.path.join(H,'feeds','*.json'))):
    f=json.load(open(fp)); room=f.get('room',os.path.basename(fp)[:-5])
    when=(f.get('postedAt') or '2026-12-05')[:10]
    key=f"<!-- {room} session {f.get('session')} posted {f.get('postedAt')} -->"
    d=os.path.join(H,'conversations',room); os.makedirs(d,exist_ok=True)
    out=os.path.join(d,f"{when}.md")
    old=open(out).read() if os.path.exists(out) else f"# {room} conversations, {when}\n"
    if key in old: continue
    N={s['id']:s['name'] for s in f.get('speakers',[])}
    lines=[f"\n{key}",f"## {f.get('title','')} ({f.get('when','')})"]+[f"**{N.get(c['who'],c['who'])}:** {c['text']}" for c in f.get('chatter',[])]
    open(out,'w').write(old+"\n".join(lines)+"\n")
    print("archived",room,f.get('session'))
