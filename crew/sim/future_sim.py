"""Two-year SPECULATIVE forecast of the den (Cap, 6 Dec 2026). Reads live data, writes ONLY sim/ files.
Changes nothing in the ledger, staff or feeds. python3 crew/sim/future_sim.py [runs]"""
import json,os,sys,datetime,random,statistics as st
H=os.path.dirname(os.path.abspath(__file__)); C=os.path.dirname(H)
staff=json.load(open(os.path.join(C,"staff.json"))); trust=json.load(open(os.path.join(C,"ledger/trust.json")))
DIRS={"nba":"zara","nfl":"remy","tennis":"kwame","nrl":"paddy","mlb":"rafi","cricket":"marlon","nhl":"matty","racing":"wazza","ufc":"ray","soccer":"luis"}
DEPS={"nba":"gunnar","nfl":"priya","tennis":"lucia","nrl":"wei","mlb":"naomi","cricket":"rahul","nhl":"marc","racing":"ahmed","ufc":"tank","soccer":"jiwoo"}
SEASON={"nfl":{9,10,11,12,1,2},"nba":{10,11,12,1,2,3,4,5,6},"nhl":{10,11,12,1,2,3,4,5,6},"mlb":{4,5,6,7,8,9,10},"nrl":{3,4,5,6,7,8,9,10},
 "cricket":{10,11,12,1,2,3,4,5},"tennis":{1,2,3,4,5,6,7,8,9,10,11},"racing":set(range(1,13)),"ufc":set(range(1,13)),"soccer":{8,9,10,11,12,1,2,3,4,5},
 "cfb":{9,10,11,12,1},"afl":{3,4,5,6,7,8,9},"darts":{1,2,3,4,5,9,10,11,12},"golf":{1,2,3,4,5,6,7,8,9}}
BETS={"nba":6,"nhl":5,"ufc":3,"racing":5}
NEWROOMS=[("cfb","College Football (Tash's LSU dream)"),("afl","AFL"),("darts","Darts"),("golf","Golf")]
FIRST=["Ari","Bex","Chen","Dima","Eli","Femi","Gia","Hamish","Ines","Jun","Kaia","Leo","Mira","Nash","Odette","Pita","Quinn","Rania","Sol","Tobi","Uma","Vic","Wren","Xavi","Yara","Zed","Amara","Bodhi","Cleo","Dev","Esme","Finn","Hana","Ivo","Jada","Kofi","Lina","Mateus","Nia","Omar","Petra","Ravi","Sione","Talia","Vera","Wiremu"]
LAST=["Abara","Brandt","Costa","Dube","Ekström","Farah","Gill","Hoang","Ivanova","Jensen","Kahananui","Lopez","Mercer","Nair","O'Brien","Park","Quispe","Rossi","Sato","Tupou","Usman","Vance","Walsh","Yilmaz","Zhou","Bianchi","Clarke","Delgado","Eze","Fonoti"]
START=datetime.date(2026,12,7); WEEKS=104; MEAN=-0.06; SOFT=False
def short(k): return k.split(".")[1]
def init():
    A={}
    for k,v in staff.items():
        r=k.split(".")[0]
        if r not in DIRS: continue
        t=trust.get(k,{}).get("trust",45)
        role="director" if short(k)==DIRS[r] else "deputy" if short(k)==DEPS[r] else "analyst"
        A[k]={"name":v["name"].replace("Dr ",""),"room":r,"role":role,"edge":None,"t0":t,"bank":5000.0,"base":5000.0,"hist":[],"notice":0,"coach_boost":0,"hired":-1,"orig":True}
    return A
def roi(a,weeks=26):
    h=a["hist"][-weeks:]; s=sum(x[0] for x in h); return (sum(x[1] for x in h)/s if s else 0.0), s, sum(x[2] for x in h)
