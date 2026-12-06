"""Trust meter: python3 crew/ledger/trust.py  -> writes crew/ledger/trust.md and trust.json.
Replays every settled bet in bets.json in order against trust_rules.json. Pending bets are shown with whether they're within the meter."""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.dirname(H)
R=json.load(open(os.path.join(H,"trust_rules.json"))); B=json.load(open(os.path.join(H,"bets.json")))["bets"]
S=json.load(open(os.path.join(C,"staff.json")))
DIR={"nfl.remy","nba.zara","tennis.kwame","nrl.paddy","mlb.rafi","nhl.matty","cricket.marlon","racing.wazza","ufc.ray","soccer.luis"}
DEP={"nfl.priya","nba.gunnar","tennis.lucia","nrl.wei","mlb.naomi","nhl.marc","cricket.rahul","racing.ahmed","ufc.tank","soccer.jiwoo"}
def start(w): 
    o=R["start"]["overrides"]
    return o.get(w, R["start"]["director"] if w in DIR else R["start"]["deputy"] if w in DEP else R["start"]["analyst"])
def tier(p):
    for t in R["tiers"]:
        if p<=t["max_price"]: return t["tier"]
T={w:float(start(w)) for w in S if S[w].get("room") not in("lobby","boardroom")}
for b in sorted(B,key=lambda b:b.get("logged_at","")):
    w=b["who"]
    if w.endswith(".team") or w not in T or b["status"] not in("won","lost"): continue
    p=b.get("settled_price") or b["est_price"]; tr=tier(p)
    if b["status"]=="won": T[w]+=min(6,2+p/2)
    else: T[w]-=2+(tr-1)
    T[w]=max(0,min(100,T[w]))
def maxtier(t): return max(x["tier"] for x in R["tiers"] if t>=x["min_trust"])
rows=sorted(T.items(),key=lambda x:-x[1])
json.dump({w:round(t,1) for w,t in rows},open(os.path.join(H,"trust.json"),"w"),indent=1)
L=["# Trust meter","","*Cap's rule: the crazier the bet, the more trust it needs. Wins raise trust, and losses cost more the crazier the bet was. Directors still sign off every slip. Rules: trust_rules.json.*","",
"| Agent | Room | Trust | Max tier | Max legs | Pending slips within meter? |","|---|---|---|---|---|---|"]
TL={t["tier"]:t["label"] for t in R["tiers"]}
for w,t in rows:
    pend=[b for b in B if b["who"]==w and b["status"]=="pending"]
    ok=", ".join(f"{b['id'].split('-')[-2][-4:]} T{tier(b['est_price'])}{'✓' if tier(b['est_price'])<=maxtier(t) and len(b['legs'])<=2+int(t)//15 else '✗ (grandfathered)'}" for b in pend) or "-"
    L.append(f"| {S[w]['name'].split('“')[-1].split('”')[0].split(' ')[0] if '“' not in S[w]['name'] else S[w]['name'].split('“')[1].split('”')[0]} | {w.split('.')[0].upper()} | {t:.0f} | {maxtier(t)} {TL[maxtier(t)]} | {2+int(t)//15} | {ok} |")
open(os.path.join(H,"trust.md"),"w").write("\n".join(L)+"\n"); print("trust ok",len(rows))
