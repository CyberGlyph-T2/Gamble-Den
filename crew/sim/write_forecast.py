import json,os
H=os.path.dirname(os.path.abspath(__file__)); f=json.load(open(os.path.join(H,"forecast-2026-12-06.json")))
S=f["scenarios"]; t=S["typical"]; L=[]
L+=["# The Den, Dec 2026 to Dec 2028: a speculative forecast",
"*Made 6 Dec 2026, 6:40pm Sydney, on Cap's request. **Speculation, not canon.** Nothing in the real ledger, staff list or feeds was changed. This file is FROZEN: every month, `sim/compare.py` checks reality against it in `sim/tracking.md`.*","",
"## How it was made",
"- 300 simulated futures for each of three scenarios, run week by week for 104 weeks under the den's real rules: pay v3 (wages, Sunday sweeps, 25% commission on winning weeks, monthly $2k-$10k bases from trust), the HR process (two bad quarterly reviews in a row means the panel recommends a firing, and Cap is assumed to sign), director succession (promote inside first, then cross-room, then outside), coaching, headcount requests, Raine's retirement, the odd resignation, Christmas parties, the Friday BBQ, and austerity if the treasury dips under the $250k reserve.",
"- Seasons are real (NFL Sep-Feb, NBA/NHL Oct-Jun, MLB Apr-Oct, NRL Mar-Oct, etc.). About 5 bets a week per in-season agent at 3% of bankroll, prices $1.40-$8.",
"- **The big unknown is skill.** Each agent gets a hidden true edge. Current trust scores nudge it, but one day of results says almost nothing. Three scenarios:",
"  - **Typical:** the average agent loses about 6% of what they stake, which is what multis and SGMs usually cost a punter after the bookie's margin.",
"  - **Trained:** coaching and the what-works file work, so the average agent loses about 3%.",
"  - **Sharp:** the average agent breaks even before costs.",
"- \"Company worth\" = treasury + all bankroll capital, starting at $793,700 ($493,700 + 60 bankrolls x $5,000).","",
"## Headline numbers (after 2 years, median of 300 runs, with the 10th-90th percentile range)",
"| Scenario | Company worth | Treasury | Went broke | Dipped under $250k reserve | Firings | Hires |","|---|---|---|---|---|---|---|"]
for k,n in [("typical","Typical (-6%)"),("trained","Trained (-3%)"),("sharp","Sharp (0%)")]:
    v=S[k]; L.append(f"| {n} | ${v['W_med']:,.0f} (${v['W_p10']:,.0f}-${v['W_p90']:,.0f}) | ${v['T_med']:,.0f} | {v['broke_pct']*100:.0f}% | {v['reserve_pct']*100:.0f}% | {v['fires']:.0f} | {v['hires']:.0f} |")
L+=["","**What it means:**",
"- The den doesn't go broke in two years in any scenario, because Cilla's austerity rule kicks in (smaller bankrolls, half BBQ, a hiring freeze), but it **shrinks in every one of them**.",
"- The reason is fixed costs. Wages, the BBQ, parties and commission run about $4,300 a week. At today's betting volume (roughly $26k staked a week across the floor), covering that needs a floor-wide profit of about **16% of turnover**. Even a crew that breaks even before costs loses about $445k over two years.",
"- So profit has to come from **a few genuinely sharp agents betting more**, with trust raising their bankrolls and stakes, while the losers are shrunk or cycled out. That's exactly what the trust meter and the $2k-$10k bases are for. The sim's agents mostly don't have that edge yet. Real ones might.",
"- The firing machine is busy: 24-38 firings in two years. Honest caveat: on results alone, a lot of firings will be **unlucky agents, not bad ones**. Six months of bets is noisy. That's why the panel should read the trust meter's edge and calibration, not just P/L.","",
"## One possible future, told as a story (the median 'typical' run)"]
qs={w:(d,T,n,fl) for w,d,T,n,fl in t["story"]["q"]}
evs=t["story"]["ev"]; cur=None
import datetime
for w,e in evs:
    qtr=w//13
    if qtr!=cur:
        cur=qtr; d=datetime.date(2026,12,7)+datetime.timedelta(weeks=w); L+=["",f"**{d.strftime('%B %Y')}**"]
    L.append(f"- {e}")
L+=["","**Quarter by quarter (that run):**","","| Review | Treasury | Headcount | Floor P/L that quarter |","|---|---|---|---|"]
for w,d,T,n,fl in t["story"]["q"]: L.append(f"| {d} | ${T:,.0f} | {n} | ${fl:,.0f} |")
ro=t["story"]["roster"]; orig=[v for v in ro.values() if v["orig"]]
L+=["",f"By Dec 2028 in that run, **{len(orig)} of today's 50** are still on the floor: "+", ".join(f"{v['name']} ({v['room'].upper()}{', '+v['role'] if v['role']!='analyst' else ''})" for v in orig)+"."]
sv=sorted(t["survival"].items(),key=lambda x:-x[1])
L+=["","## Who's most likely to still be here (typical scenario, % of 300 runs)",
"Directors are safest because they're judged on their whole room, which is far steadier than one person's slips.","",
"Most likely: "+", ".join(f"{k} {v*100:.0f}%" for k,v in sv[:10])+".","",
"Least likely: "+", ".join(f"{k} {v*100:.0f}%" for k,v in sv[-10:])+".","",
"## What would beat this forecast",
"1. Real edge. If even 5-8 agents are genuinely +5% or better and trust lets them stake more, the den turns green.",
"2. Volume from the right people. Turnover from proven agents is the only thing that scales profit against fixed wages.",
"3. Smarter firing. Judge edge and calibration, not just a bad run.",
"4. Cost discipline. Wages are about 70% of the burn.","",
"*Monthly check: on the 1st, with Cilla's finance report, run `python3 crew/sim/compare.py` and tell Cap how reality is tracking against the three scenarios.*"]
open(os.path.join(H,"forecast-2026-12-06.md"),"w").write("\n".join(L)+"\n")