def run(seed,story=False):
    R=random.Random(seed); A=init(); ev=[]; T=493700.0; rooms=dict(DIRS); fires=hires=promos=quits=newrooms=0; austerity=0; broke=None; reserve_breach=None
    hire_mean=MEAN; months=[]; cumfloor=0.0
    for a in A.values(): a["edge"]=R.gauss(MEAN+(a["t0"]-45)*0.0012,0.035)
    q=[]; used=set(a["name"] for a in A.values())
    def newname():
        while True:
            n=f"{R.choice(FIRST)} {R.choice(LAST)}"
            if n not in used: used.add(n); return n
    def hire(room,role,w,why):
        nonlocal hires
        k=f"{room}.new{len(A)}"; A[k]={"name":newname(),"room":room,"role":role,"edge":R.gauss(hire_mean,0.035),"t0":45,"bank":5000.0,"base":5000.0,"hist":[],"notice":0,"coach_boost":0,"hired":w,"orig":False}
        T_cost=5000; hires+=1; ev.append((w,f"HIRED {A[k]['name']} ({room.upper()} {role}) — {why}")); return k,T_cost
    floor_hist=[]
    for w in range(WEEKS):
        d=START+datetime.timedelta(weeks=w); m=d.month
        active={k:a for k,a in A.items()}
        floor=0.0; pos={}
        for k,a in active.items():
            if m not in SEASON[a["room"]]: a["hist"].append((0,0,0)); continue
            n=BETS.get(a["room"],5); stake=max(20,0.03*a["bank"]) if a["bank"]>20 else 0; st_=0; pl=0
            for _ in range(n if stake else 0):
                p=R.choice([1.4,1.7,2.0,2.6,3.5,5.0,8.0]); qw=min(0.97,(1+a["edge"]+a["coach_boost"])/p)
                st_+=stake; pl+= stake*(p-1) if R.random()<qw else -stake
            a["bank"]+=pl; a["hist"].append((st_,pl,n if stake else 0)); floor+=pl
        floor_hist.append(floor); cumfloor+=floor
        # Sunday sweep
        for k,a in active.items():
            if a["bank"]>a["base"]: ex=a["bank"]-a["base"]; T+=ex; a["bank"]=a["base"]; pos[k]=ex
        if floor>0 and pos:
            T-=0.25*floor
        heads=len(A); dirs=len(rooms)
        T-= (heads-dirs)*40 + dirs*60 + 150 + 160 + 100 + (690 if not austerity else 345)
        if m==12 and 20<=d.day<=26: T-=10000 if not austerity else 4000
        if d.day<=7:
            months.append({"month":d.strftime('%Y-%m'),"T":round(T),"W":round(T+sum(x["bank"] for x in A.values())),"heads":len(A),"floor_cum":round(cumfloor),"fires":fires,"hires":hires})
            T-=400  # culture + small requests
            for k,a in A.items():
                r_,s_,n_=roi(a,26); tr_=max(0,min(100,50+(r_*300 if n_>=15 else 0)))
                a["base"]=max(2000,min(3000 if austerity else 10000,2000+80*tr_))
                if a["notice"]<1 and a["bank"]<a["base"]: T-=a["base"]-a["bank"]; a["bank"]=a["base"]
                if a["bank"]>a["base"]: T+=a["bank"]-a["base"]; a["bank"]=a["base"]
        if T<250000 and reserve_breach is None: reserve_breach=w; austerity=1; ev.append((w,"⚠️ Treasury under the $250k reserve: Cilla declares austerity (bases capped at $3k, BBQ halved, hiring frozen)"))
        if T>350000 and austerity: austerity=0; ev.append((w,"Treasury back above $350k: austerity lifted"))
        if T<0 and broke is None: broke=w; ev.append((w,"💀 Treasury hits $0. The den is broke.")); break
        if d==datetime.date(2027,10,4) or (d>datetime.date(2027,10,3) and d<=datetime.date(2027,10,10)):
            if "nrl.raine" in A: ev.append((w,"Raine Fitzgerald retires at 67. Farewell party in the break room.")); T+=A["nrl.raine"]["bank"]; del A["nrl.raine"]; k,c=hire("nrl","analyst",w,"replaces Raine (Tash's shortlist)"); T-=c
        # quarterly review
        if w%13==12:
            hire_mean=min(MEAN+0.02,hire_mean+0.003)
            # coaching
            coaches=[k for k,a in A.items() if roi(a,26)[2]>=20 and roi(a,26)[0]>0]
            learners=sorted([k for k in A if k not in coaches],key=lambda k:roi(A[k],26)[0])[:len(coaches)]
            for l in learners: A[l]["coach_boost"]=min(0.02,A[l]["coach_boost"]+0.003)
            # analysts
            for k in list(A):
                a=A[k]
                if a["role"]=="director": continue
                r_,s_,n_=roi(a,26)
                tenure=w-max(a["hired"],0)
                if SOFT:
                    r52,s52,n52=roi(a,52)
                    bad = tenure>=26 and n52>=150 and r52<-0.15 and a["edge"]+a["coach_boost"]<-0.04+R.gauss(0,0.03)
                    if bad: a["notice"]+=1
                    elif r_>-0.08: a["notice"]=max(0,a["notice"]-1)
                    if a["notice"]==2 and not a.get("moved"):
                        a["moved"]=1; a["coach_boost"]=min(0.02,a["coach_boost"]+0.006); ev.append((w,f"PLAN: {a['name']} ({a['room'].upper()}) moved to a smaller bankroll + coach for 2 quarters instead of the panel"))
                else:
                    if n_>=40 and r_<-0.15: a["notice"]+=1
                    elif r_>-0.05: a["notice"]=0
                if a["notice"]>=(4 if SOFT else 2):
                    fires+=1; ev.append((w,f"FIRED {a['name']} ({a['room'].upper()} {a['role']}), 26-wk ROI {r_*100:.0f}% (panel recommended, Cap signed)")); room=a["room"]; role=a["role"]; T+=A[k]["bank"]; del A[k]
                    if not austerity or sum(1 for x in A.values() if x['room']==room)<4: k2,c=hire(room,role,w,"panel replacement"); T-=c
                elif R.random()<0.012:
                    quits+=1; ev.append((w,f"RESIGNED {a['name']} ({a['room'].upper()}), life moved on")); room=a["room"]; role=a["role"]; T+=A[k]["bank"]; del A[k]
                    k2,c=hire(room,role,w,"replaces a resignation"); T-=c
            # directors
            for room in list(rooms):
                ks=[k for k,a in A.items() if a["room"]==room]
                if not ks: continue
                h=[x for k in ks for x in A[k]["hist"][-26:]]; s=sum(x[0] for x in h); rr=sum(x[1] for x in h)/s if s else 0
                dk=next((k for k in ks if A[k]["role"]=="director"),None)
                if dk is None: continue
                A[dk].setdefault("bad",0); A[dk]["bad"]=A[dk]["bad"]+1 if (s>0 and rr<-0.12 and (not SOFT or w-max(A[dk]["hired"],0)>=26)) else 0
                if A[dk]["bad"]>=(3 if SOFT else 2):
                    fires+=1; ev.append((w,f"FIRED director {A[dk]['name']} ({room.upper()}), room 26-wk ROI {rr*100:.0f}%")); T+=A[dk]["bank"]; del A[dk]
                    cands=sorted([k for k in A if A[k]["room"]==room and roi(A[k],26)[2]>=60],key=lambda k:-roi(A[k],26)[0])
                    if cands and roi(A[cands[0]],26)[0]>-0.03:
                        c0=cands[0]; A[c0]["role"]="director"; promos+=1; ev.append((w,f"PROMOTED {A[c0]['name']} to {room.upper()} director (internal scan)"))
                        k2,c=hire(room,"analyst",w,"backfills the promoted desk"); T-=c
                    else:
                        other=sorted([k for k in A if A[k]["role"] in("deputy","analyst") and A[k]["room"]!=room and roi(A[k],26)[2]>=60 and roi(A[k],26)[0]>0],key=lambda k:-roi(A[k],26)[0])
                        if other:
                            c0=other[0]; old=A[c0]["room"]; A[c0]["room"]=room; A[c0]["role"]="director"; promos+=1; ev.append((w,f"PROMOTED {A[c0]['name']} from {old.upper()} to {room.upper()} director (cross-room)"))
                            k2,c=hire(old,"analyst",w,"backfills the transfer"); T-=c
                        else:
                            k2,c=hire(room,"director",w,"outside hire, no internal pick ready"); T-=c
            # headcount + expansion
            if not austerity and T>250000:
                for room in list(rooms):
                    ks=[k for k,a in A.items() if a["room"]==room]
                    net=sum(x[1] for k in ks for x in A[k]["hist"][-8:])
                    if net>5320 and len(ks)<7: k2,c=hire(room,"analyst",w,f"headcount request approved (room +${net:,.0f} over 8 wks)"); T-=c
                if T>600000 and sum(floor_hist[-26:])>0 and NEWROOMS:
                    rid,rn=NEWROOMS.pop(0); rooms[rid]=None; newrooms+=1; T-=20000; ev.append((w,f"🏗️ NEW ROOM opens: {rn}. Cilla's business case approved by Cap"))
                    for i,role in enumerate(["director","deputy","analyst","analyst","analyst"]): k2,c=hire(rid,role,w,"new room"); T-=c
            if story: q.append((w,d,T,len(A),sum(floor_hist[-13:])))
    return {"W":T+sum(x["bank"] for x in A.values()),"T":T,"broke":broke,"reserve":reserve_breach,"fires":fires,"hires":hires,"promos":promos,"quits":quits,"newrooms":newrooms,"ev":ev,"q":q,"A":A,"floor":sum(floor_hist),"months":months}
