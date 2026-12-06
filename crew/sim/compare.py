"""Monthly: compare reality with the frozen 6 Dec 2026 forecast. Appends to sim/tracking.md."""
import json,os,datetime
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.dirname(H)
f=json.load(open(os.path.join(H,"forecast-2026-12-06.json")))
sp=os.path.join(H,"forecast-2026-12-06-soft.json")
if os.path.exists(sp):
    for k,v in json.load(open(sp))["scenarios"].items(): f["scenarios"][k+" (fair-go)"]=v
tr=json.load(open(os.path.join(C,"ledger/treasury.json"))); B=json.load(open(os.path.join(C,"ledger/bets.json")))["bets"]
pr=json.load(open(os.path.join(C,"ledger/payroll.json"))); staff=json.load(open(os.path.join(C,"staff.json")))
T=tr["opening_balance"]-sum(t["amount"] for t in tr["transactions"])
TOP={}
for t in tr["transactions"]:
    if t["kind"]=="topup": TOP[t["to"]]=TOP.get(t["to"],0)+t["amount"]
PL={}; floor=0
for b in B:
    if b["status"] in("won","lost","void"):
        x=(b.get("returned") or 0)-b["stake"]; PL[b["who"]]=PL.get(b["who"],0)+x
        if not b["who"].endswith(".team"): floor+=x
banks=sum(1000+TOP.get(w,0)+PL.get(w,0)-pr["swept"].get(w,0) for w in pr["base"] if not w.endswith(".team"))
W=T+banks; heads=sum(1 for k in staff if k.split(".")[0] in ("nba","nfl","tennis","nrl","mlb","cricket","nhl","racing","ufc","soccer","cfb","afl","darts","golf"))
mo=datetime.date.today().strftime("%Y-%m")
rows=[]
for k,v in f["scenarios"].items():
    m=next((x for x in v["monthly"] if x["month"]==mo),v["monthly"][-1] if mo>v["monthly"][-1]["month"] else v["monthly"][0])
    inside="inside" if m["W_p10"]<=W<=m["W_p90"] else ("ABOVE" if W>m["W_p90"] else "BELOW")
    rows.append(f"| {k} | ${m['W_med']:,} (${m['W_p10']:,}-${m['W_p90']:,}) | {inside} | {m['heads_med']} | ${m['floor_cum_med']:,} |")
closest=min(f["scenarios"],key=lambda k:abs(next((x for x in f["scenarios"][k]["monthly"] if x["month"]==mo),f["scenarios"][k]["monthly"][0])["W_med"]-W))
out=[f"\n## {datetime.date.today()} check",f"Reality: company worth **${W:,.0f}** (treasury ${T:,.0f} + analyst bankrolls ${banks:,.0f}; room banks excluded, as in the forecast), floor P/L since start ${floor:,.0f}, {heads} bettors on staff.","",
"| Scenario | Forecast worth this month (10-90%) | Reality is | Headcount | Floor P/L (cum) |","|---|---|---|---|---|",*rows,"",f"Tracking closest to: **{closest}**."]
p=os.path.join(H,"tracking.md")
if not os.path.exists(p): open(p,"w").write("# Forecast vs reality\nFrozen forecast: sim/forecast-2026-12-06.md. Checked monthly on the 1st (Cilla's finance report).\n")
open(p,"a").write("\n".join(out)+"\n"); print("\n".join(out))
