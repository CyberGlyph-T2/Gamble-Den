"""Den Secret Santa 2026 (Cap, 6 Dec: "give the agents a secret santa").
Every staff member in den.json birthdays draws one colleague from a hat (seeded, so the draw is fair and repeatable).
Rules: nobody draws themselves. It's in-world only: a pretend $30 limit, nothing bought with real money, and within the den's hard limits.
Each giver picks a gift from the receiver's hobbies file (crew/hobbies/<who>.md), and may research it for real on free sites.
Draws stay SECRET in feeds and chats until the swap at the Christmas party (Wed 23 Dec, break room, two waves). Kiko runs the hat, and Grace keeps the list.
  python3 crew/comps/secret_santa.py draw   (once only; refuses to redraw)
  python3 crew/comps/secret_santa.py gift <giver> "<gift>" "<why, in their voice>"
  python3 crew/comps/secret_santa.py render  → comps/secret-santa-2026.md (public view: who has bought, never who for)"""
import json,os,random,sys,re
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.dirname(H); p=f"{H}/secret-santa-2026.json"
cmd=sys.argv[1] if len(sys.argv)>1 else "render"
if cmd=="draw":
    if os.path.exists(p): sys.exit("Already drawn. No redraws.")
    people=sorted(b['who'] for b in json.load(open(f"{C}/den.json"))['birthdays'])
    rng=random.Random("den-secret-santa-2026")
    while True:
        r=people[:]; rng.shuffle(r)
        if all(a!=b for a,b in zip(people,r)): break
    json.dump(dict(title="Den Secret Santa 2026",swap="Wed 23 Dec 2026, Christmas party, break room (two waves)",
        limit="$30 pretend (in-world, no real money)",host="lobby.kiko",keeper="lobby.grace",seed="den-secret-santa-2026",
        secret=True,pairs=[dict(giver=a,receiver=b,gift=None,why=None) for a,b in zip(people,r)]),open(p,"w"),indent=1,ensure_ascii=False)
    print(f"Drew {len(people)} names.")
D=json.load(open(p))
if cmd=="gift":
    g,gift,why=sys.argv[2:5]; x=next(x for x in D['pairs'] if x['giver']==g); x['gift'],x['why']=gift,why
    json.dump(D,open(p,"w"),indent=1,ensure_ascii=False)
nm=lambda k:k.split('.')[1].capitalize()
done=[x for x in D['pairs'] if x['gift']]
L=[f"# {D['title']}\n",f"Swap: **{D['swap']}**. Limit: {D['limit']}. Kiko holds the hat, Grace keeps the list. Pairs stay secret until the swap.\n",
   f"**Gifts sorted: {len(done)}/{len(D['pairs'])}**\n","| Giver | Gift bought? |","|---|---|"]
L+=[f"| {nm(x['giver'])} | {'🎁 yes' if x['gift'] else '…not yet'} |" for x in D['pairs']]
if not D['secret']: L+=["\n## The reveal"]+[f"- **{nm(x['giver'])} → {nm(x['receiver'])}**: {x['gift']}. *{x['why']}*" for x in D['pairs']]
open(f"{H}/secret-santa-2026.md","w").write("\n".join(L)+"\n")
