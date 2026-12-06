"""Cilla's treasury tool (pretend money).
  python3 crew/ledger/treasury.py party <party-json-name> <amount> "<why>"   set or raise a party budget (comps/<name>.json "budget")
  python3 crew/ledger/treasury.py topup <room.name> <amount> "<why>"         add to an agent's paper bankroll
  python3 crew/ledger/treasury.py spend <amount> "<what>"                    any other company spend
  python3 crew/ledger/treasury.py balance
Top-ups need a reason (good work, a bust bankroll after honest bets, a promotion). Never top up anyone chasing losses."""
import json,os,sys,datetime
H=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(H,"treasury.json"); d=json.load(open(P))
def bal(): return d["opening_balance"]-sum(t["amount"] for t in d["transactions"])
cmd=sys.argv[1]; today=datetime.date.today().isoformat()
if cmd=="balance": print(f"${bal():,.2f}"); sys.exit()
amt=float(sys.argv[3] if cmd in("party","topup") else sys.argv[2])
if amt>bal(): sys.exit("Not enough in the treasury.")
if cmd=="party":
    cp=os.path.join(os.path.dirname(H),"comps",sys.argv[2]+".json"); c=json.load(open(cp)); c["budget"]=c.get("budget",0)+amt; json.dump(c,open(cp,"w"),indent=1,ensure_ascii=False)
    d["transactions"].append({"date":today,"kind":"party","to":sys.argv[2],"amount":amt,"why":sys.argv[4]})
elif cmd=="topup": d["transactions"].append({"date":today,"kind":"topup","to":sys.argv[2],"amount":amt,"why":sys.argv[4]})
elif cmd=="spend":  # GST-inclusive; Cilla claims 1/11 back on the BAS unless gst-free (add 'nogst' as 4th arg)
    gst=0 if len(sys.argv)>4 and sys.argv[4]=="nogst" else round(amt/11,2)
    d["transactions"].append({"date":today,"kind":"spend","to":"","amount":amt,"gst":gst,"why":sys.argv[3]})
json.dump(d,open(P,"w"),indent=1,ensure_ascii=False); print(f"done, treasury ${bal():,.2f}")
