# COMMON bible: rules for every bet, every room

Read this before every slate, then your room's bible, then your lessons file. Last full rewrite: 19 Dec 2026. Additions go at the bottom ("Added by the floor"). Tash signs off on changes here, and Cap's lines go straight in.

---

## 1. The pre-bet checklist (every leg, every room)
Tick all ten, or write why a leg is still on without one. The director's sign-off line quotes it ("bible check: 10/10" or "9/10, no weather data, indoor anyway").

1. **Playing?** Confirmed in the lineup or team list, not just "expected". No minutes limit, no snap or pitch count, no late fitness test pending. A no-show is the cheapest way to lose a multi.
2. **Role.** Minutes, snaps, overs, TOI or carries over the last 3 to 5 games, not just the season average. Has a teammate's injury or return changed his share?
3. **Database hit rate.** Season, last 10 and last 5 for this exact line, from `crew/<room>/players.json` or the game logs. Quote it: "Cook 80+ rush yds: 9/14 season, 4/5 last 5".
4. **Matchup.** The opponent's defence against this exact thing (rush yards allowed, threes allowed, shots against, bowling to left-handers). Ranks are a start. Per-play or per-possession numbers are better.
5. **Game script.** Who's favoured, by how much, and what the total says. Big favourites run the ball and rest stars late. Big underdogs throw and play fast. Does this leg need the game to go one particular way?
6. **Tactics and play calling.** What the coach actually does (pass rate over expected, pace, rotation patterns, set-piece routines, bowling plans). Did the play caller, coordinator or manager change recently?
7. **Conditions.** Weather (wind matters most), roof or dome, pitch or track, altitude, travel, time zone, back-to-backs, short rest.
8. **Motivation.** Clinched, eliminated, resting starters, dead rubber, tanking, rivalry, a coach on the hot seat, a player near a contract bonus or milestone.
9. **Officials.** Referee or umpire tendencies where they move the market (penalties, cards, free throws, power plays, sin bins).
10. **Price.** Our fair price (1/probability) beats Sportsbet's. "No edge, no bet." Then check the line hasn't already moved past our number. We don't chase.

## 2. Multi and SGM maths (Cap's slips live here)
- **Every leg multiplies the risk.** Six legs at 85% each hit only 38% of the time together. Ten legs at 90% hit 35%. Write the combined probability on every slip next to the price.
- **Break-even hit rate = 1 / decimal odds.** A $4.00 multi needs to land 25% of the time to break even. Cilla shows this next to every analyst's real hit rate.
- **Correlation cuts both ways.** Legs that need the same game script (QB yards plus his WR's yards, a star's points plus team over) rise together. That's why they're good together, and also why Sportsbet's SGM price shaves them. Legs that fight each other (RB 100 rush yds plus his QB 300 pass yds) quietly drag a slip down.
- **Low milestone legs are not free.** A 30+ receiving yards leg on a WR with 4 targets a game misses about one week in four. Low lines are best on players with steady volume (targets, minutes, overs), never on boom-or-bust usage.
- **Ladder up, don't stack up.** One player's main line is usually safer than adding a fourth or fifth player's thin leg. Cut the weakest leg before you add another.
- **Fewer legs when the data is thin.** Early season, new coach, new team, returning from injury: shorten the slip.

## 3. Settlement rules: know them before you bet
- **Read Sportsbet's rules for that market before you rely on it.** Check what happens to a leg if a player doesn't take the field, whether overtime or extra time counts, and how rain-shortened or abandoned games settle. Don't assume, because the rules differ by sport and by market.
- General patterns to confirm on the day: NBA and NFL player props usually include overtime. NHL markets can be "regulation only" or "including OT and shootout", so read the label. Soccer is usually 90 minutes plus stoppage time, with extra time excluded. Cricket can be cut by rain (DLS) and has "match must start" or "player must face a ball" rules. Racing scratchings bring a refund and deductions on the other runners.
- Log the rule that applied on any bet that settles strangely in your lessons file.

