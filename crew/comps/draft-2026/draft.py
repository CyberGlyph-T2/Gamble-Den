import random, json, sys
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pool import load
SEED=20261205  # Rosa's raffle drum: seed published in the draft log
MGR=["nfl.theo","nfl.priya","nfl.brett","nfl.remy","nfl.earl","nba.danny","nba.aaliyah","nba.matej","lobby.kiko","mlb.cody","mlb.naomi","ufc.tank"]
rng=random.Random(SEED); order=MGR[:]; rng.shuffle(order)
pool=load()
# Replacement level = the last starter at each position across 12 teams
# (QB12, RB30 ~ 2 + half the flex, WR30, TE12, DEF12) -> value over replacement (VOR)
REPL={"QB":12,"RB":30,"WR":30,"TE":12,"DEF":12}
for pos,k in REPL.items():
    ps=sorted([p["proj"] for p in pool if p["pos"]==pos],reverse=True)
    r=ps[min(k,len(ps))-1]
    for p in pool:
        if p["pos"]==pos: p["vor"]=round(p["proj"]-r,2)
QUESTIONABLE={"Caleb Williams","Josh Jacobs","Christian Watson"}
ROOKIES={"Fernando Mendoza","Jonah Coleman","Carnell Tate","Denzel Boston","KC Concepcion","Omar Cooper Jr.","Emmett Johnson","Sam Roush","Jordyn Tyson","Makai Lemon"}
CATS={"DET","CAR","CIN","JAX"}
NY={"NYJ","NYG"}
WINDOW=1.0  # a personal lean can only break a near-tie: within 1.0 VOR point of the best available
def lean(m,p):
    if m=="nfl.theo": return p["pos"]=="WR"
    if m=="nfl.remy": return p["team"]=="NO"
    if m=="nfl.earl": return p["name"] not in QUESTIONABLE
    if m=="nba.danny": return p["team"] in NY
    if m=="nba.aaliyah": return p["pos"]=="RB"
    if m=="lobby.kiko": return p["team"] in CATS
    if m=="mlb.cody": return p["name"] in ROOKIES
    if m=="ufc.tank": return p["pos"]=="DEF"
    return False
STARTERS={"QB":1,"RB":2,"WR":2,"TE":1,"DEF":1}
MAXPOS={"QB":2,"RB":6,"WR":6,"TE":2,"DEF":1}
def needs(r):
    c={k:sum(1 for p in r if p["pos"]==k) for k in STARTERS}
    n={k:max(0,STARTERS[k]-c[k]) for k in STARTERS}
    flex=sum(c[k] for k in ("RB","WR","TE"))-sum(min(c[k],STARTERS[k]) for k in ("RB","WR","TE"))
    n["FLEX"]=0 if flex>=1 else 1
    return c,n
def legal(m,r,p,left):
    c,n=needs(r)
    if c[p["pos"]]>=MAXPOS[p["pos"]]: return False
    req=sum(n.values())
    fills=n.get(p["pos"],0)>0 or (n["FLEX"] and p["pos"] in ("RB","WR","TE"))
    nondef=req-n["DEF"]
    if left-1<=req+2 and nondef>0 and not fills: return False
    if p["pos"]=="DEF" and len(r)<8 and m!="ufc.tank": return False   # nobody takes a defence before round 9 (Tank aside)
    if p["pos"]=="QB" and c["QB"]>=1 and len(r)<9: return False
    if p["pos"]=="TE" and c["TE"]>=1 and len(r)<9: return False
    return True
def run(trades=None):
    picks=[]
    for rd in range(12):
        seq=order if rd%2==0 else order[::-1]
        for i,m in enumerate(seq):
            picks.append({"round":rd+1,"pick":len(picks)+1,"slot":i+1,"owner":m})
    for t in (trades or []):   # swaps of pick ownership
        for pk,new in t["moves"]: picks[pk-1]["owner"]=new; picks[pk-1]["via"]=t["id"]
    rosters={m:[] for m in MGR}; avail=pool[:]
    for pk in picks:
        m=pk["owner"]; r=rosters[m]; left=12-len(r)
        cand=sorted([p for p in avail if legal(m,r,p,left)],key=lambda p:-p["vor"])
        if not cand: print("STUCK",pk,[(p["pos"],p["name"]) for p in r]); raise SystemExit
        best=cand[0]; chosen=best; why="best available"
        near=[p for p in cand if best["vor"]-p["vor"]<=WINDOW]
        if m=="nfl.brett" and len(near)>1 and near[1] is not best:
            chosen=near[1]; why="contrarian: fade the obvious pick (near-tie)"
        else:
            lp=[p for p in near if lean(m,p)]
            if lp and lp[0] is not best: chosen=lp[0]; why="personal lean (near-tie)"
        avail.remove(chosen); r.append(chosen)
        pk.update(player=chosen["name"],team=chosen["team"],pos=chosen["pos"],proj=chosen["proj"],vor=chosen["vor"],why=why,best=best["name"])
    return picks,rosters
if __name__=="__main__":
    print("ORDER",order)
    picks,ros=run()
    for p in picks: print(p["pick"],p["round"],p["owner"],p["player"],p["pos"],p["team"],p["proj"],p["why"] if p["why"]!="best available" else "", "(best:"+p["best"]+")" if p["why"]!="best available" else "")
    for m,r in ros.items(): print(m, round(sum(p["proj"] for p in r),1), [p["name"] for p in r])
TRADES=[
 {"id":"T1","when":"before pick 31","text":"Theo trades UP: Theo gets picks 31 and 79, Danny gets 36 and 61","moves":[(31,"nfl.theo"),(79,"nfl.theo"),(36,"nba.danny"),(61,"nba.danny")]},
 {"id":"T2","when":"before pick 57","text":"Kiko trades UP: Kiko gets picks 57 and 136, Tank gets 65 and 89","moves":[(57,"lobby.kiko"),(136,"lobby.kiko"),(65,"ufc.tank"),(89,"ufc.tank")]},
]
