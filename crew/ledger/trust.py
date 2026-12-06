"""TRUST METER v2 (Cap, 6 Dec: "the crazier the bet, the higher the trust it needs... put every bit of effort into this").
  python3 crew/ledger/trust.py            -> ledger/trust.json + ledger/trust.md (run after every settlement)
  python3 crew/ledger/trust.py check <bet_id> -> is this slip within the agent's meter? (Cilla runs it before logging)

HOW IT WORKS (full design: crew/TRUST-METER.md)
 Trust (0-100) = starting trust by role
   + RESULTS    : shrunk ROI of settled slips (a $3,000 "prior" at 0% means early luck barely moves it)   ±20
   + EDGE       : legs hit minus legs they EXPECTED to hit (their own est. %), shrunk by 30 legs     ±15
   + CALIBRATION: Brier score vs the 0.25 coin-flip line, scaled by sample                          ±5
   + DISCIPLINE : lessons written (+1 each, max +3), chasing flags (-5), playbook breaches (-15 each)
   + OVERRIDES  : a director loses 2 for each above-meter slip they approved that lost
 Confidence band (Glicko-style): band = 25 / sqrt(1 + settled legs / 10). It shrinks as the sample grows.
 PROVEN trust = trust - band. Tiers 1-2 use trust. Tiers 3-5 need PROVEN trust (the crazy stuff needs a track record, not one hot night).
 CRAZINESS of a slip (0-10): 1.5*log2(price) + 0.4 per leg beyond 3 + 0.6 per coin-flip leg (est<50%)
   + 1.0 volatile-list player + 0.5 exotic market (not soccer/NHL/UFC: free range) - 0.5 if every leg is 75%+.
   Tier: <2.5 T1 | <4 T2 | <5.5 T3 | <7 T4 | else T5.  Unlocks at 0 / 40 / 55 / 70 / 85 (T5 also needs Tash).
 COOLING OFF (tilt guard): 3 losing slips in a row, or 25%+ drawdown from the bankroll peak -> max tier drops by 1 for 48h, and Grace checks in.
 GUIDANCE (flags, not caps; Cap: no stake limits): suggested max stake per slip = (2% + trust/20 %) of bankroll, halved per tier above 2.
   Suggested max night exposure = (10% + trust/5 %) of bankroll. Cilla flags anything over. The director decides.
 UFC: max fights in a card multi = 2 + proven//20. Method bets need proven 50."""
import json,os,sys,math,re
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.dirname(H)
R=json.load(open(os.path.join(H,"trust_rules.json"))); B=json.load(open(os.path.join(H,"bets.json")))["bets"]
S=json.load(open(os.path.join(C,"staff.json")))
def jl(p,d):
    p=os.path.join(C,p); return json.load(open(p)) if os.path.exists(p) else d
BREACH=jl("hr/breaches.json",{"breaches":[]})["breaches"]; OVR=jl("hr/overrides.json",{"overrides":[]})["overrides"]
SPON=jl("hr/sponsorships.json",{"sponsorships":[]})["sponsorships"]
VOL=set(R.get("volatile_list",[])); FREE={"soccer","nhl","ufc"}
EXOTIC=re.compile(r"first|last|exact|correct score|scorecast|wincast|round \d|by (ko|sub|dec)|method",re.I)
DIR={"nfl.remy","nba.zara","tennis.kwame","nrl.paddy","mlb.rafi","nhl.matty","cricket.marlon","racing.wazza","ufc.ray","soccer.luis"}
DEP={"nfl.priya","nba.gunnar","tennis.lucia","nrl.wei","mlb.naomi","nhl.marc","cricket.rahul","racing.ahmed","ufc.tank","soccer.jiwoo"}
TIERS=R["tiers"]
def start(w): return R["start"]["overrides"].get(w, R["start"].get("directors",{}).get(w, R["start"]["director"] if w in DIR else R["start"]["deputy"] if w in DEP else R["start"]["analyst"]))
def craziness(b):
    p=b.get("settled_price") or b["est_price"]; legs=b["legs"]; c=(1.2 if len(legs)==1 else 1.5)*math.log2(max(p,1.01))  # singles discount (summit, 6 Dec: one outcome is not a 7-leg multi)
    c+=0.4*max(0,len(legs)-3)+0.6*sum(1 for l in legs if l.get("est_hit",0.6)<0.5)
    if any(l["player"] in VOL for l in legs): c+=1.0
    if b["room"] not in FREE and any(EXOTIC.search(l["milestone"]) for l in legs): c+=0.5
    if legs and all(l.get("est_hit",0)>=0.75 for l in legs): c-=0.5
    return round(max(0,c),2)
