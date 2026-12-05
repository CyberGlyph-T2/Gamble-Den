"""The Den's community engine. Builds crew/LIFE.md every run: the next 14 days of office life, plus Kiko's mood board.
 - Birthdays (den.json) with ages turning, party waves, who organises (Grace; Kiko runs Grace's)
 - Retirement countdowns inside 2 years
 - Weekly rituals: Mon Grace x Kiko check-in, Mon/Wed/Fri Cody x Gus mentoring, Thu Den Quiz Night,
   Fri Friday Arvo Drinks (alcohol-free option on tap), Sat break-room FIFA/2K ladder, Sun Tash's analyst ranking
 - Slate locks and settles from the ledger (pending bets)
 - Mood board: everyone's morale bar; anyone at 5 or below gets a Kiko check-in suggestion and Grace is told;
   anyone at 9+ gets a 'spread it' suggestion (pair them with a low-morale colleague they get on with)
 - Friendship watch: pairs at -3 or worse (Grace keeps an eye), and the closest pairs (for party seating)
Every item is a PROMPT for the hourly run, not a script: agents decide what they actually say and do.
  python3 crew/life.py [YYYY-MM-DD]"""
import json,os,sys,datetime as dt
H=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(f"{H}/den.json")); today=dt.date.fromisoformat(sys.argv[1]) if len(sys.argv)>1 else dt.date.today()
mor=d['morale']['now']; LV=d['friendship']['levels']
def nm(k): return k.split('.')[1].capitalize()
RIT={0:["13:00 Grace × Kiko weekly check-in (front desk): what the bar's been hearing","19:00 Cody × Gus mentoring: staking"],
     2:["19:00 Cody × Gus mentoring: model lab"],
     3:["20:00 **Den Quiz Night** in the break room: mixed-room teams of 4 drawn from a hat (Kiko draws, Tash hosts). Sport + general knowledge. Winner gets the pink trophy for a week"],
     4:["17:00 **Friday Arvo Drinks** at Kiko's bar (alcohol-free on tap, nobody's pushed)","19:00 Cody × Gus mentoring: journal","Cilla's weekly P&L memo"],
     5:["Break-room **FIFA/2K ladder** night: challenge someone from another room, results on the corkboard"],
     6:["21:00 Tash's **weekly analyst ranking** + room tables (ledger.py)"]}
ev=[]
for i in range(14):
    day=today+dt.timedelta(days=i); md=day.strftime('%m-%d'); items=[]
    for b in d['birthdays']:
        if b['date']==md:
            age=b.get('age');  turning=(age+1) if age and i>0 else age
            org="Kiko" if b['who']=='lobby.grace' else "Grace"
            items.append(f"🎂 **{nm(b['who'])}'s birthday** (turning {turning}). {b.get('note','')}. Organised by {org}. Two waves so no room is empty")
    items+=RIT.get(day.weekday(),[])
    if items: ev.append((day,items))
L=[f"# Den life: the next 14 days (from {today:%a %d %b %Y})\n","Prompts for the hourly runs. Agents choose what they actually do; nothing here is forced.\n"]
for day,items in ev:
    L.append(f"\n### {day:%a %d %b}"); L+= [f"- {x}" for x in items]
B=json.load(open(f"{H}/ledger/bets.json"))['bets']; pend=[b for b in B if b['status']=='pending']
if pend:
    L.append("\n## Bets waiting to settle"); L+=[f"- {b['id']} ({nm(b['who']) if '.' in b['who'] else b['who']}, ${b['stake']} @ {b['est_price']}): lock {b.get('lock','?')}" for b in pend]
L.append("\n## Retirement watch (inside 2 years)")
for b in d['birthdays']:
    r=b.get('retires_in')
    if r and r-today.year<=2: L.append(f"- {nm(b['who'])} retires in {r}. Tash shortlists, Cap hires. Plan the farewell")
L.append("\n## Kiko's mood board\n| Who | Morale | Kiko's move |\n|---|---|---|")
low=any(v<=5 for v in mor.values())
for k,v in sorted(mor.items(),key=lambda x:x[1]):
    mv="check in quietly; tell Grace" if v<=5 else ("spread it: pair with someone low" if v>=9 and low else "")
    L.append(f"| {nm(k)} ({k.split('.')[0]}) | {'█'*v}{'░'*(10-v)} {v}/10 | {mv} |")
pairs=sorted(d['cross_room'],key=lambda x:x['score'])
L.append("\n## Friendship watch")
bad=[p for p in pairs if p['score']<=-3]
L.append("- Grace keeps an eye on: "+(", ".join(f"{nm(p['a'])}–{nm(p['b'])} ({LV[str(p['score'])]})" for p in bad) or "nobody at Rivals or worse. Healthy office."))
L.append("- Closest pairs (sit them together at parties): "+", ".join(f"{nm(p['a'])}–{nm(p['b'])} ({LV[str(p['score'])]})" for p in pairs[::-1][:6]))
open(f"{H}/LIFE.md",'w').write("\n".join(L)+"\n"); print("\n".join(L[:40]))
