"""Cilla's Sunday-night sweep (Pay & Profit model, Cap-approved 6 Dec).
  python3 crew/ledger/sweep.py [--breach room.name,room.name] [--dry]
For each bankroll: realised = 1000 + top-ups + settled P/L - already swept (the side book is excluded).
Base = high-water mark (starts at 1000, plus top-ups). Excess above base: 40% to the pay packet, 40% to the company, 20% stays (the new HWM = base + 20%).
Room banks (room.team): 50% to the company, 50% split evenly across that room's staff pay packets. The whole excess is swept and the HWM stays.
Breach = no pay-packet share for that agent this week (their 40% goes to the company instead)."""
import json,os,sys,datetime
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.dirname(H)
P=os.path.join(H,"payroll.json"); pr=json.load(open(P)); S=pr["split"]
bets=json.load(open(os.path.join(H,"bets.json")))["bets"]
tr=json.load(open(os.path.join(H,"treasury.json")))
staff=json.load(open(os.path.join(C,"staff.json")))
TOP={}
for t in tr["transactions"]:
    if t["kind"]=="topup": TOP[t["to"]]=TOP.get(t["to"],0)+t["amount"]
PL={}
for b in bets:
    if b["status"] in("won","lost","void"): PL[b["who"]]=PL.get(b["who"],0)+(b.get("returned") or 0)-b["stake"]
breach=set(); dry="--dry" in sys.argv
if "--breach" in sys.argv: breach=set(sys.argv[sys.argv.index("--breach")+1].split(","))
today=datetime.date.today().isoformat(); lines=[]; comp_total=0
for w,pl in sorted(PL.items()):
    real=1000+TOP.get(w,0)+pl-pr["swept"].get(w,0)
    base=pr["hwm"].get(w,1000)+TOP.get(w,0)
    ex=round(real-base,2)
    if ex<=0: lines.append((w,0,0,0)); continue
    if w.endswith(".team"):
        room=w.split(".")[0]; mates=[k for k in staff if k.startswith(room+".")]
        comp=round(ex*S["room_company"],2); share=round((ex-comp)/max(1,len(mates)),2)
        for m in mates: pr["pay_packets"][m]=round(pr["pay_packets"].get(m,0)+share,2)
        pr["swept"][w]=round(pr["swept"].get(w,0)+ex,2); lines.append((w,ex-comp,0,comp))
    else:
        pay=round(ex*S["pay"],2); keep=round(ex*S["keep"],2); comp=round(ex-pay-keep,2)
        if w in breach or w in set(pr.get('suspended',[])): comp+=pay; pay=0
        pr["pay_packets"][w]=round(pr["pay_packets"].get(w,0)+pay,2)
        pr["swept"][w]=round(pr["swept"].get(w,0)+pay+comp,2)
        pr["hwm"][w]=round(pr["hwm"].get(w,1000)+keep,2); lines.append((w,pay,keep,comp))
    comp_total+=comp
fl=pr.get("floor_weekly",0); sus=set(pr.get("suspended",[]))
nfloor=0
for k in staff:
    if k in sus: continue
    pr["pay_packets"][k]=round(pr["pay_packets"].get(k,0)+fl,2); nfloor+=1
print(f"family floor: ${fl} x {nfloor} staff (head office)")
lines=[l for l in lines if l[1] or l[3]]
for w in sus:
    if w in pr["pay_packets"]: pass
for w,p,k,c in lines: print(f"{w}: pay ${p:.2f} · stays ${k:.2f} · company ${c:.2f}")
print(f"company total ${comp_total:.2f}")
if not dry:
    pr["sweeps"].append({"date":today,"lines":[{"who":w,"pay":p,"keep":k,"company":c} for w,p,k,c in lines],"company":round(comp_total,2),"breach":sorted(breach)})
    json.dump(pr,open(P,"w"),indent=1,ensure_ascii=False)
    if comp_total>0:
        tr["transactions"].append({"date":today,"kind":"winshare","to":"treasury","amount":-round(comp_total,2),"gst":0,"why":"Sunday sweep: company's 40% of profits (50% of room banks)"})
        json.dump(tr,open(os.path.join(H,"treasury.json"),"w"),indent=1,ensure_ascii=False)