def tier_of(c):
    for t,cut in ((1,2.5),(2,4),(3,5.5),(4,7)):
        if c<cut: return t
    return 5
def lessons(w):
    p=os.path.join(C,"lessons",w+".md")
    return len(re.findall(r"^## 20\d\d-",open(p).read(),re.M)) if os.path.exists(p) else 0
agents=[w for w in S if S[w].get("room") not in("lobby","boardroom")]
out={}
for w in agents:
    mine=sorted([b for b in B if b["who"]==w],key=lambda b:b.get("logged_at",""))
    done=[b for b in mine if b["status"] in("won","lost")]
    staked=sum(b["stake"] for b in done); pl=sum((b.get("returned") or 0)-b["stake"] for b in done)
    import datetime as _dt
    now=_dt.datetime.now(_dt.timezone.utc)
    def wt(b):
        try: age=(now-_dt.datetime.fromisoformat(b["logged_at"].replace("Z","+00:00"))).days
        except Exception: age=0
        return 1.0 if age<=30 else 0.5   # FICO-style recency: the last 30 days count double
    wlegs=[(l,wt(b)) for b in done for l in b["legs"] if l["result"] in("hit","miss")]
    legs=[l for l,_ in wlegs]
    n=len(legs); hits=sum(l["result"]=="hit" for l in legs); exp=sum(l.get("est_hit",0.5) for l in legs)
    brier=(sum((l.get("est_hit",0.5)-(l["result"]=="hit"))**2 for l in legs)/n) if n else None
    results=max(-20,min(20,40*pl/(staked+3000)))
    wn=sum(w_ for _,w_ in wlegs); wdiff=sum(w_*((l["result"]=="hit")-l.get("est_hit",0.5)) for l,w_ in wlegs)
    edge=max(-15,min(15,150*wdiff/(wn+30)))
    calib=max(-5,min(5,(0.25-brier)*40*n/(n+20))) if n else 0
    # chasing: a stake more than 1.5x the previous slip, placed after a loss settled
    chase=0
    for a,b2 in zip(done,mine[1:]):
        if a["status"]=="lost" and a.get("settled_at") and b2.get("logged_at","")>a["settled_at"] and b2["stake"]>1.5*a["stake"]: chase+=1  # only slips placed AFTER the loss was known
    nb=sum(1 for x in BREACH if x["who"]==w)
    les=min(3,lessons(w))
    ov=-2*sum(1 for o in OVR if o.get("director")==w and o.get("result")=="lost")
    # utilisation (FICO "amounts owed"): more than 30% of the bankroll in play at once costs trust
    held=sum(b["stake"] for b in mine if b["status"]=="pending"); bank=1000+pl
    util=held/bank if bank>0 else 1
    utilp=-min(5,max(0,(util-0.30)*100/5))
    # sprees (FICO "new credit"): more than 6 slips logged inside 24h
    times=sorted(b.get("logged_at","") for b in mine)
    spree=any(len([t for t in times if a_<=t<=(_dt.datetime.fromisoformat(a_.replace("Z","+00:00"))+_dt.timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ")])>6 for a_ in times if a_)
    # mix: 3+ different core markets across settled legs shows range
    mkts=set(re.sub(r"[\d+]","",l["milestone"]).strip().lower() for l in legs)
    mixp=1 if len(mkts)>=3 else 0
    # sponsorship (vouching): a sponsor gains or loses 1 per vouched slip result
    sp=sum((1 if x.get("result")=="won" else -1) for x in SPON if x.get("sponsor")==w and x.get("result") in("won","lost"))
    disc=les-5*chase-15*nb+ov+round(utilp,1)-(2 if spree else 0)+mixp+sp
    t=max(0,min(100,start(w)+results+edge+calib+disc))
    band=25/math.sqrt(1+n/10); proven=max(0,t-band)
    streak=0
    for b2 in reversed(done):
        if b2["status"]=="lost": streak+=1
        else: break
    bal=1000; peak=1000
    for b2 in done:
        bal+=(b2.get("returned") or 0)-b2["stake"]; peak=max(peak,bal)
    dd=(peak-bal)/peak if peak else 0
    cool=streak>=3 or dd>=0.25
    def maxtier(raw,prov):
        m=1
        for x in TIERS:
            need=x["min_trust"]; val=raw if x["tier"]<=2 else prov
            if val>=need: m=max(m,x["tier"])
        return max(1,m-(1 if cool else 0))
    mt=maxtier(t,proven)
    out[w]={"trust":round(t,1),"band":round(band,1),"proven":round(proven,1),"max_tier":mt,"max_legs":2+int(t)//15,
      "cooling_off":cool,"streak_losses":streak,"drawdown":round(dd,3),
      "utilisation":round(util,2),"parts":{"start":start(w),"results":round(results,1),"edge":round(edge,1),"calibration":round(calib,1),"discipline":disc},
      "sample":{"slips":len(done),"legs":n,"hits":hits,"expected":round(exp,1),"brier":round(brier,3) if brier is not None else None},
      "guide":{"max_stake_pct":round(2+t/20,1),"max_night_pct":round(10+t/5,1)},
      "ufc_max_fights":2+int(proven)//20 if w.startswith("ufc.") else None,
      "pending":[{"id":b["id"],"craziness":craziness(b),"tier":tier_of(craziness(b)),"ok":tier_of(craziness(b))<=mt and len(b["legs"])<=2+int(t)//15} for b in mine if b["status"]=="pending"]}
if len(sys.argv)>2 and sys.argv[1]=="check":
    b=next(x for x in B if x["id"]==sys.argv[2]); a=out.get(b["who"])
    c=craziness(b); tr=tier_of(c)
    if not a: print(f"{b['id']}: craziness {c}, tier {tr}. Team bet: director + Tash sign-off."); sys.exit()
    print(f"{b['id']}: craziness {c} -> tier {tr}. {b['who']} trust {a['trust']} (proven {a['proven']}), max tier {a['max_tier']}, max legs {a['max_legs']}. "+("WITHIN METER" if tr<=a['max_tier'] and len(b['legs'])<=a['max_legs'] else "ABOVE METER: needs a director override with a written reason (once a week)")); sys.exit()
json.dump(out,open(os.path.join(H,"trust.json"),"w"),indent=1)
TL={x["tier"]:x["label"] for x in TIERS}
def nm(w): return {"remy":"Rémy","jiwoo":"Ji-woo","lucia":"Lucía","marc":"Marc-André"}.get(w.split(".")[1],w.split(".")[1].capitalize())
L=["# Trust meter","","*Cap: \"the crazier the bet, the higher the trust it needs.\" Full design in crew/TRUST-METER.md. Rebuilt after every settlement.*","",
"**Trust** = start + results + edge + calibration + discipline. **± band** = how sure we are (it shrinks as they bet more). **Proven** = trust minus band, and it unlocks tiers 3-5.","",
"| Agent | Room | Trust | ± | Proven | Max tier | Legs | Results | Edge | Calib | Disc | Slips/legs | Status |","|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for w,a in sorted(out.items(),key=lambda x:-x[1]["trust"]):
    p=a["parts"]; s=a["sample"]
    L.append(f"| {nm(w)} | {w.split('.')[0].upper()} | **{a['trust']:.0f}** | {a['band']:.0f} | {a['proven']:.0f} | T{a['max_tier']} {TL[a['max_tier']]} | {a['max_legs']} | {p['results']:+.1f} | {p['edge']:+.1f} | {p['calibration']:+.1f} | {p['discipline']:+d} | {s['slips']}/{s['legs']} | {'🧊 cooling off' if a['cooling_off'] else 'ok'} |")
rooms={}
for w,a in out.items(): rooms.setdefault(w.split(".")[0],[]).append(a["trust"])
L+=["","## Room trust (for team bets: the room's average; team slips also need the director AND Tash)","","| Room | Room trust | Team-bet max tier |","|---|---|---|"]
for r,v in sorted(rooms.items(),key=lambda x:-sum(x[1])/len(x[1])):
    avg=sum(v)/len(v); mt=max(x["tier"] for x in TIERS if avg-10>=x["min_trust"] or x["tier"]==1)
    L.append(f"| {r.upper()} | {avg:.0f} | T{mt} |")
L+=["","## Pending slips vs the meter","","| Slip | Craziness | Tier | Within meter? |","|---|---|---|---|"]
for w,a in out.items():
    for p in a["pending"]: L.append(f"| {p['id']} | {p['craziness']} | T{p['tier']} | {'yes' if p['ok'] else 'above meter (logged before the meter existed: grandfathered)'} |")
open(os.path.join(H,"trust.md"),"w").write("\n".join(L)+"\n"); print("trust ok",len(out))
