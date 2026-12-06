"""Loads NFL game logs (ESPN player gamelog page via WebFetch) into crew/nfl/players.json through players_db.
Rows: "GAME# OPP RUSH_ATT RUSH_YDS RUSH_TD REC TGT REC_YDS REC_TD" (game number in season order).
Game logs beat the leader pages: ESPN's leader tables split names from stats, so their row matching can be
wrong (Gibbs: leaders page said 9 rush TDs, his game log says 16). td_map.py prefers logs when present.
  python3 crew/nfl/logs_import.py "Jahmyr Gibbs" DET RB gibbs.txt"""
import sys,json,os,subprocess,tempfile
name,team,pos,path=sys.argv[1:5]; H=os.path.dirname(os.path.abspath(__file__))
logs=[]
for l in open(path):
    p=l.split()
    if len(p)<9: continue
    g=dict(date=f"2026-g{int(p[0]):02d}",opp=p[1],rush_att=int(p[2]),rush_yds=int(p[3]),rush_td=int(p[4]),rec=int(p[5]),tgt=int(p[6]),rec_yds=int(p[7]),rec_td=int(p[8]),team=team)
    g['td']=g['rush_td']+g['rec_td']; g['scrim_yds']=g['rush_yds']+g['rec_yds']; logs.append(g)
f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); json.dump(logs,f); f.close()
subprocess.run([sys.executable,os.path.join(os.path.dirname(H),'players_db.py'),'add','nfl',name,f.name],stdout=subprocess.DEVNULL,check=True)
P=json.load(open(f"{H}/players.json")); e=P['players'][name]; e['pos']=pos; e['team']=team
json.dump(P,open(f"{H}/players.json",'w'),indent=1,ensure_ascii=False)
print(f"{name}: {len(logs)} games, {sum(g['td'] for g in logs)} TDs ({sum(g['rush_td'] for g in logs)} rush / {sum(g['rec_td'] for g in logs)} rec), scored in {sum(g['td']>0 for g in logs)}/{len(logs)}")
