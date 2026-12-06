"""Den health scan (Cap, 5 Dec: "keep checking things, keep scanning, make sure everything's all good").
Run at the end of every hourly run, before committing:  python3 crew/healthcheck.py
Checks: every tracked JSON parses, every .py compiles, feed chatter only uses listed speakers,
ledger bet ids are unique and every bet has a blurb, requests have valid statuses.
Exit code 1 if anything is wrong, so fix it before pushing."""
import json,glob,os,subprocess,sys,py_compile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
bad=[]
for f in subprocess.run(["git","ls-files","*.json"],capture_output=True,text=True).stdout.split():
    try: json.load(open(f))
    except Exception as e: bad.append(f"json {f}: {e}")
for f in subprocess.run(["git","ls-files","*.py"],capture_output=True,text=True).stdout.split():
    try: py_compile.compile(f,doraise=True)
    except Exception as e: bad.append(f"py {f}: {e}")
for f in sorted(glob.glob("feeds/*.json")):
    d=json.load(open(f)); ids={s['id'] for s in d.get('speakers',[])}
    for k in ["room","title","speakers","chatter","postedAt"]:
        if k not in d: bad.append(f"feed {f}: missing {k}")
    u={c.get('who') for c in d.get('chatter',[])}-ids
    if u: bad.append(f"feed {f}: chatter from unlisted speakers {sorted(u)}")
b=json.load(open("ledger/bets.json")); bets=b if isinstance(b,list) else b.get("bets",[])
ids=[x.get("id") for x in bets]
for i in {i for i in ids if ids.count(i)>1}: bad.append(f"ledger: duplicate bet id {i}")
for x in bets:
    if not x.get("blurb"): bad.append(f"ledger: {x.get('id')} has no blurb")
OK={"raised","director_backed","director_declined","with_tash","questioned","with_cap","approved","built","declined","done"}
for r in json.load(open("requests/requests.json"))["requests"]:
    if r["status"] not in OK: bad.append(f"requests: {r['id']} bad status {r['status']}")
print("\n".join(bad) if bad else "✅ den healthy"); sys.exit(1 if bad else 0)
