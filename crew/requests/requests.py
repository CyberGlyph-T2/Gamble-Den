"""Staff requests box (Cap, 5 Dec: "allow them to make requests... coffee machine... I want to see what they want
and what I can do to make their time working for me better").
Path: agent → their director (backs it or not, with a reason) → Tash (adds her view) → Cap decides.
Statuses: raised · director_backed · director_declined · with_tash · questioned · with_cap · approved · built (drawn on the site) · declined · done.
HARD LIMITS (Cap, 5 Dec): decline on sight anything illegal, hacking or bypassing blocks, spending real money,
touching Cap's real life or accounts, contacting outsiders, in-play betting, or anything nefarious. See PLAYBOOK.
Tash's test (Cap, 5 Dec): before approving, does it help the den make money, or lift morale, to a reasonable extent?
If neither, she questions the asker ("why do you want this?") and decides on the answer.
Anything Cap approves becomes part of the den: it gets mentioned in the room from then on, and the site
thread can draw it (code-drawn pixel art, zero credits). Nothing here ever spends real money.
  python3 crew/requests/requests.py add <who> "<request>" "<why, in their voice>"
  python3 crew/requests/requests.py move <id> <status> "<note>"
  python3 crew/requests/requests.py render          → crew/requests/REQUESTS.md (Cap's inbox at the top)"""
import json,os,sys,datetime
H=os.path.dirname(os.path.abspath(__file__)); p=f"{H}/requests.json"
R=json.load(open(p)) if os.path.exists(p) else {"requests":[]}
nm=lambda k:k.split('.')[1].capitalize()
def save(): json.dump(R,open(p,"w"),indent=1,ensure_ascii=False)
cmd=sys.argv[1] if len(sys.argv)>1 else "render"
if cmd=="add":
    who,what,why=sys.argv[2:5]; i=f"REQ-{len(R['requests'])+1:03d}"
    R['requests'].append(dict(id=i,who=who,room=who.split('.')[0],what=what,why=why,status="raised",trail=[dict(status="raised",by=who,note=why,date=str(datetime.date.today()))])); save(); print(i)
elif cmd=="move":
    i,st,note=sys.argv[2:5]; r=next(x for x in R['requests'] if x['id']==i); r['status']=st; r['trail'].append(dict(status=st,note=note,date=str(datetime.date.today()))); save()
ORDER=["with_cap","with_tash","questioned","director_backed","raised","approved","built","done","director_declined","declined"]
L=["# Staff requests (the den's suggestion box)\n","Staff → director → Tash. Tash approves day-to-day things after asking: does it make us money, or lift morale? Big decisions (hiring, firing, transfers, promotions, real money) go to Cap. Approved perks become part of the den. Zero real money: these are in-world perks.\n"]
for st in ORDER:
    xs=[r for r in R['requests'] if r['status']==st]
    if not xs: continue
    L.append(f"\n## {'📥 Waiting on Cap' if st=='with_cap' else st.replace('_',' ').capitalize()}")
    for r in xs:
        L.append(f"- **{r['id']} · {nm(r['who'])} ({r['room']})**: {r['what']}. *\"{r['why']}\"*")
        for t in r['trail'][1:]: L.append(f"  - {t['status'].replace('_',' ')}: {t['note']}")
open(f"{H}/REQUESTS.md","w").write("\n".join(L)+"\n")
if cmd=="render": print("\n".join(L))
