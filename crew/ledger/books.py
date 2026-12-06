"""Cilla's books: renders crew/ledger/books.md from treasury.json and books_calendar.json (pretend money, real-world rules for flavour).
  python3 crew/ledger/books.py"""
import json,os,datetime
H=os.path.dirname(os.path.abspath(__file__))
t=json.load(open(os.path.join(H,"treasury.json"))); c=json.load(open(os.path.join(H,"books_calendar.json")))
tx=t["transactions"]; bal=t["opening_balance"]-sum(x["amount"] for x in tx)
by={}
for x in tx: by[x["kind"]]=by.get(x["kind"],0)+x["amount"]
gst=sum(x.get("gst",0) for x in tx)
today=datetime.date.today().isoformat()
L=["# The Den: Cilla's books","",f"*{c['entity']['name']} · FY {c['entity']['financial_year']} · GST registered · company tax {int(c['entity']['company_tax_rate']*100)}% (base rate entity). Pretend money. Real rules, for flavour only.*","",
 f"**Treasury:** ${bal:,.2f} of ${t['opening_balance']:,.0f}","","| Category | Spent |","|---|---|"]
L+= [f"| {k.title()} | ${v:,.2f} |" for k,v in sorted(by.items())] or ["| (none yet) | $0 |"]
L+=["",f"**GST credits to claim on the next BAS:** ${gst:,.2f}","","## Coming up","","| Due | What |","|---|---|"]
L+=[f"| {d['date']} | {d['what']} |" for d in c["due"] if d["date"]>=today][:6]
L+=["","## Payroll",""," "+c["payroll"]["wages_paid_by"]+f" Super guarantee {int(c['payroll']['super_guarantee']*100)}%. "+c["payroll"]["notes"],"","## Cilla's rulings",""]+["- "+r for r in c["rulings"]]
L+=["","## Ledger","","| Date | Kind | To | Amount | GST | Why |","|---|---|---|---|---|---|"]+[f"| {x['date']} | {x['kind']} | {x.get('to','')} | ${x['amount']:,.2f} | ${x.get('gst',0):,.2f} | {x['why']} |" for x in tx]
open(os.path.join(H,"books.md"),"w").write("\n".join(L)+"\n")
