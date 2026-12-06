import json,os,re
c=json.load(open('/tmp/cands.json')); d=json.load(open('den.json'))
FOLD={"nfl":"nfl-directors","nba":"nba-interviews","tennis":"tennis-interviews","nrl":"nrl-interviews","mlb":"mlb-interviews","nhl":"nhl-interviews","cricket":"cricket-interviews","racing":"racing-interviews","ufc":"ufc-interviews","soccer":"soccer-interviews","boardroom":"accountant-interviews","lobby":"hr-interviews"}
B={x['who']:x for x in d['birthdays']}
mor=d['morale']['now']; car=d['career']
fr=json.load(open('friends.json'))['people']
staff=sorted(set(mor)|{"mlb.gus","boss.tash"})
def cand(who):
    r,s=who.split('.')
    k=f"{FOLD.get(r)}/{s}"
    if k in c: return c[k]
    for kk,v in c.items():
        if kk.split('/')[1]==s: return v
    return None
def lst(x):
    if isinstance(x,list): return x
    if not x: return []
    return [x]
def bar(v,n=10):
    try: v=int(v)
    except: return str(v)
    return "█"*v+"░"*(n-v)+f" {v}/10"
LOOKW={"hair":"Hair","fh":"Facial hair","mouth":"Expression","outfit":"Outfit","acc":"Accessories"}
def look(l):
    if isinstance(l,str): return [l]
    if not isinstance(l,dict): return []
    out=[]
    for k,lab in LOOKW.items():
        v=l.get(k)
        if v and v!="none": out.append(f"{lab}: {', '.join(v) if isinstance(v,list) else v}")
    pal=l.get('pal',{})
    if pal.get('s'): out.append(f"Skin tone (portrait palette): {pal['s']}")
    return out
def teams(t):
    out=[]
    for x in lst(t):
        if isinstance(x,dict): out.append(f"**{x.get('t')}** ({x.get('l','')}): {x.get('why','')}")
        else: out.append(str(x))
    return out
def find_title(who):
    t=car.get('titles',{}); return t.get(who) if isinstance(t,dict) else None
def section(title,items):
    items=[i for i in items if i]
    if not items: return ""
    return f"\n## {title}\n"+"\n".join(f"- {i}" for i in items)+"\n"
def build(who,v):
    r=who.split('.')[0]; b=B.get(who,{})
    name=v.get('name',who); age=b.get('age',v.get('age'))
    m=v.get('m') or {}
    pub=[f"# {name}",f"*{v.get('tag','')}*","",
         "> **Character sheet.** The PUBLIC part is what coworkers would plausibly know (they get a copy). The PRIVATE part is only for this agent. Keep everything consistent with the logs.",""]
    pub.append(section("Identity",[f"ID: `{who}`",f"Room: **{r.upper()}**"+(f" · Title: {find_title(who)}" if find_title(who) else ""),f"Age: **{age}**",f"Birthday: {v.get('bday') or b.get('date','')}"+(f" · Retires: {b.get('retires_in')} (at 67)" if b.get('retires_in') else ""),f"From: {v.get('from','')}",f"Faith / beliefs: {v.get('belief','')}"]))
    pub.append(section("Appearance (matches their portrait sprite)",look(v.get('look'))))
    if m: pub.append("\n## Ability scores\n"+"\n".join(f"- {k}: `{bar(val)}`" for k,val in m.items())+f"\n- Morale now: `{bar(mor.get(who,8))}`\n")
    pub.append(section("At work",[f"**Edge:** {v.get('edge','')}"]+[f"Room habit: {x}" for x in lst(v.get('room'))]+([f"Office-comp style: {v.get('comp')}"] if v.get('comp') else [])))
    pub.append(section("Personality",[v.get('pers','')]))
    pub.append(section("Voice and catchphrases",[v.get('voice','')]+[f"\"{x}\"" for x in lst(v.get('lines'))]))
    pub.append(section("Teams they love (and why)",teams(v.get('teams'))))
    pub.append(section("Hobbies",lst(v.get('hobbies'))))
    pub.append(section("Quirks everyone notices",lst(v.get('quirks'))))
    pub.append(section("Who they click with / clash with",[f"Clicks: {v.get('clicks','')}",f"Clashes: {v.get('clashes','')}"]))
    pub.append(section("History (what they'd tell you over a drink)",[v.get('story','')]))
    fs=fr.get(who,{}).get('friends',[])
    if fs: pub.append(section("Current relationships (from the friendship board)",[f"{x['name']}: {x['level']} ({x['score']:+d})" for x in fs]))
    priv=["\n---\n# PRIVATE (only this agent reads this)",section("Flaws they know about themselves",lst(v.get('flaws'))),
          section("What Tash wrote about them at hiring",[ (f"Grade {v['tash'].get('grade')} · {v['tash'].get('role','')}: {v['tash'].get('verdict','')}" if isinstance(v.get('tash'),dict) else str(v.get('tash',''))) ]),
          section("Ambitions",[str(car.get('ambitions',{}).get(who,''))] if isinstance(car.get('ambitions'),dict) and car['ambitions'].get(who) else []),
          "\n## Fears, secrets and private goals\n- (The agent writes these in first person as they emerge in sessions. Never invent them for show; let them grow out of what happens.)\n"]
    return "\n".join(x for x in pub+priv if x)
