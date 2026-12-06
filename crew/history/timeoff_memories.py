"""One-off (6 Dec 2026): backfills time-off memories for the two years together (since late 2024), because Cap asked
"give them memories of sick days, annual leave and public holidays". It's grounded in each agent's sheet (hometown, hobbies, teams, history).
Writes crew/people/<agent>/_timeoff.md. Idempotent: it skips agents who already have the file. Don't re-run for existing agents.
Going forward, real leave taken in runs is appended to the same file (PLAYBOOK "Leave, payroll and benefits")."""
import os,re,random,json
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def sec(txt,name):
    m=re.search(r"^## "+re.escape(name)+r"[^\n]*\n(.*?)(?=^## |\Z)",txt,re.S|re.M); return m.group(1).strip() if m else ""
def bullets(s): return [re.sub(r"\*\*|\(.*?\)","",b.strip("- ").strip()).strip() for b in s.splitlines() if b.strip().startswith("-")]
PH=[("Australia Day 2025 (Sun 26 Jan, observed Mon 27 Jan)","the den's first proper holiday BBQ. Rafi burnt the onions and Kiko made everyone wear thongs to the break room"),
    ("Anzac Day 2025 (Fri 25 Apr)","the dawn service, then two-up in the break room for lollies. Raine told everyone about her granddad's medals"),
    ("King's Birthday 2025 (Mon 9 Jun)","a long weekend. Half the floor slept in, and the other half argued about Origin Game 2"),
    ("Labour Day 2025 (Mon 6 Oct)","the long weekend straight after the NRL Grand Final. Everyone was hoarse"),
    ("Christmas Day 2025","the den's first Christmas together. Kiko's Secret Santa went chaotic, Tony wasn't hired yet, and somebody's mum sent a pavlova"),
    ("Boxing Day 2025","the Boxing Day Test on the break-room screen, with Marlon calling every ball like a commentator"),
    ("Easter Monday 2026 (6 Apr)","the Easter egg hunt in the lobby. Mo found the most and quietly gave half of them away"),
    ("Australia Day 2026 (Mon 26 Jan)","the second Australia Day BBQ, the one where the pinball machine got its first high-score board")]
SICK=["a 24-hour bug. They spent the day on the couch rewatching old games and texting the room 'don't touch my slips'",
      "a migraine. They lay in a dark room, and Grace sent a soup-delivery voucher (pretend) with a note",
      "a cold that turned into a week of man-flu jokes from the whole room when they came back",
      "a carer's day for a sick family member. The director covered their desk without being asked",
      "food poisoning after a dodgy servo pie. The room still brings it up",
      "a dentist emergency (a cracked molar). They came back numb and tried to argue a line with half a face",
      "a doona day before the doona-day rule existed. Grace pretended not to notice, then later made it official"]
TRIP=["went home to {home} for two weeks. They saw family, ate everything they missed, and came back homesick for a few days",
      "took a road trip down the south coast. No phone for a week, which nearly killed them",
      "did a long weekend in the Blue Mountains, mostly for {hobby}",
      "spent a week fully on {hobby}, and came back insufferable about it",
      "flew out to watch {team} play live. It's still their favourite story at the bar",
      "took ten days in Bali with mates and came back sunburnt with a carved wooden bottle opener for the room",
      "had a staycation in Sydney: the ferry to Manly, a museum and a long lunch, and slept till 10 every day"]
def write(w):
    sp=os.path.join(H,"sheets",w+".md"); pd=os.path.join(H,"people",w)
    if not os.path.exists(sp) or not os.path.isdir(pd): return False
    out=os.path.join(pd,"_timeoff.md")
    if os.path.exists(out): return False
    t=open(sp).read(); name=t.splitlines()[0].lstrip("# ").strip()
    home=(re.search(r"From: (.+)",t) or re.search(r"from: (.+)",t,re.I))
    home=home.group(1).split(". Now")[0].split(",")[0].strip() if home else "home"
    hobs=bullets(sec(t,"Hobbies")) or ["their hobbies"]; teams=[re.sub(r"\s*$","",b.split(":")[0]) for b in bullets(sec(t,"Teams they love"))] or ["their team"]
    r=random.Random("timeoff-"+w)
    pool=TRIP if "Now in" in (re.search(r"From: (.+)",t).group(1) if re.search(r"From: (.+)",t) else "") else [x for x in TRIP if "{home}" not in x]
    trips=r.sample(pool,2); ph=r.sample([x for x in PH],2)
    if ph[0][0].split()[0]==ph[1][0].split()[0]: ph=[ph[0],next(x for x in PH if x[0].split()[0]!=ph[0][0].split()[0])]
    sick=r.choice(SICK)
    def f(s): return s.format(home=home,hobby=r.choice(hobs).lower(),team=r.choice(teams))
    lines=[f"# {name}: time off I remember","*Part of the two years together (since late 2024). They mention these naturally: \"remember when I was off with…\". New leave gets appended below.*","",
      f"- **Annual leave, mid-2025:** {f(trips[0])}.",
      f"- **{ph[0][0]}:** {ph[0][1]}.",
      f"- **Sick day, 2025:** {sick}.",
      f"- **{ph[1][0]}:** {ph[1][1]}.",
      f"- **Annual leave, 2026:** {f(trips[1])}.","","## Leave since 6 Dec 2026 (live)",""]
    open(out,"w").write("\n".join(lines)+"\n"); return True
n=0
for f in sorted(os.listdir(os.path.join(H,"sheets"))):
    if f.endswith(".md") and not f.startswith("_"):
        n+=write(f[:-3])
print("written",n)
