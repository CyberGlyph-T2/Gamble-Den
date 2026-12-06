"""Who's where in the den RIGHT NOW (Cap, 6 Dec: "track them in real time... update the actual den").
python3 crew/presence.py  -> crew/presence.json. Run at the END of every hourly run (before the commit).
Optional crew/presence_overrides.json: {"until":"ISO time","people":{key:{room,spot,note}}} for events (parties, BBQ, team day).
Spots: desk (at their own seat), break (break room), visiting (another room; 'room' says which), home (off shift, hidden)."""
import json,os,datetime,random
from zoneinfo import ZoneInfo
H=os.path.dirname(os.path.abspath(__file__))
staff=json.load(open(os.path.join(H,"staff.json"))); hol=json.load(open(os.path.join(H,"holidays.json")))
rs=json.load(open(os.path.join(H,"ledger/room_status.json"))) if os.path.exists(os.path.join(H,"ledger/room_status.json")) else {}
now=datetime.datetime.now(ZoneInfo("Australia/Sydney")); h=now.hour; R=random.Random(now.strftime("%Y%m%d%H"))
SPORT=["nfl","nba","tennis","nrl","mlb","cricket","nhl","racing","ufc","soccer"]
# core working windows (Sydney hours) per room: US sports follow US game days
WIN={"nba":(5,16),"nhl":(6,16),"mlb":(5,15),"nfl":(14,25),"tennis":(9,21),"nrl":(9,19),"cricket":(9,21),"racing":(10,23),"ufc":(10,22),"soccer":(15,27),"pf":(8,18),"boardroom":(8,20)}
def inwin(room):
    a,b=WIN[room]; x=h if h>=a else h+24
    return a<=x<b
is_holiday=any(d["date"]==now.date().isoformat() for d in hol["days"])
P={}
for room in SPORT:
    ks=[k for k in staff if k.startswith(room+".")]
    if not ks: continue
    off=(rs.get(room,{}).get("state")=="off_season")
    if inwin(room) and not is_holiday:
        n_desk=len(ks) if not off else max(3,len(ks)-1)
        R.shuffle(ks); breaker=ks[0] if R.random()<0.6 else None
        for i,k in enumerate(ks):
            if k==breaker: P[k]={"room":"breakroom","spot":"break"}
            elif i<n_desk+ (1 if breaker else 0): P[k]={"room":room,"spot":"desk"}
            else: P[k]={"room":room,"spot":"home"}
    else:
        # one person always minds the room
        R.shuffle(ks); duty=ks[0]
        for k in ks: P[k]={"room":room,"spot":"desk" if k==duty else "home"}
        if not is_holiday and (h>=22 or h<6) and R.random()<0.3:
            other=R.choice([r for r in SPORT if r!=room]); P[duty]={"room":other,"spot":"visiting","note":"night-shift visit"}
# support + management
def put(k,room,spot="desk"):
    if k in staff: P[k]={"room":room,"spot":spot}
put("lobby.kiko","lobby" if 10<=h or h<1 else "lobby","desk" if (10<=h or h<1) else "home")
if "lobby.grace" in staff: P["lobby.grace"]={"room":"lobby" if 9<=h<12 else "pf","spot":"desk" if 9<=h<17 else "home"}
for k in [k for k in staff if k.endswith(".cilla")]: P[k]={"room":"pf","spot":"desk" if 8<=h<18 else "home"}
for k in [k for k in staff if k.startswith("boardroom.") and not k.endswith(".cilla")]: P[k]={"room":"boardroom","spot":"desk" if 8<=h<20 else "home"}
if "mlb.gus" in staff: P["mlb.gus"]={"room":"mlb","spot":"desk" if (now.weekday() in (0,2,4) and 18<=h<21) else "home"}
P["tash"]={"room":"boardroom","spot":"desk" if 8<=h<20 else "home"}
if is_holiday:
    for k,v in P.items():
        if v["spot"]!="home" and R.random()<0.7: P[k]={"room":"breakroom","spot":"break","note":"holiday party"}
# event overrides
op=os.path.join(H,"presence_overrides.json")
if os.path.exists(op):
    o=json.load(open(op))
    if o.get("until") and datetime.datetime.fromisoformat(o["until"])>now: P.update(o.get("people",{}))
json.dump({"updated":now.isoformat(timespec="minutes"),"sydney_hour":h,"holiday":is_holiday,"people":P},open(os.path.join(H,"presence.json"),"w"),indent=1)
from collections import Counter
print("presence:",dict(Counter(v["room"] for v in P.values() if v["spot"]!="home")))
