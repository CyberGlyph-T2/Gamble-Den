"""Sportsbet-style bet slips (Cap, 5 Dec: "make them look neater, like Sportsbet").
Each bet becomes a clean slip: legs grouped by player in short form, then price, stake and return.
  Christian McCaffrey: Anytime TD + 40+ Rush Yds
  George Kittle: 40+ Rec Yds
  SGM @1.86 (est.) · $100 → returns $186.00
Under each slip: a 1-2 sentence "blurb" (bets.json field) written like a sports-article preview, not a stats dump.
The long reasoning and log stats go further down, under "The workings".
  python3 crew/slates/slips.py <room> <YYYY-MM-DD>   → writes slates/<room>/<date>-slips.md, prepends slips to <date>.md,
                                                      and rewrites the room feed's card lines in slip form
Use slip_lines(bet) from any script that shows a bet."""
import json,os,re,sys
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHORT=[(r"To Score (\d+)\+ Points","\\1+ Pts"),(r"To Record (\d+)\+ Rebounds","\\1+ Reb"),(r"To Record (\d+)\+ Assists","\\1+ Ast"),
       (r"To (?:Make|Hit) (\d+)\+ Threes","\\1+ Threes"),(r"To Record (\d+)\+ Blocks","\\1+ Blk"),(r"(\d+)\+ Points \+ Rebounds \+ Assists","\\1+ PRA"),
       (r"(\d+)\+ rush yds","\\1+ Rush Yds"),(r"(\d+)\+ rec yds","\\1+ Rec Yds"),(r"(\d+)\+ receptions","\\1+ Receptions"),(r"(\d+)\+ pass yds","\\1+ Pass Yds"),
       (r"Anytime TD","Anytime TD")]
def short(m):
    for a,b in SHORT:
        if re.fullmatch(a,m,flags=re.I): return re.sub(a,b,m,flags=re.I)
    return m
def order(m):  # Sportsbet lists the TD/scorer leg first, then milestones
    return 0 if "TD" in m or "Goal" in m else 1
def grouped(bet):
    g={}
    for l in bet['legs']: g.setdefault(l['player'],[]).append(short(l['milestone']))
    return [(p,sorted(ms,key=order)) for p,ms in g.items()]
def oneline(bet):  # for feed cards: "CMC: Anytime TD + 40+ Rush Yds · Kittle: 40+ Rec Yds"
    return " · ".join(f"{p}: {' + '.join(ms)}" for p,ms in grouped(bet))
def slip_lines(bet):
    who="Room bank" if bet['type']=='team' else bet['who'].split('.')[1].capitalize()
    game=" / ".join(g.split(' (')[0] for g in bet['games'])
    kind=bet.get('bet_label') or ("SGM" if len(bet['games'])==1 else "Multi")
    price=bet.get('actual_price') or bet['est_price']; est="" if bet.get('actual_price') else " (est.)"
    st={"pending":"","won":" ✅ WON","lost":" ❌ LOST","void":" ↩ VOID"}.get(bet['status'],"")
    L=[f"**{who}** · {game}{st}","```"]
    w=max(len(p) for p,_ in grouped(bet))
    for p,ms in grouped(bet): L.append(f"{p.ljust(w)}  {' + '.join(ms)}")
    L+=[f"{kind} @{price:.2f}{est} · ${bet['stake']:.0f} → returns ${bet['stake']*price:,.2f}","```"]
    if bet.get('blurb'): L.append(f"*{bet['blurb']}*")
    return L
def main(room,date):
    B=[b for b in json.load(open(f"{H}/ledger/bets.json"))['bets'] if b['room']==room and date.replace('-','') in b['id']]
    B.sort(key=lambda b:(b['type']!='team',b['who']))
    out=[f"# {room.upper()} slips · {date}\n","Sportsbet-style. Prices are est. until checked in the Sportsbet app. Pretend money. Pre-game only. Research, not guarantees. **Gambling Help Online 1800 858 858.**\n"]
    for b in B: out+=slip_lines(b)+[""]
    txt="\n".join(out); open(f"{H}/slates/{room}/{date}-slips.md","w").write(txt)
    p=f"{H}/slates/{room}/{date}.md"
    if os.path.exists(p):
        s=open(p).read(); s=re.sub(r"(?s)<!-- slips -->.*?<!-- /slips -->\n*","",s)
        open(p,"w").write("<!-- slips -->\n"+txt+"\n---\n## The workings (reasoning, log stats, versions)\n<!-- /slips -->\n\n"+s)
    fp=f"{H}/feeds/{room}.json"
    if os.path.exists(fp):
        f=json.load(open(fp)); byline={}
        for b in B: byline[b['id']]=oneline(b)+f" · @{(b.get('actual_price') or b['est_price']):.2f}"+("" if b.get('actual_price') else " est.")
        for c,b in zip([c for c in f.get('card',[])],[]): pass
        for c in f.get('card',[]):
            who=c['pick'].split(' · ')[0].lower()
            for b in B:
                bw="team" if b['type']=='team' else b['who'].split('.')[1]
                if (who.startswith('team') and bw=='team') or who==bw:
                    c['line']=byline[b['id']]
                    if b.get('blurb'): c['why']=b['blurb']
        json.dump(f,open(fp,"w"),indent=1,ensure_ascii=False)
    print(txt)
if __name__=="__main__": main(sys.argv[1],sys.argv[2])
