"""NFL weekly TD scorer map (Cap: single-game SGMs built on each team's main TD scorers).
Merges season rushing + receiving rows (ESPN stat leader pages, top 50 each) into crew/nfl/players.json,
then writes crew/nfl/td-map-<week>.md: for every game on the slate, each team's main TD threats with
TDs/game, touches/game, a Poisson anytime-TD estimate (1 - e^-rate, shrunk 25% toward the league
average for skill players so hot streaks don't run away) and the fair price.
  python3 crew/nfl/td_map.py <rush.txt> <rec.txt> <week-label> "AWAY@HOME,AWAY@HOME,..."
Row formats: rush "Name|TEAM|POS|GP|ATT|YDS|TD", rec "Name|TEAM|POS|GP|REC|TGT|YDS|TD"."""
import sys,json,math,os
H=os.path.dirname(os.path.abspath(__file__))
rush,rec,week,games=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4].split(',')
P=json.load(open(f"{H}/players.json")) if os.path.exists(f"{H}/players.json") else {}
P.setdefault('players',{}); P['source']="ESPN NFL stat leaders (rushing, receiving), 2026 regular season"; P['updated']=week
def row(n,t,pos,gp):
    t=t.split('/')[-1]; e=P['players'].setdefault(n,{}); e.update(team=t,pos=pos,gp=max(int(gp),e.get('gp',0))); return e
for l in open(rush):
    n,t,pos,gp,att,yds,td=l.strip().split('|'); e=row(n,t,pos,gp); e.update(rush_att=int(att),rush_yds=int(yds.replace(',','')),rush_td=int(td))
for l in open(rec):
    n,t,pos,gp,r,tg,yds,td=l.strip().split('|'); e=row(n,t,pos,gp); e.update(rec=int(r),tgt=int(tg),rec_yds=int(yds.replace(',','')),rec_td=int(td))
LEAGUE=0.30  # rough anytime-TD rate per game for a featured skill player
for n,e in P['players'].items():
    td=e.get('rush_td',0)+e.get('rec_td',0); gp=e['gp'] or 1
    e['tot_td']=td; e['td_pg']=round(td/gp,2); e['touches_pg']=round((e.get('rush_att',0)+e.get('rec',0))/gp,1)
    e['rec_yds_pg']=round(e.get('rec_yds',0)/gp,1); e['rush_yds_pg']=round(e.get('rush_yds',0)/gp,1)
    p=1-math.exp(-td/gp); e['anytime_est']=round(0.75*p+0.25*LEAGUE,2); e['src']='leaders'
    if e.get('logs'):   # game logs win: real games-with-a-TD rate, shrunk with a 4-game prior
        L_=e['logs']; td=sum(g.get('td',0) for g in L_); gp=len(L_); sc=sum(g.get('td',0)>0 for g in L_)
        e.update(tot_td=td,gp=gp,rush_td=sum(g.get('rush_td',0) for g in L_),rec_td=sum(g.get('rec_td',0) for g in L_),
                 td_pg=round(td/gp,2),touches_pg=round(sum(g.get('rush_att',0)+g.get('rec',0) for g in L_)/gp,1),
                 rec_yds_pg=round(sum(g.get('rec_yds',0) for g in L_)/gp,1),rush_yds_pg=round(sum(g.get('rush_yds',0) for g in L_)/gp,1),
                 anytime_est=round((sc+LEAGUE*4)/(gp+4),2),scored_in=f"{sc}/{gp}",src='logs')
json.dump(P,open(f"{H}/players.json",'w'),indent=1,ensure_ascii=False)
out=[f"# NFL TD scorer map, {week}\n","Source: ESPN season stat leaders (top 50 rushers, top 50 receivers), so depth players outside the top 50 are missing: check the depth chart and injuries before using it. Players marked ✓ use their real game logs (games with a TD, shrunk with a 4-game prior). Others use the leader pages, whose name/stat matching is UNRELIABLE (Gibbs showed 9 rush TDs there vs 16 in his log): pull the log before betting any unmarked player. Fair price = 1/est. **Pre-game only. Research, not guarantees.** Gambling Help Online 1800 858 858.\n"]
for g in games:
    a,h=g.split('@'); out.append(f"\n## {a} @ {h}\n\n| Team | Player | Pos | TD (rush/rec) | TD/g | Touches/g | Rec yds/g | Rush yds/g | Anytime est | Fair $ |\n|---|---|---|---|---|---|---|---|---|---|")
    for t in (a,h):
        ps=sorted([(n,e) for n,e in P['players'].items() if e['team']==t and e['tot_td']>0],key=lambda x:-x[1]['anytime_est'])[:4]
        if not ps: out.append(f"| {t} | (nobody in the top-50 lists) | | | | | | | | |")
        for n,e in ps:
            out.append(f"| {t} | {n}{' ✓' if e.get('src')=='logs' else ''} | {e['pos']} | {e['tot_td']} ({e.get('rush_td',0)}/{e.get('rec_td',0)}) | {e['td_pg']} | {e['touches_pg']} | {e['rec_yds_pg']} | {e['rush_yds_pg']} | {e['anytime_est']:.0%} | ${1/e['anytime_est']:.2f} |")
open(f"{H}/td-map-{week}.md",'w').write("\n".join(out)+"\n"); print(f"{len(P['players'])} players; wrote td-map-{week}.md")
