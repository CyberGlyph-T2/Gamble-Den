"""Cilla's Sunday sweep, pay model v3 profit-first (Cap-approved 6 Dec 2026).
  python3 crew/ledger/sweep.py [--breach room.name,...] [--dry]
Run at the Sunday 11pm run AFTER all settlements and after trust.py + mgmt.py. Then run ledger.py and books.py.
(1) Wages into pay packets (managers' 25% at risk: management score 55+; support staff: KPI not in kpi_missed). Paid from the treasury.
(2) Every bankroll's realised balance above its capital base is swept back to the treasury.
(3) Floor net P/L since the last sweep > 0: 20% is shared among bettors with a positive sweep (pro rata), and 5% among managers by (score - 55). Paid from the treasury.
Losing week: no commission. Bankrolls below base stay below until the monthly capital reset (People & Finance)."""
import json,os,sys,datetime
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.dirname(H)
P=os.path.join(H,"payroll.json"); pr=json.load(open(P))
B=json.load(open(os.path.join(H,"bets.json")))["bets"]; TP=os.path.join(H,"treasury.json"); tr=json.load(open(TP))
MG=json.load(open(os.path.join(H,"mgmt.json"))) if os.path.exists(os.path.join(H,"mgmt.json")) else {"directors":{},"floor_heads":{},"tash":{}}
dry="--dry" in sys.argv; breach=set(sys.argv[sys.argv.index("--breach")+1].split(",")) if "--breach" in sys.argv else set()
sus=set(pr.get("suspended",[])); today=datetime.date.today().isoformat()
TOP={}
for t in tr["transactions"]:
    if t["kind"]=="topup": TOP[t["to"]]=TOP.get(t["to"],0)+t["amount"]
PL={}
for b in B:
    if b["status"] in("won","lost","void"): PL[b["who"]]=PL.get(b["who"],0)+(b.get("returned") or 0)-b["stake"]
def score(w):
    if w in MG["directors"]: return MG["directors"][w]["score"]
    if w in MG["floor_heads"]: return MG["floor_heads"][w]["score"]
    if w=="tash": return MG["tash"].get("score",60)
    return None
lines=[]; wages_total=0
# (1) wages
for w,v in pr["wages"].items():
    if w in sus: continue
    pay=v["wage"]
    if v["at_risk"]:
        sc=score(w); ok=(sc is None and w not in pr.get("kpi_missed",[])) or (sc is not None and sc>=55)
        if not ok: pay=round(v["wage"]*(1-v["at_risk"]),2)
    pr["pay_packets"][w]=round(pr["pay_packets"].get(w,0)+pay,2); wages_total+=pay
# (2) sweep excess above base
floor_net=0; pos={}
for w,base in pr["base"].items():
    real=1000+TOP.get(w,0)+PL.get(w,0)-pr["swept"].get(w,0)
    net_since=PL.get(w,0)-pr["last_sweep_pl"].get(w,0); floor_net+=net_since
    pr["last_sweep_pl"][w]=PL.get(w,0)
    ex=round(real-base,2)
    if ex>0:
        pr["swept"][w]=round(pr["swept"].get(w,0)+ex,2)
        if not w.endswith(".team") and w not in breach and w not in sus: pos[w]=ex
        lines.append((w,ex))
keep=pr.get("keep_excess_once",{}); kept={}
for w,e in lines:
    if w in keep: kept[w]=e; pr["pay_packets"][w]=round(pr["pay_packets"].get(w,0)+e,2)
swept_total=sum(e for w,e in lines if w not in kept)
# (3) commission
comm={}; mgr={}
if floor_net>0:
    pool_b=pr["pool"]["bettors"]*floor_net; tot=sum(pos.values())
    for w,e in pos.items(): comm[w]=round(pool_b*e/tot,2)
    pool_m=pr["pool"]["managers"]*floor_net
    wts={w:max(0,(score(w) or 0)-55) for w in pr["wages"] if score(w) is not None and w not in sus}
    tw=sum(wts.values())
    if tw>0:
        for w,x in wts.items():
            if x>0: mgr[w]=round(pool_m*x/tw,2)
for d in (comm,mgr):
    for w,a in d.items(): pr["pay_packets"][w]=round(pr["pay_packets"].get(w,0)+a,2)
paid_comm=sum(comm.values())+sum(mgr.values())
print(f"wages ${wages_total:,.2f} | swept to treasury ${swept_total:,.2f} | floor net this week ${floor_net:,.2f} | commission ${sum(comm.values()):,.2f} + managers ${sum(mgr.values()):,.2f}")
for w,e in lines: print(f"  {'KEPT (Cap bonus)' if w in kept else 'swept'} {w}: ${e:,.2f}" + (f" → commission ${comm[w]:,.2f}" if w in comm else ""))
for w,a in mgr.items(): print(f"  manager pool {w}: ${a:,.2f}")
print(f"company net this sweep: ${swept_total-wages_total-paid_comm:,.2f}")
if not dry:
    for w in kept: keep.pop(w,None)
if not dry:
    pr["sweeps"].append({"date":today,"model":"v3","wages":round(wages_total,2),"swept":round(swept_total,2),"floor_net":round(floor_net,2),"commission":comm,"manager_pool":mgr,"breach":sorted(breach),"kept_bonus":kept})
    json.dump(pr,open(P,"w"),indent=1,ensure_ascii=False)
    tr["transactions"].append({"date":today,"kind":"wages","to":"payroll","amount":round(wages_total,2),"gst":0,"why":"Weekly wages (v3)"})
    if swept_total: tr["transactions"].append({"date":today,"kind":"sweep","to":"treasury","amount":-round(swept_total,2),"gst":0,"why":"Bankroll profits above base swept back"})
    if kept: tr["transactions"].append({"date":today,"kind":"note","to":"payroll","amount":0,"gst":0,"why":"Cap's first-payday thumbs up: "+", ".join(f"{w} keeps ${e:,.2f}" for w,e in kept.items())})
    if paid_comm: tr["transactions"].append({"date":today,"kind":"commission","to":"payroll","amount":round(paid_comm,2),"gst":0,"why":"Commission pool (20% bettors, 5% managers) from floor net profit"})
    json.dump(tr,open(TP,"w"),indent=1,ensure_ascii=False)