def pct(v,p): v=sorted(v); return v[min(len(v)-1,int(p*len(v)))]
def scenario(mean,N):
    global MEAN; MEAN=mean
    res=[run(s) for s in range(N)]
    Ts=[r["T"] for r in res]; med=st.median(Ts); pick=min(range(N),key=lambda i:abs(res[i]["T"]-med)); S=run(pick,story=True)
    ms=[m["month"] for m in res[0]["months"]]; band=[]
    for j,mo in enumerate(ms):
        vals=[r["months"][j] for r in res if len(r["months"])>j]
        band.append({"month":mo,"T_p10":round(pct([v["T"] for v in vals],.1)),"T_med":round(st.median([v["T"] for v in vals])),"T_p90":round(pct([v["T"] for v in vals],.9)),"W_p10":round(pct([v["W"] for v in vals],.1)),"W_med":round(st.median([v["W"] for v in vals])),"W_p90":round(pct([v["W"] for v in vals],.9)),
          "heads_med":st.median([v["heads"] for v in vals]),"floor_cum_med":round(st.median([v["floor_cum"] for v in vals])),"fires_med":st.median([v["fires"] for v in vals]),"n":len(vals)})
    surv={}
    for r in res:
        for k,a in r["A"].items():
            if a["orig"]: surv[k]=surv.get(k,0)+1
    Ws=[r["W"] for r in res]
    return {"W_med":st.median(Ws),"W_p10":pct(Ws,.1),"W_p90":pct(Ws,.9),"mean_edge":mean,"runs":N,"T_med":med,"T_p10":pct(Ts,.1),"T_p90":pct(Ts,.9),"broke_pct":sum(r["broke"] is not None for r in res)/N,
      "reserve_pct":sum(r["reserve"] is not None for r in res)/N,"fires":st.mean(r["fires"] for r in res),"hires":st.mean(r["hires"] for r in res),"promos":st.mean(r["promos"] for r in res),
      "newrooms":st.mean(r["newrooms"] for r in res),"monthly":band,"survival":{k:round(v/N,2) for k,v in surv.items()},
      "story":{"seed":pick,"T":S["T"],"broke":S["broke"],"ev":S["ev"],"q":[(w,str(d),round(T),n,round(f)) for w,d,T,n,f in S["q"]],
               "roster":{k:{"name":a["name"],"room":a["room"],"role":a["role"],"orig":a["orig"]} for k,a in S["A"].items()}}}
