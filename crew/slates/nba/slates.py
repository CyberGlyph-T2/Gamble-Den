from price import *
import json
def sgm(legs):  # legs: list of (player,stat,thr). same-player pairs get correlation
    by={}
    for pl,st,t in legs: by.setdefault(pl,[]).append(leg(pl,st,t))
    p=1
    for pl,ps in by.items(): p*=joint(ps) if len(ps)==2 else math.prod(ps)
    return p
S={
 "zara":[("Tatum","pts",20),("Tatum","reb",6),("Avdija","pts",20),("Avdija","reb",6)],
 "gunnar":[("Clingan","reb",10),("Ausar","reb",7),("Queta","reb",6),("Coward","reb",6)],
 "matej":[("Jerome","pts",20),("Coward","pts",14),("Avdija","pts",20),("Clingan","reb",10)],
 "aaliyah":[("Tatum","pts",25),("Avdija","pts",20),("Avdija","reb",6),("Jerome","pts",18)],
 "danny":[("DRobinson","pts",15),("Reed","reb",6),("Avdija","pts",20),("Jerome","pts",18)],
 "team":[("Tatum","pts",20),("Tatum","reb",6),("Avdija","pts",20),("Avdija","reb",5),("Clingan","reb",10)],
}
out={}
for k,L in S.items():
    p=sgm(L); out[k]=dict(p=round(p,3),price=price(p),legs=[(a,b,c,round(leg(a,b,c),2),P[a][b]) for a,b,c in L])
    print(k,round(p,3),price(p),[(a,b,c,round(leg(a,b,c),2)) for a,b,c in L])
json.dump(out,open('slates.json','w'),indent=1)
