"""Prices an NFL same-game multi from real game logs (Cap's style: single-game SGMs, milestone legs + anytime TD).
Leg = (player, stat, threshold): stat in rush_yds, rec_yds, rec, pass_yds, td. Same-player legs are checked
together in the same games (that's the correlation). Different players are multiplied (Laplace-smoothed).
Est. Sportsbet price = (1/p) * 0.90 (typical SGM margin), marked est. because player prices only load in-app.
  import: from nfl.slate_price import price_slate"""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
P=json.load(open(f"{H}/players.json"))['players']
def price_slate(legs):
    by={}
    for pl,st,n in legs: by.setdefault(pl,[]).append((st,n))
    p=1.0; detail=[]
    for pl,ls in by.items():
        logs=P[pl]['logs']; h=sum(all(g.get(st,0)>=n for st,n in ls) for g in logs)
        for st,n in ls:
            one=sum(g.get(st,0)>=n for g in logs); detail.append((pl,st,n,f"{one}/{len(logs)}",round((one+.5)/(len(logs)+1),2)))
        p*=(h+.5)/(len(logs)+1)
        if len(ls)>1: detail.append((pl,"joint","",f"{h}/{len(logs)}",None))
    return round(p,3), round(max(1.01,(1/p)*0.90),2), detail