if __name__=="__main__" and "--soft" in sys.argv:
    SOFT=True; N=300
    out={"made":"2026-12-06 19:05 Sydney","policy":"soft (Tash/Grace HR rethink)","scenarios":{"typical":scenario(-0.06,N),"trained":scenario(-0.03,N),"sharp":scenario(0.0,N)}}
    json.dump(out,open(os.path.join(H,"forecast-2026-12-06-soft.json"),"w"),indent=1,ensure_ascii=False,default=str)
    for k,v in out["scenarios"].items(): print(k,"worth",round(v["W_med"]),"fires",round(v["fires"]),"hires",round(v["hires"]),"broke",v["broke_pct"])
    sys.exit()
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 300
    out={"made":"2026-12-06 18:40 Sydney","frozen":True,"note":"SPECULATION. Frozen forecast, never re-run over this file; compare with sim/compare.py.","start_treasury":493700,
         "scenarios":{"typical":scenario(-0.06,N),"trained":scenario(-0.03,N),"sharp":scenario(0.0,N)}}
    json.dump(out,open(os.path.join(H,"forecast-2026-12-06.json"),"w"),indent=1,ensure_ascii=False,default=str)
    for k,v in out["scenarios"].items(): print(k,"worth",round(v["W_med"]),round(v["W_p10"]),round(v["W_p90"]),"treasury",round(v["T_med"]),round(v["T_p10"]),round(v["T_p90"]),v["broke_pct"],v["reserve_pct"],round(v["fires"]),round(v["hires"]),round(v["newrooms"],2))
