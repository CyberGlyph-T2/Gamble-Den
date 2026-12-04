"""Player database helper (Cap: 'I want everything tracked').
Stores game logs per player in crew/<room>/players.json and computes milestone hit rates, form and volatility.

  python3 crew/players_db.py add nba "Jayson Tatum" logs.json   # logs.json = [{"date":"2026-12-02","opp":"CHA","min":38,"pts":17,"reb":11,"ast":7,"3pm":0}, ...]
  python3 crew/players_db.py report nba "Jayson Tatum"            # prints hit rates for the standard milestone ladders
  python3 crew/players_db.py leg nba "Jayson Tatum" pts 20        # hit rate for one leg (season, last 10, last 5, vs opponent if given as 5th arg)

The hit rates go into every slate leg ("20+ pts: 17/20 season, 8/10 L10")."""
import json, sys, os, statistics as st
H=os.path.dirname(os.path.abspath(__file__))
LADDERS={"nba":{"pts":[10,15,20,25,30],"reb":[4,6,8,10,12],"ast":[2,4,6,8],"3pm":[1,2,3,4],"blk":[1,2,3],"pra":[20,25,30,35,40]},
         "nfl":{"pass_yds":[175,200,225,250],"rush_yds":[20,30,40,50,60,70],"rec_yds":[20,30,40,50,70,100],"td":[1]}}
def load(room):
    p=os.path.join(H,room,'players.json')
    return (json.load(open(p)) if os.path.exists(p) else {"players":{}}),p
def val(g,stat):
    if stat=="pra": return g.get('pts',0)+g.get('reb',0)+g.get('ast',0)
    return g.get(stat)
def rate(logs,stat,n):
    xs=[val(g,stat) for g in logs if val(g,stat) is not None and g.get('min',1)>0]
    return (sum(1 for x in xs if x>=n),len(xs))
def summary(room,name,P):
    logs=P['players'][name].get('logs',[])
    logs=sorted(logs,key=lambda g:g['date'],reverse=True)
    out={}
    for stat,ladder in LADDERS.get(room,{}).items():
        xs=[val(g,stat) for g in logs if val(g,stat) is not None]
        if not xs: continue
        out[stat]={"avg":round(st.mean(xs),1),"median":st.median(xs),"sd":round(st.pstdev(xs),1),"cv":round(st.pstdev(xs)/st.mean(xs),2) if st.mean(xs) else None,
                   "l5":round(st.mean(xs[:5]),1),"l10":round(st.mean(xs[:10]),1),
                   "hit":{f"{n}+":{"season":"%d/%d"%rate(logs,stat,n),"l10":"%d/%d"%rate(logs[:10],stat,n),"l5":"%d/%d"%rate(logs[:5],stat,n)} for n in ladder}}
    return out
def main():
    cmd,room,name=sys.argv[1],sys.argv[2],sys.argv[3]
    P,p=load(room); P.setdefault('players',{}); pl=P['players'].setdefault(name,{})
    if cmd=="add":
        new=json.load(open(sys.argv[4])); have={(g['date'],g.get('opp')) for g in pl.get('logs',[])}
        pl.setdefault('logs',[]).extend(g for g in new if (g['date'],g.get('opp')) not in have)
        t=[g.get('team') for g in sorted(pl['logs'],key=lambda g:g['date']) if g.get('team')]
        if t: pl['team']=t[-1]
        pl['summary']=summary(room,name,P); pl['volatile']=any(v.get('cv') and v['cv']>0.4 for k,v in pl['summary'].items() if k in('pts','rec_yds','rush_yds'))
        json.dump(P,open(p,'w'),indent=1,ensure_ascii=False); print(json.dumps(pl['summary'],indent=1))
    elif cmd=="report": print(json.dumps(pl.get('summary') or summary(room,name,P),indent=1))
    elif cmd=="leg":
        stat,n=sys.argv[4],int(sys.argv[5]); logs=sorted(pl.get('logs',[]),key=lambda g:g['date'],reverse=True)
        opp=sys.argv[6] if len(sys.argv)>6 else None
        r=f"{name} {n}+ {stat}: season %d/%d, L10 %d/%d, L5 %d/%d"%(rate(logs,stat,n)+rate(logs[:10],stat,n)+rate(logs[:5],stat,n))
        if opp: r+=", vs %s %d/%d"%((opp,)+rate([g for g in logs if g.get('opp')==opp],stat,n))
        print(r)
if __name__=="__main__": main()