## 4. Things everyone forgets (Cap's "even things I missed")
- **Late news after lock.** Recheck injuries in the last hour before start. Morning-of scratches, NBA late rest calls, NFL inactives 90 minutes before kickoff, soccer lineups an hour out, cricket toss and XI, racing scratchings and jockey changes, UFC weigh-in misses.
- **Teammate injuries matter as much as the player's own.** When the TE is out, someone soaks up those targets. When the star sits, the usage goes somewhere. When the No. 1 goalie or keeper sits, the backup changes everything.
- **Backups and replacements on the other side.** A backup QB, a third-string centre, a makeshift back line or a debutant bowler is often the biggest edge on the slate.
- **Rest and travel.** Back-to-backs, short weeks (Thursday NFL), long flights, time-zone hops, fourth game in six nights, altitude (Denver, Utah, Mexico City), the last game before Christmas or a break.
- **Motivation late in the season.** Clinched teams rest starters. Eliminated teams try kids. Coaches on the hot seat do weird things. Players chase stat bonuses in the final weeks.
- **Weather, and the roof.** Wind over about 25 km/h (15 mph) hurts passing and kicking. Heat and humidity hurt late running and stamina. Rain changes tracks, pitches and pitch speed. Check the roof is actually closed.
- **Sample size.** Three good games isn't a trend. Shrink small samples toward the season or career number.
- **Regression.** Shooting, finishing and TD rates far above expected (xG, xFG, red-zone share) fall back. Bet the volume, not the hot finishing.
- **Narratives are noise until the data agrees.** Revenge games, "must-win", primetime, "he's due". Don't bet a story without a number behind it.
- **Stale data.** Many free pages show last season's numbers. Check the season on every page before you use it (the 2025 vs 2026 trap has caught us already).
- **Name mix-ups.** Leader pages misattribute stats. Trust player game logs over leader pages.
- **Public money.** Popular teams and players (the Cowboys, the Lakers, a star's points line) are often priced short. Fading the public alone isn't a strategy, but don't pay a premium to join it.
- **Time zones.** All lock times are in Sydney time (AEDT is UTC+11 in summer). US Sunday 1pm ET is Monday 5am Sydney.

## 5. Price and market rules
- **Odds source is Sportsbet only** (Cap's choice). Use other sites to read lines and movement, but price our bets at Sportsbet.
- **Closing line value (CLV).** Record the price we took and the price at the start. If we beat the close over time, the process is sound even through losing weeks.
- **No chasing, no doubling up after a loss.** Stake the plan.
- **Paper bankrolls only during the trial.** Every bet is logged with Cilla before the start, with stake, price, legs and the bible check line.

## 6. The paper trail (how we get better)
- Every slip cites its database numbers for each leg.
- After settlement, every leg gets a line in the analyst's lessons file: threshold vs actual, hit or miss, and why.
- Every miss that a checklist item would have caught goes into "Added by the floor" as a TRAP, so nobody repeats it.
- "Us vs the models": log the second-opinion desk's view next to ours.

## 7. Second-opinion desk (free sources only)
Free public models and projections are another voice, never the answer: ESPN FPI and BPI, MoneyPuck, Dimers, Stats Insider, FBref, Understat, ClubElo, Tennis Abstract, Tapology, Racenet ratings, ESPNcricinfo. When we disagree with them, someone writes down why.

---

## Added by the floor
Format: `- YYYY-MM-DD · Name (room) · TAG · what · source · why`. Tags: CHECK, SOURCE, TRAP, STAT, RULE.

- 2026-12-19 · Cap · RULE · If it's a betting-wide thing it goes in COMMON. If it's a local room thing it stays local. Cap and every agent can add places to research and things to check for accuracy. · Cap, project chat
- 2026-12-19 · Claude (maintenance) · TRAP · Many free injury and team-news pages still show the 2025-26 season at the top of search results (seen today on an EPL "GW17 injuries" page). Check the date on the page before using it. · bible build
