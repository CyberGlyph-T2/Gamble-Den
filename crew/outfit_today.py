"""6am Sydney daily outfit pick (Cap, 6 Dec). Run at the hourly run nearest 6am. Writes crew/outfit_today.json.
Each agent picks a wardrobe variant: game_day if their team or room has a game today, dressy for parties and events,
otherwise work or casual depending on personality and mood. Runs may override picks by hand to follow the story."""
import json,os,datetime,random
from zoneinfo import ZoneInfo
H=os.path.dirname(os.path.abspath(__file__)); s=json.load(open(os.path.join(H,"staff.json")))
den=json.load(open(os.path.join(H,"den.json"))); hol=json.load(open(os.path.join(H,"holidays.json")))
today=datetime.datetime.now(ZoneInfo("Australia/Sydney")).date(); R=random.Random(today.isoformat())
event=any(d["date"]==today.isoformat() for d in hol["days"]) or any(b.get("date")==today.strftime("%m-%d") for b in den.get("birthdays",[]))
B=json.load(open(os.path.join(H,"ledger/bets.json")))["bets"]
game_rooms={b["who"].split(".")[0] for b in B if b["status"]=="pending" and today.strftime("%Y%m%d") in b["id"]}
SAME={"racing.wazza","ufc.tank","nfl.earl"}  # creatures of habit
SEASON='christmas' if (today.month==12 and today.day<=26) else None
out={}
for k in list(s)+["tash"]:
    room=k.split(".")[0]
    if k in SAME: v="work"
    elif event: v="dressy" if R.random()<0.7 else "casual"
    elif room in game_rooms: v="game_day" if R.random()<0.75 else "work"
    else: v=R.choice(["work","work","casual"])
    if SEASON and v in ('work','casual') and k!='tash' and R.random()<0.6: v='seasonal'
    if SEASON and k=='tash' and R.random()<0.4: v='seasonal'
    out[k]=v
json.dump({"date":today.isoformat(),"season":SEASON,"event_day":event,"picks":out},open(os.path.join(H,"outfit_today.json"),"w"),indent=1)
from collections import Counter; print("outfits", today, dict(Counter(out.values())))
