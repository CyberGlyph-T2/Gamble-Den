from price import *
import json
def sgm(legs):  # legs: list of (player,stat,thr). same-player pairs get correlation
    by={}
    for pl,st,t in legs: by.setdefault(pl,[]).append(leg(pl,st,t))
    p=1
    for pl,ps in by.items(): p*=joint(ps) if len(ps)==2 else math.prod(ps)
    return p
S={
 "zara":[("Tatum","pra",35),("Avdija","pra",30),("Clingan","pra",20)],
 "gunnar":[("Clingan","reb",10),("Ausar","reb",7),("Queta","reb",6),("Coward","reb",6)],
 "matej":[("Avdija","pra",32),("Jerome","pra",25),("Coward","pra",20),("Clingan","reb",10)],
 "aaliyah":[("Tatum","pts",25),("Tatum","reb",6),("Avdija","pts",22),("Avdija","reb",6)],
 "danny":[("Tatum","pra",35),("George","pra",22),("Ausar","pra",18),("Reed","reb",6)],
 "team":[("Tatum","pra",32),("Avdija","pra",30),("Clingan","reb",10),("Ausar","pra",18)],
}
out={}
for k,L in S.items():
    p=sgm(L); out[k]=dict(p=round(p,3),price=price(p),legs=[(a,b,c,round(leg(a,b,c),2),P[a][b]) for a,b,c in L])
    print(k,round(p,3),price(p),[(a,b,c,round(leg(a,b,c),2)) for a,b,c in L])
json.dump(out,open('slates.json','w'),indent=1)
