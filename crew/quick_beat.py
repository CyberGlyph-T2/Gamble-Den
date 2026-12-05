"""Write a run's beats into room feeds in one go.
  python3 crew/quick_beat.py beats.json "<when label>"
beats.json = {"<room>": {"headline": "...", "lines": [["who","text"], ...], "append": false}, ...}
Archives conversations first and last, adds any missing speakers (from other feeds; "claude" = the maintenance bot,
"cap" = El Presidente), bumps session, sets postedAt=now and dripMinutes, then rebuilds the bundle and runs the health check.
With "append": true the lines are added after the existing chatter (same session) instead of starting a new one."""
import json,glob,datetime,subprocess,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
beats=json.load(open(sys.argv[1])); when=sys.argv[2] if len(sys.argv)>2 else ""
now=datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:00Z")
subprocess.run(["python3","archive_conversations.py"],capture_output=True)
allsp={"claude":{"id":"claude","name":"Claude","role":"Den maintenance (bot)","color":"#d9895b"},
       "cap":{"id":"cap","name":"El Presidente","role":"The boss of bosses","color":"#ffd54a"}}
for f in glob.glob("feeds/*.json"):
    for s in json.load(open(f))["speakers"]: allsp.setdefault(s["id"],s)
for room,b in beats.items():
    p=f"feeds/{room}.json"; d=json.load(open(p)); ids={s["id"] for s in d["speakers"]}
    for who,_ in b["lines"]:
        if who not in ids: d["speakers"].append(allsp[who]); ids.add(who)
    new=[{"who":w,"text":t} for w,t in b["lines"]]
    if b.get("append"): d["chatter"]+=new
    else: d["session"]=(d.get("session") or 0)+1; d["chatter"]=new
    if b.get("headline"): d["headline"]=b["headline"]
    if when: d["when"]=when
    d["postedAt"]=now; d["dripMinutes"]=max(3,60//max(1,len(new)))
    json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
subprocess.run(["python3","archive_conversations.py"],capture_output=True)
subprocess.run(["python3","build_feeds.py"],capture_output=True)
sys.exit(subprocess.run(["python3","healthcheck.py"]).returncode)
