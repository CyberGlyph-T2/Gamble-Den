"""Turn compact ESPN game-log lines ("MM/DD OPP MIN PTS REB AST 3PM [BLK]") into players_db logs.
  python3 crew/stats_import.py nba "Deni Avdija" POR file.txt [season_start_year]"""
import sys,json,subprocess,os,tempfile
room,name,team,path=sys.argv[1:5]; y0=int(sys.argv[5]) if len(sys.argv)>5 else 2026
logs=[]
for ln in open(path):
    p=ln.split()
    if len(p)<7: continue
    m,d=map(int,p[0].split('/')); yr=y0 if m>=7 else y0+1
    g={"date":f"{yr}-{m:02d}-{d:02d}","opp":p[1],"min":int(p[2]),"pts":int(p[3]),"reb":int(p[4]),"ast":int(p[5]),"3pm":int(p[6]),"team":team}
    if len(p)>7: g["blk"]=int(p[7])
    logs.append(g)
f=tempfile.NamedTemporaryFile('w',suffix='.json',delete=False); json.dump(logs,f); f.close()
subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'players_db.py'),'add',room,name,f.name],stdout=subprocess.DEVNULL,check=True)
print(f"{name}: {len(logs)} games loaded")
