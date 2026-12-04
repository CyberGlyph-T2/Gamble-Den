"""Keeps every crew/people/<me>/<other>.md file complete when someone new joins:
 - adds the CIA-style redacted private side if it's missing (bars lift only from logged moments)
 - syncs the 'Level' line under How I feel with the current friendship score in den.json
Run after relationship_files.py.   python3 crew/people_sync.py"""
import json,os,glob,re
H=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(f"{H}/den.json"))
LV=d['friendship']['levels']
score={}
for x in d['cross_room']: score[(x['a'],x['b'])]=score[(x['b'],x['a'])]=(x['score'],x.get('note',''))
BLOCK=("## Their private side (REDACTED until I genuinely learn it)\n"+"- Private flaw: ████████  *(redacted)*\n"*3+
"- Tash's private hiring verdict: ████████████████████████████  *(redacted)*\n- Fear / secret: ████████  *(redacted)*\n"
"- *To lift a bar: replace it with what I learned, plus `(learned YYYY-MM-DD in <conversation/log>)`. Only lift it from a real logged moment, never by guessing.*\n\n")
n1=n2=0
for p in glob.glob(f"{H}/people/*/*.md"):
    me=p.split('/')[-2]; other=os.path.basename(p)[:-3]
    if other.startswith('_'): continue
    s=open(p).read(); o=s
    if "REDACTED" not in s and "## How I feel" in s:
        s=s.replace("## How I feel",BLOCK+"## How I feel",1); n1+=1
    if (me,other) in score and "Haven't really met yet" in s:
        sc,note=score[(me,other)]
        s=re.sub(r"- Level: \*\*Colleagues\*\* \(0\)\. Haven't really met yet\.",f"- Level: **{LV[str(sc)]}** ({sc:+d}). {note}",s); n2+=1
    if s!=o: open(p,'w').write(s)
print(f"redaction blocks added: {n1}, levels synced: {n2}")
