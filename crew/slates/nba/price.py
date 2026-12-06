import math
def ncdf(z): return 0.5*(1+math.erf(z/math.sqrt(2)))
def p_over(mean,thr,cv):  # P(X >= thr), normal approx, continuity at thr-0.5
    sd=max(1.2,cv*mean); return 1-ncdf((thr-0.5-mean)/sd)
def joint(ps,rho=0.25):  # same-player legs: mild positive correlation
    p=1
    for x in ps: p*=x
    if len(ps)==2:
        a,b=ps; p=a*b+rho*math.sqrt(a*(1-a)*b*(1-b))
    return p
def price(p,margin=0.10): return round(max(1.01,(1/p)*(1-margin)),2)
P={ # season per-game (ESPN, 5 Dec 2026)
 "Tatum":dict(pts=26.4,reb=6.9,ast=6.9),"George":dict(pts=19.2,reb=5.2,ast=3.9),"Queta":dict(pts=10.6,reb=7.5,ast=2.0),
 "Ausar":dict(pts=10.8,reb=8.2,ast=5.5),"DRobinson":dict(pts=16.5,reb=1.8,ast=2.1),"Reed":dict(pts=11.9,reb=7.2,ast=2.2),
 "Avdija":dict(pts=23.7,reb=7.1,ast=5.9),"Clingan":dict(pts=11.5,reb=11.3,ast=2.1),"Holiday":dict(pts=13.9,reb=3.8),
 "Jerome":dict(pts=22.6,reb=3.4,ast=5.0),"Coward":dict(pts=16.0,reb=7.9,ast=3.3),"Edey":dict(pts=8.6,reb=7.0)}
for _p in P.values(): _p["pra"]=round(_p["pts"]+_p["reb"]+_p.get("ast",0),1)
CV={"pts":0.30,"reb":0.38,"ast":0.45,"pra":0.24}
def leg(pl,stat,thr):
    m=P[pl][stat]; return p_over(m,thr,CV[stat])