def card(who,v):
    b=B.get(who,{}); r=who.split('.')[0]
    lk="; ".join(look(v.get('look'))[:4])
    t=", ".join(x.get('t') if isinstance(x,dict) else str(x) for x in lst(v.get('teams')))
    return f"**{v.get('name')}**, {b.get('age',v.get('age'))}, {r.upper()}. {v.get('tag','')}. Looks: {lk}. Teams: {t}. Voice: {v.get('voice','')} Quirks: {'; '.join(lst(v.get('quirks'))[:2])}. Full public sheet: `crew/sheets/{who}.md` (read only the PUBLIC part)."
cards={}
for who in staff:
    v=cand(who)
    if who in("lobby.kiko","boss.tash"):
        src='/mnt/project-files/bartender/kiko-hartley-agent-brief.md' if who=="lobby.kiko" else '/mnt/project-files/head-boss/tash-boudreaux-agent-brief.md'
        txt=open(src).read()
        b=B.get(who,{})
        head=f"# {'Kiko “Bubbles” Hartley' if who=='lobby.kiko' else 'Latasha “Tash” Boudreaux'}\n\n> Character sheet. Built from the hiring brief (below). The PUBLIC part is what coworkers know.\n\n## Identity\n- ID: `{who}`\n- Age: **{b.get('age', 38 if who=='boss.tash' else 26)}**\n- Birthday: {b.get('date','')}\n- Morale: `{bar(mor.get(who,9))}`\n"
        fs=fr.get(who,{}).get('friends',[])
        rel=section("Current relationships",[f"{x['name']}: {x['level']} ({x['score']:+d})" for x in fs])
        open(f"sheets/{who}.md","w").write(head+rel+"\n## Full brief (public: personality, look, voice, history)\n"+txt+"\n\n---\n# PRIVATE\n## Fears, secrets and private goals\n- (Written in first person as they emerge.)\n")
        cards[who]=(f"**Kiko “Bubbles” Hartley**, {b.get('age',26)}, lobby bartender and receptionist (Cap's spy). Looks: pink clown, polka-dot bikini, neck ruff, pink space buns with a bow, heart cheek paint. Teams: Hanshin Tigers, Gold Coast Titans. Quirks: pink notebook of everyone's drinks and teams; honks a tiny bike horn. Sheet: `crew/sheets/lobby.kiko.md`" if who=="lobby.kiko" else
                    f"**Tash Boudreaux**, {b.get('age',38)}, Head Boss. New Orleans coach energy: 'baby', 'y'all', 'Who dat'. Teams: Saints, LSU, Pelicans, Roosters (hates the Falcons). 'We don't chase, we reload.' Sheet: `crew/sheets/boss.tash.md`")
        continue
    if not v: print("no data",who); continue
    open(f"sheets/{who}.md","w").write(build(who,v)); cards[who]=card(who,v)
json.dump(cards,open('sheets/_cards.json','w'),indent=1,ensure_ascii=False)
# seed colleague files: every agent gets every other agent's card
for a in staff:
    for bb in staff:
        if a==bb or bb not in cards: continue
        p=f"people/{a}/{bb}.md"; os.makedirs(f"people/{a}",exist_ok=True)
        s=open(p).read() if os.path.exists(p) else f"# {a.split('.')[1].capitalize()} about {bb.split('.')[1].capitalize()}\n\n## How I feel\n- Level: **Colleagues** (0). Haven't really met yet.\n\n## Conversations we've been in together (newest last)\n"
        if "## Who they are (their character sheet)" in s: continue
        s=s.replace("\n## How I feel",f"\n## Who they are (their character sheet)\n{cards[bb]}\n\n## How I feel",1)
        open(p,'w').write(s)
print(len(cards),"sheets")
