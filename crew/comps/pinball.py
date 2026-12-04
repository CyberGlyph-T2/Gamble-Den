"""Den Pinball Cup (Cap, 5 Dec: "a gaming comp on the pinball machine in my office... a little party").
Fair and reproducible: the seed is the date. Everyone plays a 3-ball qualifier, the top 16 go to a knockout
(1 v 16, 8 v 9 ...), and every match is one game, highest score wins. Skill nudges are small (±10%) and
come only from character sheets (reflexes, gamers, people who've played before). Luck dominates,
like real pinball. Usually two waves so no room is empty; the 5 Dec cup was one wave (Cap: no live sport on).
  python3 crew/comps/pinball.py 2026-12-05      → comps/pinball-<date>.json + comps/pinball-<date>.md"""
import json,os,random,sys,math
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.dirname(H)
date=sys.argv[1]; rnd=random.Random("pinball-"+date)
staff=sorted(json.load(open(f"{C}/den.json"))['morale']['now'])
staff=[s for s in staff if s!="boss.tash"]      # Tash referees with the house rules
NUDGE={"lobby.kiko":1.10,"nhl.matty":1.08,"racing.aiko":1.08,"mlb.cody":1.06,"ufc.carla":1.04,"nba.danny":1.04,"tennis.yuki":1.04,
       "nfl.earl":0.96,"nrl.raine":0.96,"mlb.gus":0.95,"ufc.tank":0.97}
def game(w): return int(rnd.lognormvariate(math.log(1_200_000),0.75)*NUDGE.get(w,1.0)/10)*10
q=sorted(((w,game(w)) for w in staff),key=lambda x:-x[1])
top=[w for w,_ in q[:16]]; rounds=[]; field=top
names=["Round of 16","Quarter-finals","Semi-finals","Final"]
while len(field)>1:
    pairs=[(field[i],field[-1-i]) for i in range(len(field)//2)]; res=[]; nxt=[]
    for a,b in pairs:
        sa,sb=game(a),game(b); w=a if sa>=sb else b; res.append((a,sa,b,sb,w)); nxt.append(w)
    rounds.append(res); field=nxt
champ=field[0]
nm=lambda k:k.split('.')[1].capitalize()
json.dump({"date":date,"qualifying":q,"rounds":rounds,"champion":champ},open(f"{H}/pinball-{date}.json","w"),indent=1)
L=[f"# Den Pinball Cup · {date} · Cap's office\n","Seeded by the date (reproducible). 3-ball qualifier, top 16 to a knockout, one game per match. Tash referees. Two waves so every room stays staffed.\n","## Qualifying"]
L+=[f"{i}. {nm(w)} ({w.split('.')[0]}) {s:,}"+(" ✅" if i<=16 else "") for i,(w,s) in enumerate(q,1)]
for n,res in zip(names[-len(rounds):],rounds):
    L.append(f"\n## {n}"); L+=[f"- {nm(a)} {sa:,} v {nm(b)} {sb:,} → **{nm(w)}**" for a,sa,b,sb,w in res]
L.append(f"\n🏆 **Champion: {nm(champ)} ({champ.split('.')[0]})**. Their name goes on the pinball machine's marquee until the next cup.")
open(f"{H}/pinball-{date}.md","w").write("\n".join(L)+"\n"); print("\n".join(L[3:8])); print("\n".join(L[-20:]))
