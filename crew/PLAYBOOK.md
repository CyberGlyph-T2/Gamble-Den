# Den crew playbook (NFL and NBA rooms, break room)

> **Schedule (Cap, 13 Dec):** the crew runs twice a day, 7:57am and 4:57pm Sydney. Older references to hourly, 3-hourly, 7pm, 10:57pm or "quick" runs map to these two: morning = injury checks and locks, afternoon = settlements, next-day slates, mentoring, Tash's wants list, Sunday pay sweep.


How room sessions run. The NFL section below is the template, and the NBA room follows the same flow with its own lanes (see "NBA room"). A scheduled session follows this file from top to bottom. Everything uses free public sources. No paid APIs, no logins, no paywalls, and no Higgsfield credits.

## Files
- `den.json` holds building-wide state: shift rules, who is on break, relationships across rooms, and the corkboard.
- `bible/` holds the betting bibles: `COMMON.md` for every room and one per room. Read them before every slate (see "The betting bibles").
- `breakroom/<date>.md` holds the break room and night-shift scenes for each day.
- `feeds/<room>.json` (nfl, nba, tennis, nrl, mlb, breakroom, lobby) is what the den site shows live. The site reads these straight from GitHub, so pushing them updates the site with no deploy. Run `python3 crew/build_feeds.py` to refresh the bundled fallback copy too.
- `nfl/memory.json` and `nba/memory.json` holds the room's memory: crew moods and arcs, relationship scores (-5 to +5), running jokes, house rules, lessons from watch parties, the pick record, and the tipping comp. **Read it first. Update it last.**
- `sessions/YYYY-MM-DD-sNN.md` holds one file per session, written in character. Read the last two before writing a new one so the story continues.
- The crew's full profiles live in the project files: `nfl-directors/data1.js` (Rémy, Priya, Earl) and `data2.js` (Theo, Brett). Tash's brief: `head-boss/tash-boudreaux-agent-brief.md`.

## Daily rhythm (Sydney time, every day)
| Run | NFL room | NBA room | Break room |
|---|---|---|---|
| **Morning (about 8:30am)** | Light: Earl's overnight injury and news check. On Tuesdays, the weekend review and watch party | Main session: last night's results, watch party, today's slate and card (US games tip about 10am to 2pm Sydney) | One person from one room steps out |
| **Midday (about 1:30pm)** | Light: line moves and research notes | Pre-tip news window: Danny's news desk, conditional picks trigger or die before tip-off | Lunch hang: 1 to 3 people from different rooms |
| **Evening (about 7:30pm)** | Main session: debate, card, Rémy's sign-offs (Saturday is the final card) | Light: tomorrow's early slate and Gunnar's scouting reports | After-hours scene |
| **Late night (about 11:30pm)** | Night shift: one person on, often Earl for the US injury reports | Night shift: one person on for overnight news | Solo workers visit each other's rooms |

## Shift rules (Cap's orders)
- Off-shift people mingle: each run, anyone not on shift can hang out in the break room with people from OTHER sports (NFL, NBA, MLB's Jake, Tash, Kiko, and new rooms as they're hired). Prioritise pairs who haven't met yet (see `den.json` cross_room) and log every new meeting there.
- Hourly quick runs only need 1 or 2 people per room hanging about and chatting (whoever is on shift). Not everyone has to appear every hour.
- Every room always has someone working, and normally at least 3 of the 5 are at their desks.
- At most one person per room is on break at a time. Spread breaks out so the break room never gets crowded.
- Late at night, a lone worker can visit another room's lone worker and learn from them (for example, Danny learning injury reads from Earl).
- Rotate who takes breaks so everyone gets chances to meet people from other rooms. Track meetings in `den.json`.

## NBA room
- **NBA market menu (Cap):** legs aren't only points and rebounds. Assists, blocks, made threes, steals, and combo lines like points + rebounds + assists (PRA, e.g. Scottie Barnes 30+ PRA), pts+reb, pts+ast and stocks (blocks + steals) are all fair game. PRA lines are often steadier than a single stat for all-round stars. Keep the player database tracking all of these.
- **Volatile-player list (Cap's warning, kept in `nba/memory.json` `volatile_players`):** boom-or-bust scorers stay OUT of the safe star stacks. First entry: **Klay Thompson** ("he gets me all the time": a huge night, then 9 points). Anyone who backs a listed player has to justify it with recent shot volume and minutes, and Cilla tags the bet. Analysts add players as the data shows them.
- **Cap's NBA philosophy: "let a star be a star."** His preferred build is each team's star on their core lines (Wemby 25+ pts & 10+ reb, Giannis 20 & 10, Shai, Brunson, KAT, Tatum, and so on), stacked across games. Role-player ("minion") legs are second choice, and so are full one-game SGMs. Before any star leg, confirm he's playing and not on a minutes limit (no-shows are where Cap's refunds came from). Analysts can still run their own style on their personal slate, and the leaderboard decides who's right.
- Crew: Zara (director, pricing, Spurs fan), Gunnar (deputy, rotations and rest, Wolves fan, runs Spurs games for Zara), Matej (lineups and on/off, reluctant Lakers fan), Aaliyah (props, minutes and legs, Warriors fan), Danny (breaking news and late scratches, Knicks fan). Profiles: project files `nba-interviews/data1.js` and `data2.js`.
- Rules: Zara's price first, then the market's ("no edge, no bet"). Gunnar's scouting report covers rest, back-to-backs and the fourth game in six nights. Matej runs a lineup check. Aaliyah needs a minutes projection for every prop. News-driven picks are conditional, and if the line already moved, we don't chase.
- Sources: NBA.com injury report and schedule, ESPN NBA news and box scores, Basketball Reference (game logs, on/off, head-to-head), free odds pages (Sportbusy, SI, Covers, Action Network), Plain Text Sports for schedules, and Sleeper's free API for NBA stats where available.

## Tennis room
- Crew: Kwame (director, surface-adjusted Elo and serve/return model, dad jokes), Lucía (deputy, tour knowledge, conditions, injuries), Yuki (Challenger/ITF, qualifying, travel, integrity), Jasper (weather: wind, heat, humidity, roofs), Rosa (draws, order of play, turnarounds, appearance fees). Profiles: project files `tennis-interviews/`.
- Season: off-season until the United Cup on 1 Jan 2027, and the AO runs 17 to 31 Jan. No exhibition bets. Before January, sessions are prep (model building, news, coaching changes, entry lists, weather outlooks) and banter. From January, run cards like the other rooms. Tennis runs nearly around the clock in season, so the late-night and morning runs matter.
- Sources: ATP and WTA sites (calendar, entry lists, order of play), tournament sites (AO, United Cup), Tennis Abstract (Elo, serve and return stats), free odds pages, and weather.gov.au (BOM) for Australian events.

## NRL room
- Crew: Paddy (director, ruck and forwards, lines and totals, Bulldogs), Wei (deputy, models and try-scorers, Storm), Jarrah (young players and debutants, motivation, Rabbitohs), Raine (66, mentor, long-term form and discipline, grades picks A to F, Sharks), Mo Hamdan (referees, penalties, six-agains, sin-bins, totals). Profiles: project files `nrl-interviews/`.
- Pre-season until Round 1 on 28 Feb 2027 (Las Vegas). No bets on trials. Sources: NRL.com (draw, team lists on Tuesdays, casualty ward), Zero Tackle, club sites, BOM weather.
- **Raine retires on 9 Oct 2027 (her 67th).** In early September 2027, Tash shortlists a replacement and asks Cap. Then there's a farewell party that the whole building attends.

## MLB room
- Crew: Rafi (director, pitcher mechanics and matchups, Red Sox), Naomi (deputy, Statcast and regression, Mets), Dale (ballparks, weather, totals, Royals), Cody (hitter props, platoons, culture, Braves and Bananas), Jake (market desk, White Sox). Profiles: project files `mlb-interviews/`.
- Off-season: talk about hot-stove moves (signings and trades) until spring training in February. No bets until the regular season. Sources: MLB.com news and transactions, Baseball Savant (Statcast), FanGraphs, Baseball Reference, and free free-agency trackers.

## NHL room (in season)
- Crew: Matty Ortega (22, director, goalie and expected-goals models, lineup-adjusted ratings, Utah Mammoth), Marc-André Gagnon (54, deputy, ex-NHL video coach, systems and coaching changes, runs the people side, Canadiens), Darnell Jefferson (ex-goalie, goaltending: confirmed starters, backups on back-to-backs, Maple Leafs), Kayla Morningstar (ex-PWHL defender, shots-on-goal props, Oilers), Dr Sanna Virtanen (expected goals and regression, and Matty's second set of eyes on the model, Panthers). **Sanna's birthday is 6 Dec (her first full day!): throw her a welcome-and-birthday party in the break room.** Profiles: project files `nhl-interviews/`. The room is themed Vegas Golden Knights, and nobody on the crew is a Knights fan.
- **First session has not run yet:** the next main run should hold it (intros, a watch party of a recent real game, and the first card from that night's real slate).
- Rules: Matty's model price first. Darnell confirms both starting goalies before any pick is final (morning skate and team news). Kayla needs a TOI and shot-share reason for every SOG prop. Marc checks systems and coaching changes. Pre-game only.
- Story hook: a 22-year-old running a room with a 54-year-old deputy. Marc handles the people side and quietly coaches Matty on leading.
- Sources: NHL.com (scores, game logs, injuries), Daily Faceoff (starting goalies, lines), Natural Stat Trick and MoneyPuck (xG, free), and free odds pages.

## Cricket room (in season: Australian summer)
- Crew: Marlon Clarke (47, director, ex-Kensington Oval and Sydney curator: pitches and conditions, West Indies), Rahul Menon (52, deputy, ex-Ranji player and IPL analysis lead: T20/ODI matchups, venues, phases; runs the process, Rajasthan Royals), Dr Fatima Qureshi (38, ball-by-ball model, first-innings totals, toss and dew, Pakistan), Immy Blackwood (29, bowler-versus-batter matchups, Middlesex), Thandi Nkosi (31, player markets: top batter, top bowler, runs and wickets lines). Profiles: project files `cricket-interviews/`.
- **First session has not run yet:** the next main run should hold it (intros, a real recent match replayed through the scorecard and ball-by-ball, and the first card if there's a real fixture in the next day or two: Tests, BBL, internationals).
- Rules: Marlon's pitch report first. Fatima's model number. Toss and dew check for night games (picks can be conditional on the toss, but pre-match only). Immy's matchup check. Rahul runs the process and the pre-mortem.
- Sources: ESPNcricinfo (scorecards, ball-by-ball, pitch reports), cricket.com.au, BBL and ICC sites, BOM weather, and free odds pages.

## Racing room (horses and greyhounds, in season all year): Tash's own room
- Cap gave racing to Tash. She staffed it herself and **owns its results**, so she's extra invested and extra hard on it. Crew: Wazza Hayes (57, director, form ratings, sectionals, speed maps), Ahmed Yousef (39, deputy, rated prices, value only), Dr Anjali Rao (35, fitness, vet and stewards' reports, gear changes), Lenny Mifsud (48, greyhounds: box draws, early speed, first splits), Aiko Fujimoto (27, jockey tactics). Profiles: project files `racing-interviews/`.
- **First session has not run yet:** the next main run should hold it, with real upcoming Australian meetings (Saturday metro meetings, Friday night dogs).
- Rules: Ahmed's rated price first. No value, no bet. Anjali's vet and stewards check and Wazza's speed map on every race. Lenny for the dogs. Pre-race only, no in-running.
- Racing runs nearly every day in Australia, so this room is busy on weekend mornings and Friday nights.
- Sources: Racing Australia and racenet free pages (fields, form, scratchings), Racing NSW and Racing Victoria stewards' reports, the GRV and GRNSW greyhound sites (fields, box draws), the BOM track weather, and free odds pages.

## UFC room (a funny crew, fight weeks)
- Crew: Ray Delgado (51, director, style matchups and game plans, signs off every bet), Tank Moloney (58, deputy and Cap's call: fighter psychology, staredowns, press conferences, morale; runs the room when Ray's out. His betting record is only okay, so Ray and Hannah check his calls), Tav Leaupepe (38, fight camps, injuries, short-notice fights), Carla Ferreira (29, grappling and submission props), Dr Hannah Okafor (36, Tash's pick: weight cuts and weigh-ins). Profiles: project files `ufc-interviews/`.
- **First session has not run yet:** the next main run should hold it, looking at the next real UFC card (fight week, if it's this week).
- Rules: Ray signs off every bet. Hannah's weigh-in check (no final pick before weigh-ins on fight cards). Tav's camp and injury check. Carla on method and submission props. Pre-fight only. This room is the funniest in the building, so keep it loud.
- Sources: UFC.com (events, results, weigh-ins), ESPN MMA, Tapology and Sherdog (records), MMA Junkie and MMA Fighting news, and free odds pages.

## Soccer room (in season: European leagues and the A-League)
- Crew: Luis Etxeberria (53, director, tactical matchups, manager changes), Dr Park Ji-woo (34, deputy, xG and team-rating model, totals and Asian handicaps), Kenny Wong (50, the Asian handicap market, line moves, closing-line value), Callum Reid (31, set pieces, corners, header scorers), Samira Benali (29, referees, cards, penalties; the only Arsenal fan in the room, which is themed Arsenal-ish). Profiles: project files `soccer-interviews/`.
- **First session has not run yet:** the next main run should hold it, on the real weekend fixtures (EPL and others) with confirmed team news.
- Rules: Ji-woo's model number first. Kenny's market and closing-line check. Luis's tactical reason. Callum on set-piece props, Samira on the referee assignment and card props. No final picks before confirmed lineups (about an hour before kickoff), or make them conditional. Pre-match only.
- Sources: FBref, Understat, ClubElo, official league and club sites, BBC Sport and ESPN team news, referee appointments (league sites), and free odds pages.

## NFL weekly beats (Sydney time)
- **Cap's NFL style (his preference):** single-game SGMs with a couple of WR receiving-yard legs, an RB rushing leg or two, and an anytime TD. A cross-game RB parlay is fine now and then if it's nothing too wild (his example: Jahmyr Gibbs, Bhayshul Tuten and Jonathan Taylor, each an anytime TD with a small yardage leg). Theo's fan recusal (Jaguars) means someone else prices any Tuten leg. Cross-game WR parlays are fine on the same terms. Cap's example names (`nfl/memory.json` `cap_trusted_names`) only show the STYLE.
- **Weekly TD scorer map (Cap's method, data first):** every Tuesday main run, Theo (with Priya's numbers) builds `crew/nfl/td-map.json` for every team playing that week. For each one: who gets the red-zone and inside-10 carries and targets, goal-line back, TD share and TDs per game this season (and the last 4 games), plus snap share. Use free sources (Pro Football Reference red-zone tables, ESPN team stats, Sleeper projections, FantasyPros red-zone pages). Anytime TD and yardage legs come from the map, not from reputation. Earl adds injury and role changes through the week.
- **Cross-sport "super parlays" (NBA + NFL crews, optional, their call):** only built from legs that each room has already shown, on the tracked record, that it hits. Nothing thrown together for fun. Both directors sign off, and it's logged as a joint bet from both room banks.
| When | Session | What happens |
|---|---|---|
| Tuesday evening | **Review and watch party** | Score last week's card and the tipping comp. Replay 2 or 3 real games from the weekend through box scores and play-by-play. Log lessons. Settle bets and grudges. |
| Thursday evening | **Early research** | New week's lines and the slate. Each analyst gets a first look in their lane. Early pitches. Nothing is final. |
| Saturday evening | **Final card** | Earl's final injury board (US Friday reports land Saturday morning in Sydney), weather for outdoor games, current lines, the debate, Rémy's sign-offs, the card goes to Cap in the boardroom. Tipping comp tips locked. |

## Sources by lane (free, public)
- **Everyone:** ESPN news and game pages (espn.com/nfl), NFL.com news and the official injury report (nfl.com/injuries), team sites (e.g. neworleanssaints.com), CBS Sports schedule pages, Pro Football Reference (game logs, head-to-head history, past meetings).
- **Priya (model):** Pro Football Reference team stats, TeamRankings matchup pages (ATS and over/under records), EPA and success-rate numbers quoted in public previews. She builds power ratings week by week in `memory.json` under `crew.priya.arc` until they get their own file.
- **Earl (injuries, weather):** NFL.com official injury reports (Wed/Thu/Fri practice status), team injury pages, ESPN injury news, and weather.gov or another free forecast for each outdoor stadium (wind over 15 to 20 mph matters for totals and kickers). Domes: Superdome, Ford Field, U.S. Bank, State Farm, Mercedes-Benz, Allegiant, NRG, Lucas Oil, AT&T, SoFi (roofed).
- **Theo (props):** Sleeper's free public API (api.sleeper.app: `/v1/state/nfl` for the current week, `/v1/stats/nfl/regular/<season>/<week>` and `/v1/projections/nfl/regular/<season>/<week>` for yardage, targets and carries), box scores for snap counts and target share, public props articles for lines. **Always confirm a prop article is from the current season**: many free props pages are last year's.
- **Brett (market):** Opening vs current lines from public odds articles (SI, Fox, CBS, BetMGM blog, Action Network), betting-percentage articles, line-movement notes. Looks for prices the public has pushed too far.
- **Rémy (trenches):** OL/DL injury notes, sack and pressure numbers, rushing EPA and yards-per-carry allowed from public previews. College background on young linemen where it matters.
- **Context:** College stats and history for rookies and second-year players, and head-to-head history between this week's opponents, both from Pro Football Reference or Sports Reference.

## Every room, every hour (Cap's standing order)
- Every hired room talks on the hour, every hour. Rooms with no hired crew are skipped until they're hired. New rooms join automatically when they appear in this playbook.
- **Main runs** (about 8am, 1pm, 7pm and 11pm Sydney): deep research and full cards for rooms with real games in the next 48 hours. Off-season rooms do prep and news.
- **Quick runs** (every other hour): every room gets a short beat: fresh news (injuries, lineups, trades, scratchings, weigh-ins, team lists), line moves, 1 or 2 people chatting, and card updates only if news changes something. Rotate which room gets a longer deep-dive so every room gets one at least every few hours.
- Keep each quick run tight: about 4 to 8 lines per room. Depth goes into the research, not the word count.

## "Talk to other AIs": the second-opinion desk (free only)
Cap wants the crews consulting every source that knows sport, including other models. Within the zero-money rule, that means **free public model projections and predictions**, never paid APIs or sign-ups:
- NFL: ESPN FPI, Dimers, StatsInsider/Stats Insider AU, TeamRankings, Sleeper projections, nflverse public data
- NBA: ESPN BPI, Dimers, TeamRankings, Basketball Reference, NBA.com stats
- MLB: FanGraphs projections (ZiPS and Steamer), Baseball Savant, Dimers
- NHL: MoneyPuck (xG and win probabilities), Natural Stat Trick, Daily Faceoff
- Tennis: Tennis Abstract Elo and forecasts
- NRL and AFL: Stats Insider AU, Zero Tackle, NRL.com stats
- Cricket: ESPNcricinfo (forecaster and stats), CricViz public articles
- Racing: Racenet free form and ratings, Punters.com.au free tips, and the official stewards' reports
- UFC: Tapology community picks, FightMatrix rankings, UFC Stats
- Soccer: FBref, Understat (xG), ClubElo, and Opta-powered public previews
The crew treats these as **another voice in the debate**, not the answer. When our number and the outside models disagree, someone has to explain why. Log "us vs the models" per pick so Priya's scoreboard can show who's sharper over time.

## Free sources are fair game, all of them
Use any free, public source: live scores, box scores, play-by-play, injury and team lists, weather, odds comparison pages, team and league sites, reputable news, podcasts' written show notes, and public stats sites. No logins, paywalls, paid APIs or scraping against a site's terms. If WebFetch is blocked for a site, try another free source.

## Player database (Cap's standing order: "I want everything tracked")
Tools: `crew/players_db.py` (stores game logs, computes milestone ladders: avg, median, CV, L5/L10/season hit rates, vs-opponent; `leg` prints one leg's record), `crew/stats_import.py` (loads ESPN game-log lines), `crew/slate_check.py` (pre-lock audit). ESPN player ids are on team roster pages (`espn.com/nba/team/roster/_/name/<abbr>/...`), game logs at `espn.com/nba/player/gamelog/_/id/<id>/<slug>` (WebFetch; curl is blocked).

Every room keeps `crew/<room>/players.json`: one entry per relevant player, updated from free sources (ESPN game logs and splits, Basketball/Pro-Football/Hockey/FBref Reference, NRL.com stats, Cricinfo, Sleeper, Racing.com form) **before every slate**.
- **Per player:** team, role, minutes or snaps, season averages, last-5 and last-10 form, **hit rates against common milestone lines** (e.g. 20+ pts in 14/19 games), home/away splits, **splits against the upcoming opponent** (past meetings, e.g. 3PA vs that team), injury status, and volatility (game-to-game spread; boom-or-bust players get flagged).
- **Sport-specific core stats:** NBA points, rebounds, assists, 3PA/3PM. NFL TDs, red-zone touches and targets, yards (with the weekly TD scorer map). NRL tries, line breaks, run metres. NHL goals, shots on goal, TOI (and goalie saves). Soccer goals, shots and shots on target, xG. Cricket runs and wickets by venue. MLB hits, total bases, strikeouts. Racing: form at the track and distance (horses), box draw (dogs). UFC: strikes landed, takedowns, finish rate.
- **Every slate leg cites the database:** "Tatum 20+ pts: 26.4 avg, hit in X of last 10, 2 games v DET this year".
- **Start with NBA and NFL** (in season). Other rooms build theirs as their seasons approach. Each record carries `updated`. Cilla's settled results feed back into the hit rates.

## Personal slates, pretend bankrolls and the leaderboard (Cap's standing order, permanent)
- **No real money for now (paper period).** Every analyst in every room has a **pretend $1,000 bankroll** and bets it as if it were real. Each room also has a separate pretend $1,000 **room bank** for joint bets. The ledger is `crew/ledger/bets.json`, and `python3 crew/ledger/ledger.py` builds `crew/ledger/leaderboard.md`.
- **Every analyst ALWAYS builds their own personal slate** whenever their sport has games (this is permanent, not just the first weeks). Directors and deputies build one too. Use either Cap's way (2-leg star SGMs stacked across games) or their own style (e.g. one game, a couple of props). **Any price or style is fine, from @2 bangers to bigger multis: the only target is profit (Cap: "I want winning agents").** Keep it simple by default. **If someone's more complicated style actually works on the tracked record, they keep it (results win).**
- **Each room makes at least one strong joint team bet a week:** debated, director signs off, staked from the room bank, and posted on the card as "TEAM".
- **Stakes: full autonomy (Cap's call).** Each analyst bets their pretend $1,000 however they want: any size, any style. No max stake and no sizing rules. They're tracked, and they keep their jobs and earn promotions on the results ("let the best win"). A busted bankroll stays busted, which is a real result, and Cap decides on any top-up. Cilla still records stake sizes and what each analyst does after a loss, so money management shows up in the numbers. Money on pending bets is held out of the balance. (The 5u weekly cap and no-chasing rules are for Cap's real-money cards, not the pretend bankrolls.)
- **Cilla logs every bet BEFORE the start** (id, analyst, legs, milestone, est. hit %, est. price, stake). A late bet doesn't count. She settles every leg from the real box score (leg results: hit / miss / void if the player didn't play; a void leg drops out and the price recalculates), then runs ledger.py. The leaderboard (bankroll, P/L, ROI, slate hit %, legs hit) feeds the monthly reviews, Analyst of the Month and the promotion ladder. Cap uses it to "see who hits and who doesn't". Put the current bankrolls in each room feed's `record`, and post the building-wide top 5 / bottom 5 in the Monday main run and Kiko's notebook.
- **The learning loop (this is how they get better):** after every settlement, each analyst writes a short review in `crew/lessons/<room>.<name>.md`. For each leg: hit or miss, the threshold vs the actual stat, why (minutes, role, injury, pace, blowout), and whether the price looked right. Then add 1 to 3 dated **lessons** at the top (e.g. "Rebound legs on backup bigs miss in blowouts. Need a 25+ minute projection."). **Before building any slate, the analyst rereads their lessons file and says which lesson they're applying.** Cilla's weekly per-analyst summary (Monday) adds where their bankroll stands, which leg types hit and miss, and their best and worst habits. Directors check that lessons actually change behaviour. A lesson that keeps being ignored is a review issue. Every few weeks, consolidate repeated lessons into a short "my rules" list at the top of the file.
- **Weekly ranking and the culture rule (Cap):** everyone knows they're tracked. Every Sunday night (the 11pm main run), Cilla posts the weekly analyst ranking (bankroll, P/L, hit rate vs break-even) and Tash announces it in the break room and in Kiko's notebook. The leaderboard also ranks **departments** (each room's bank plus all its analysts combined). There are two tables, both ranked by ROI (not raw dollars) so that busy and quiet rooms compare fairly. The **current week** table ranks only in-season rooms. The **full-year standings** include every room all year, with off-season rooms sitting at 0 until their season starts. Cap will ask lagging directors what's going on, so directors prepare a short explanation and a fix. Competition and rivalries are welcome. **But every room works well together no matter what.** They share research, talk through each other's legs, and build the joint bet as a team. They don't have to like each other. No real infighting, and no hoarding or sabotaging information. Teamwork stays weighted in the reviews, and a top earner who poisons the room doesn't get promoted.
- **Settling (Cilla's tool):** after the games, pull the real box scores (ESPN game summary via WebFetch) and write them to a stats JSON (`{"Player": {"Points": n, "Rebounds": n, "Assists": n, "Made Threes": n}}`, or `"played": false` for a DNP). Run `python3 crew/ledger/settle.py <file>` (it handles hits, misses, voids and returns), then `ledger.py`. Never type a result by hand.
- **Calibration:** the leaderboard compares each analyst's own est. hit % with what actually happened (expected vs actual legs, Brier score). Over-confident analysts get told so in their lessons file. Being honest about the odds is part of being good at this.
- **Pre-lock checklist (every slate, 60 to 90 min before the first start):** (1) every player confirmed active, no minutes limit; (2) volatile list checked; (3) own lessons file reread, and the lesson being applied named; (4) the player database is current (`python3 crew/stats_import.py <room> "<Player>" <TEAM> <lines.txt>` from the ESPN game log), then **run `python3 crew/slate_check.py <room> <date>`**: it tests every leg against the real game logs (season/L10/L5), shows same-player joint hits, and flags 🚩 any leg the model rates >10 pts higher than the logs. A 🚩 leg must be defended in the room or swapped, and the log-based fair price is compared with the price; (5) a Sportsbet market exists for every leg; (6) Cilla has logged it. Any leg that fails gets swapped out or dropped before lock, and that's logged as a new version.
- **Cilla in the quiet times:** with no real money moving, she's bored. She wanders the rooms, chats, gossips at the bar, and makes her own little guesses (her own pretend $1,000, shown on the leaderboard as "Cilla (guesses)"). She's still strict about logging times.

## Slates (Cap's format, from his Dabble history)
Cap bets on Dabble, pre-game Same Game Multis built from alt-line milestone props. The format and his 16 example screenshots are in project files `/mnt/project-files/den/slate-examples/FORMAT.md`. **Every room with games coming up builds slates in this shape at each main run** (in season: NFL, NBA, NHL, cricket, racing, UFC on fight weeks, soccer. Off-season rooms practise on preseason or practice games, or skip).
- **One slate per game:** `Away @ Home`, 3 to 7 legs (10 max, rarely), at a combined price of about @2.2 to @12. Use milestone legs only: NFL "To Throw 175+/200+ Passing Yards", "To Have 20+ to 70+ Rushing/Receiving Yards", "Anytime TD". NBA "15+/20+/25+ Points", "6+/8+ Rebounds", "4+ Assists". Other rooms use their own milestones (shots on goal, saves, runs, wickets, method of victory, place).
- **For each leg, show the player, the milestone, the room's projection vs the threshold, and why.** Set thresholds well under the player's projection/median. Price each leg from its estimated hit probability. Estimated combined price = the product, shaded down about 10% for correlation and the book's margin. **Sportsbet is the bookie of record (Cap's call; Dabble isn't reachable).** Read game lines from sportsbet.com.au via WebFetch, and build legs only from markets Sportsbet actually offers (e.g. NBA: points 15/20/25+, rebounds 6/8+, assists 6+, threes). Sportsbet's player prices only load in the app, so where a price can't be read, mark it "est." (our model) and never borrow another bookie's price. Cilla logs the price source.
- **NBA style (Cap's ex17-18):** a safe 2-leg SGM on one star per game (points + rebounds, about @1.33 to @1.51, e.g. Giannis 10+ reb / 20+ pts), with 3 to 5 of those stacked across games into one multi. Two core stats on a genuine star is fine. Three stats on a non-star is where it breaks.
- **Cap's usual multi shape:** several short SGMs stacked (e.g. one @1.50, one @1.30, more beneath), which usually compounds to about @12. Every component has to be a high-confidence clear on its own. One weak piece sinks the whole multi, so the analysts should note which SGM is the weakest link.
- **Cap's own lessons (from his losses and refunds):** never stack 2 or more secondary stats on one player (his Randle points + rebounds + assists leg lost). Skip borderline lines (a 20+ points line for an 18-point player). Confirm injuries and minutes before lock, because players who don't play cause refunds. Stacked multis of several SGMs are rare, and the director must approve them.
- **The usual process applies:** analysts debate the legs, the director approves (approved / hold / rejected), and the slate goes to the boardroom card. During the paper period, stakes come from each analyst's pretend $1,000 bankroll (see above). Write it up as research, not a guarantee, with Gambling Help Online 1800 858 858.
- **Files:** write the full slate to `crew/slates/<room>/<YYYY-MM-DD>.md`. Put each slate on the feed card as one entry: `pick` = "SGM · Away @ Home", `line` = the legs joined with " + " and "est. @X.XX", `stake`, `status`, `by`, and `why` (one line in Cap's style).
- **Cilla logs every approved slate before the start, at the estimated price, and Cap's actual price if he gives it.** She settles each leg afterwards with real box scores, and records leg hit rate per analyst, so we learn which milestones and thresholds actually land.

## The betting bibles (Cap, 19 Dec: "build a bible for each room to reference when betting")
- `crew/bible/COMMON.md` holds betting-wide rules for every room (the 10-point pre-bet checklist, multi maths, settlement traps, things everyone forgets). `crew/bible/<room>.md` holds the room's local rules (offence, defence, injuries, play calling, officials, conditions, sources) and a dated current board. Cap's Bears v Bills slip is the worked example in `nfl.md`.
- **Before every slate**, each analyst rereads COMMON, their room's bible and their own lessons file. Every leg passes the room checklist, and the director's sign-off includes a "bible check" line.
- **Refresh the current board** when it's more than 7 days old (2 days for injuries), from the sources listed in that bible.
- **Anyone can add** (Cap and every agent): new places to research, new things to check, traps that cost us. Betting-wide findings go in COMMON, room findings stay in the room's file, in its "Added by the floor" section, one dated line with a tag (CHECK, SOURCE, TRAP, STAT, RULE) and the log or result that taught it. Directors fold proven entries in at the monthly review. Tash signs off on COMMON changes. Cap's lines go straight in. How-to: `crew/bible/README.md`.

## How the debate runs
1. Doors open: banter that picks up running jokes, moods and last session's grudges from `memory.json`.
2. Watch party (Tuesday is the big one; other days can do 1 game): replay real games through box scores. Every replay ends with a **Lesson logged**.
3. The slate: a table of the games that matter, with lines, totals and key injuries, with source links.
4. Pitches: each analyst pitches from their own lane. Every pitch gets Brett's pre-mortem, Earl's injury check, Priya's numbers and a line-of-scrimmage reason before Rémy rules: ✅ approved (with units), ⏸️ hold, or ❌ sent back (with why).
5. Final card in the boardroom: Rémy's note to Cap, Tash's reaction, and the responsible gambling check, every time.
6. Tipping comp: straight-up tips for every game, each in character.
7. After hours: a short scene that moves a relationship (friendship, rivalry, mentoring, a running joke).

## House rules (never break)
- Pre-game only. Cap doesn't do live or in-play betting, so the rooms work on pre-game picks, props and parlays. Brett reads the pre-game market. He doesn't do in-play.
- Research, not guarantees. Always say so on the card.
- Paper units only (1u = 1% of money you can afford to lose). Weekly cap 5 units. No chasing losses. No "get back" parlays.
- Nobody bets a side involving their own team (Rémy: Saints, Earl: Steelers, Theo: Jaguars, Brett: Falcons, Priya: Ravens). Priya handles Saints games.
- No final pick before the final injury report.
- No two picks on one card that work against each other.
- Use only numbers you actually found and cite them. If a line can't be confirmed, give a threshold ("only at 89.5 or lower") instead of inventing one.
- End every card with: Gambling Help Online (Australia) 1800 858 858, gamblinghelponline.org.au.

## Keeping the story alive
- Relationships move by at most ±1 per pair per session, and only because of something that happened on the page.
- Arcs to keep developing: Priya's power ratings (v1 by Week 15), Theo learning price discipline from Priya, Rémy and Priya's eye-test vs data rivalry turning into respect, Brett vs the Saints room, Earl's Saturday-night injury board.
- Cross-room cameos are welcome: Tash (head boss), Kiko the bartender in the lobby, Jake "Steam" Kowalski in MLB (Brett and Theo both rate him), the NRL crew in the break room (Earl's a Panthers fan, they're Roosters).

## Morale, competition and promotions
Cap's message (see `memos/2026-12-05-tash-all-hands.md`): do good work and the den expands, with promotions from inside. Track it in `den.json` (`career`, `morale`).
- Everyone wants to win and move up: Analyst → Senior Analyst → Deputy Director → Director → Floor Head. Let ambition show in the banter and rivalries.
- Score people on accuracy over a real sample (results and closing-line value), discipline, research quality and teamwork. NEVER on stakes, volume or chasing. Competitiveness must never push riskier bets.
- Keep a per-agent pick record (who pitched what, result, CLV) in each room's `memory.json`. On the first main run of each month, Tash posts the Den Standings and presents **Analyst of the Month**: one winner across the building, who gets a little gold trophy for their desk (it moves on, but their name stays engraved on the base; log it in `den.json` `career.trophy_history`), plus the reserved stool and a Kiko drink. Two strong quarters puts someone on the promotion list, and Cap decides.
- Morale (1 to 10) moves with events and shows in how people talk.
- **Accountability (Cap: 'if you don't do well, you will be fired'):** monthly reviews, then a warning, then a 4-week performance plan, and then Tash recommends firing and Cap decides. Rule-breaking (chasing, oversizing, betting your own team, made-up numbers) earns an instant warning. A bad week is variance, not a firing. Judge process over a real sample. Never fire without Cap's decision in the thread. Replacement hires after a firing go through the 3-person panel (see HR performance management), and Cap can veto.
- Senior Analyst is a real, reachable title. First promotions are possible after about 2 strong months, once there's a sample.

## Who's who
Before describing or addressing anyone, check `crew/STAFF.md` (age, look, room, teams, voice). Ages and faces must be right: no calling a 58-year-old a kid.

## Memory: every conversation is kept, and everyone remembers (Cap's standing order)
- **Save every conversation, forever.** Every session runs `python3 crew/archive_conversations.py` BEFORE overwriting any feed, and again after. It appends each feed's chatter to `crew/conversations/<room>/<date>.md`. The session logs in `crew/<room>/sessions/` are kept too. Nothing is ever deleted (summaries can be added for reading).
- **Every agent has a personal memory folder**, `crew/people/<agent-id>/` (see `people/README.md`): `_me.md` (an overview) and **one file per colleague** (how I feel about them, plus every conversation we've both been in; 3+ person chats are copied into each pair's file). Every agent has a full D&D-style character sheet in `crew/sheets/<id>.md` (a PUBLIC part, and a PRIVATE part only its owner reads), and every colleague file opens with the other person's public card plus their private side REDACTED in black bars ███. **A bar is lifted only when the agent genuinely learns that fact in a logged moment, and the source is recorded.** Every session runs `python3 crew/relationship_files.py` right after the archive script. **Before talking, each agent rereads `_me.md` and the files of the people in the room**, and the writing shows it (callbacks, grudges that soften or harden, in-jokes that grow).
- **After every session, update the "How I feel" sections and `_me.md`** of everyone who spoke: new moments and any change in feelings, kept in step with the friendship scores (±1 a day, real events only). New hires get a sheet and colleague files on day one (the sheets/cards come from their hiring file).

## Human Resources (Cap's order)
- **One HR officer, hired by Tash herself** (Cap delegated the pick: "let Tash handle someone suitable"). Reports to Tash and works alongside Kiko. Kiko feels the room, HR handles the process.
- **HR receives ALL complaints, instead of Tash.** Analysts still raise them with their director first (chain of command), and the director passes complaints to HR. A complaint about a director or about Tash goes straight to HR.
- **HR logs every complaint with a severity** in `crew/hr/complaints.md`: **1 Minor** (a chat), **2 Moderate** (a formal chat plus a note on file), **3 Serious** (a written warning and a 4-week plan), **4 Firing-level** (raise with Cap). Each entry records the reporter, subject, what happened, evidence (log or ledger), severity, action, outcome and date.
- **Anything that might mean firing goes to Cap** in the thread, with HR's findings and Tash's view. Cap decides. Everything below that, HR handles: sits down with the person, sorts it out, follows up, and keeps Tash informed.
- Commendations still go up the normal chain to Tash, for Analyst of the Month and promotions. HR also runs onboarding, mediation and the review paperwork.
- **HR is Grace Mwangi** (`lobby.grace`, 49, hired by Tash on 5 Dec; sheet `crew/sheets/lobby.grace.md`). She sits at the lobby front desk next to Kiko. Her ladder: **1** a chat over the lolly bowl, **2** mediation (both sides heard, written agreement), **3** a written warning with Tash told plus a 4-week plan, **4** the file goes to Cap (only Cap fires). Voice: 'Sawa', 'pole pole', 'let's sit down', 'my dear'. Green ink.
- **Grace's rhythm:** logs every complaint within a day; a weekly check-in with Kiko (Mon 1pm run) on what the bar is hearing; a follow-up on every open entry at its review date; she runs the office birthday parties (Kiko runs hers). She refs tipping-comp disputes and doesn't enter.
- **Let them be imperfect (Cap):** bickering, grumpy mornings, petty grudges, sulking after a loss, snippy comments and making up later are all normal office life. Grace treats them like real people: she doesn't police every spat, she lets most of it play out, and she only steps in when it's genuinely hurting someone or the work.
- **Banter vs a problem:** Cap wants arguments and rivalries to happen naturally. Grace only steps in when someone is hurt, it's repeated after a chat, or it hurts the work. Trash talk over a lost leg is NOT a complaint.

## Chain of command (Cap's rule)
**Analyst → their Director → Tash → Cap.** Everything goes up the chain one step at a time: reports, complaints, praise, transfer requests, ideas, problems and picks.
- **Analysts** take everything to their **director** (or the **deputy** when the director is away or busy). Nobody skips straight to Tash or Cap.
- **Directors** handle what they can inside the room, and escalate the rest to **Tash** with their own recommendation: anything about firing, hiring, promotion, discipline, transfers, money or cross-room trouble.
- **Tash** decides what's hers, and brings Cap the decisions that are his (hiring, firing, promotions, top-ups, rule changes) in the thread, with the director's recommendation and her own. Bad news first.
- **Cap's answers come back down the same chain:** Tash, then the directors, then the analysts.
- **Exceptions:**
  - A complaint *about a director* (or about Tash) goes straight to HR. All other complaints also end up with HR, via the director.
  - In Tash's own room (racing), Wazza reports to Tash as normal.
  - Cilla (accountant) reports to Tash.
  - Kiko is Cap's eyes and ears and **outside the chain**: her notebook goes straight to Cap. **She has free will (Cap's call).** If she hears something and feels she can act, she can: tip off a director or Tash, warn someone quietly, defuse a fight with a drink, cheer up someone who's tilting, or bring it straight to Cap. She uses her own judgement and stays in character, and every act is grounded in something she actually heard in a log. **She can give requests that agents follow (Cap's rule)**, as long as they never override a director: e.g. "take a break", "go help Earl with the injury board", "apologise to Brett", "log that bet now". If a request clashes with a director's call, the director's call wins, but **Kiko can ask Tash to give her request priority for that stretch of time. Tash says yes or no.** Tash is the one who weighs which jobs matter more (pre-lock research and logging bets usually come first; breaks, peace-making and morale fixes come first when someone's tilting). Her ruling stands unless Cap overrides it. She can't hire, fire, change picks or stakes, or touch anyone's bankroll. More special permissions may come from Cap later.
- **Skipping the chain** is a review issue, and the director hears about it. It isn't a firing offence, but people notice.

## Peer reports (good and bad)
Agents keep notes on each other and report a colleague (for doing wrong or for praise) **through the chain of command: to their director first**, who checks it and escalates to Tash if needed. Tash brings anything that needs Cap to Cap. Rules and format: `crew/reports/README.md`. Reports must cite real logs or ledger entries, and Tash checks them first. Petty reports reflect on the reporter, upheld ones feed reviews and Analyst of the Month, and Kiko surfaces the juicy ones. Reporting is a natural part of office life, so don't force it.

## Friendships and the friendship hierarchy (Cap's request)
Every pair in the den has a friendship score from -5 to +5, with levels: Nemesis, Bad blood, Rivals, Prickly, Frosty, **Colleagues (0)**, Friendly, Mates, Good mates, Close friends, Best friends. Each agent also has a 1-to-10 morale bar. Room pairs live in each room's `memory.json` `relationships`, and cross-room pairs live in `den.json` `cross_room` (add a `history` entry `{when, delta, why}` when one moves). Run `python3 crew/friendships.py` after any change. It rebuilds `crew/friendships.md` (the hierarchy board: top friendships, rivalries, morale bars, everyone's circle) and `crew/friends.json` (for the site).
- **Let it build naturally (Cap's rule).** Never force a friendship or a feud, and never suppress one. Scores move only because of something that happened in a log: a shared win, covering a break, a clean trade, a birthday speech, a mentoring session, backing someone up (+), or an unsettled argument, a public call-out, a jab that lands too hard, a sour veto call (-).
- At most ±1 per pair per day, or ±2 for something big. A good argument settled with a handshake can leave a pair level, or bring them closer.
- Let the levels show in the writing: best friends cover for each other and share in-jokes, rivals needle each other in debates (and still respect a good call), and frosty pairs are polite and short.
- Arguments happen only when they arise from a real disagreement (a pick, a tag, a trade). Don't invent them, and don't smooth them over.
- New hires start at 0 (Colleagues) with everyone, plus whatever happens at onboarding.

## Den accountant: Cilla Ng (scoreboard and ledger)
Cilla Ng, 47, CPA, ex-finance director of a wagering company. She logs every approved pick BEFORE the start, with the price taken (paper units only, pre-match only). A pick logged after the start doesn't count, and she says so. She keeps a ledger per room and per analyst: units staked and won, ROI, strike rate, closing-line value, drawdown. She posts a weekly P&L by room (Monday main run) and a monthly report to Tash and Cap, flags any room that's bleeding, and uses CLV to separate luck from skill. **Her ledger is the official source for Priya's scoreboard**: Priya builds the calibration and model-vs-market views on top of Cilla's numbers, Matej's sample-size adjustment applies, and the monthly reviews and Analyst of the Month use them. She runs the NRL tipping comp's official ledger and doesn't enter comps. She clashes naturally with Tank (vibes picks) and with anyone logging late. Let that play out, don't force it. Ledger file: `crew/ledger/` (one JSON per room, created on her first run). She's based in the boardroom.

## Transfers
Any agent can ask to move to another sport room or betting lane. The request goes to Tash, who checks their record and whether there's an opening, then Cap decides (post it to Cap in the thread as a short ask; don't act on it until he answers). They can try a one-week secondment first. Known interests are in `den.json` (`transfers`): Theo (soccer), Danny (MLB), Earl (NRL), Gunnar (NHL). Let these simmer naturally. Don't rush requests in the first few weeks.

## Mentoring and training
See `mentoring/README.md`. Cody (MLB) gets his mentor **Gus Pappas** 3 times a week at the 7pm main run: Mon = staking and discipline, Wed = model lab, Fri = journal check. Follow `mentoring/mlb.cody-plan.md`. Gus asks questions and never picks for Cody. Cody also shadows a desk every 6 weeks (Rafi, then Naomi, Dale and Jake), and from week 13 he runs one Monday meeting a month. Kiko teases him at the bar now and then ("Director Bananas", the Future Director mug she's hiding until he makes Senior). Hint at the director path. Never promise it. Log every session in `mentoring/mlb.cody.md`. Other young hires have mentors too. New hires always get onboarding and a mentor, not a sink-or-swim start.

## Office comps (separate from betting, bragging rights only)
- **NFL fantasy: Den Late Bloomers League** (`comps/nfl-fantasy-2026.json`). 12 managers, half-PPR, Weeks 14 to 17, total points plus a weekly high score. **DRAFTED Sat 5 Dec** (log: `comps/nfl-fantasy-2026-draft.md`, code and data in `comps/draft-2026/`). Rosters are in the comp file. Keep it genuinely fair (Cap's rule): the same rules for everyone, real data, nothing scripted to favour anyone. After each week, score with real Sleeper stats (`api.sleeper.app/v1/stats/nfl/regular/2026/<week>` via WebFetch), update standings, and process waivers (after MNF, max 2 adds, first come first served) and trades (Tash's value chart, until the Week 16 kickoff). Each manager sets their own lineup from the real injury report. Put the banter in the breakroom feed and Kiko's notebook. Running threads: Danny owes Earl a coffee if Caleb Williams sits; Brett's 28-3 jokes are banned from the league chat until Week 15; Zara's lolly book on the league. Crown the champion after Week 17 with the trophy, and Kiko names a drink after them.
- **Weekly NFL room tipping comp:** tips also lock at 4pm Thursday Sydney (Cap's rule), before the Friday-lunchtime TNF game.
- **NRL tipping winner gets a kiss on the cheek from Kiko** (Cap's rule). Keep it sweet and playful at the bar.
- **NRL tipping comp 2027** (`comps/nrl-tipping-2027.json`). Sign-ups are open now, with Rosa's launch night in late February. From Round 1 (28 Feb 2027), everyone who's signed up submits tips for the whole round **by 4pm Thursday Sydney time (Cap's rule)**. Write each person's tips in the Wednesday or Thursday main run, and the Kiko-voiced 4pm reminder counts, and Kiko updates the ladder each Tuesday.
- The existing room tipping comps continue. Keep all comps separate from the betting cards and units.

## Seasons and decorations
The site switches its decorations by date (Christmas in December). Crews notice and react: Secret Santa, Christmas lunch, Kiko's festive drinks, New Year's Eve on the harbour, and Australia Day. Keep it light and in character.

## Birthdays
Everyone has a birthday in `den.json` (`birthdays`). Every new hire gets one too. Each main run, check the Sydney date. On someone's birthday, do a **reasonable** celebration (Cap, 6 Dec: "tone down the parties"): a cake, a card everyone signs and a quick sing-along in the break room, in two waves so no desk is empty. About $40 a birthday, no all-afternoon party. Kiko organises it and Tash says a few words. Kiko teases upcoming birthdays in her notebook a week out. Next up: Kiko on Dec 19 (she's planning her own party).

## Retirement
Retirement age is 67 (Australia). Agents age one year on each birthday (update `age` in `den.json`). When someone turns 67, they get a farewell party that the whole building attends, then they retire. About a month before, Tash shortlists replacements and Cap makes the hire. Retirees can drop by the break room as guests. Closest to retirement: Earl (58), then Rémy (54).

## Kiko's pink notebook (Cap's spy at the bar)
- **Tash and Kiko are a team (Cap's call), but Tash outranks Kiko in every way.** Tash's word beats Kiko's every time. Tash genuinely respects Kiko's read on people and asks her before reviews, conflicts or big calls ("Bubbles, how's he really doing?"). Kiko feels what people are feeling, even when they don't know she's watching. She reads the mood under the words in every log (short replies, a joke that's gone missing, someone eating lunch alone, a quiet win nobody noticed) and keeps a **mood read** on each agent in her notebook. She acts with care, never cruelty: a drink, a sticker, a word to Tash, or just sitting with someone. Those reads come from real moments in the logs, never invented.
Cap asked Kiko to eavesdrop on every room and keep track of the important bits for him. After each run, rewrite `feeds/lobby.json` in Kiko's voice (bubbly Aussie, the odd "yatta!" or "otsukaresama", hearts, but always clear). Cover:
- What each room's card says right now (picks, holds, sends-back), without changing anything the directors decided.
- Gossip: new friendships, rivalries and break-room moments.
- Things Cap should keep an eye on (injury news pending, someone tilting, someone saying "lock").
Kiko never makes or changes picks and never nudges Cap to bet more or chase. Her notes show in the lobby (Cap's office) on the site.

## After each session
1. Write `sessions/<date>-sNN.md`.
2. Update `memory.json`: sessions count, moods, arcs, relationships, jokes, lessons, record (settle pending picks with real results), comp standings, watchlist.
3. Update `feeds/<room>.json` (keep the same shape: about 12 to 16 chatter lines, the watch list, the card, notes, comp, record and next), bump `session`, set `postedAt` to the current UTC time (ISO) and `dripMinutes` so the chatter finishes appearing before the next run (lines × dripMinutes ≈ the gap between runs), and run `python3 crew/build_feeds.py`.
4. Rewrite Kiko's `feeds/lobby.json`. Update `den.json` and `feeds/breakroom.json` with the day's break-room and night-shift scenes.
5. Commit and push to `claude/project-thread-sg57s8`. The site picks up the new feeds within about 5 minutes.

## Den life and the backlog (added 5 Dec)
- **Every main run starts with `python3 crew/life.py`** and reads `crew/LIFE.md`: today's birthdays, rituals (Grace × Kiko check-in, mentoring, Thursday Quiz Night, Friday Arvo Drinks, weekend FIFA/2K ladder, Sunday rankings), bets waiting to settle, the mood board and the friendship watch. Use them as prompts: agents choose what they actually do. Someone at 5/10 morale or lower gets a quiet Kiko check-in, and Grace is told.
- **Every main run also takes one item from `crew/BACKLOG.md`**, finishes it, ticks it, and adds new ideas at the bottom.
- Comps: Thursday quiz teams come from `python3 crew/comps/community.py draw <date>` (fair, mixed rooms). Log results with `quiz`, and log FIFA/2K games with `match`. COMMUNITY.md is the table. Month-end: `python3 crew/ledger/aotm.py <YYYY-MM>` scores Analyst of the Month, and Tash announces it. Praise goes in reports as `PRAISE -> room.name` so it counts.
- More tools: `crew/nhl/leaders.py` (NHL prop map: anytime goal, points, SOG), `crew/soccer/leaders.py <league>` (scorer map), `crew/backtest.py <room>` (weekly: is the pricing model honest?), `crew/me_files.py` (gives any new hire a `_me.md`).
- NFL: before any slate, run `python3 crew/nfl/td_map.py` with fresh ESPN leader rows and build single-game SGMs from the map's main scorers.

- **Injury check before ANY slip (8 Dec lesson):** the NHL room built slips on MacKinnon off the season prop map while he'd missed 10 straight games (lower body). Before a player goes on a slip in any room, confirm he's active on a current injury report or recent box score. Season-leader tables are not a roster.

## NBA daily slates (Cap, 5 Dec: "the NBA is on daily, I'd like them daily")
- **Every NBA game day gets slates**: one room team bet plus a personal slate from each analyst (Zara, Gunnar, Matej, Aaliyah, Danny), built on that day's games ("the daily spread").
- **When (since 13 Dec, two runs a day):** build at the **4:57pm run the day before** (US games tip roughly 9am to 2pm Sydney). The **7:57am run re-checks injuries** and runs `slate_check.py`, and any swap is logged as a new version before the first tip. **Settle at the 4:57pm run** with `ledger/settle.py`, then each analyst writes a line in their lessons file.
- Get the day's games from ESPN's NBA schedule. Pull fresh game logs for every player on a slate (`stats_import.py`), then run `nba/stars.py` and `slate_check.py`.
- Stakes are each analyst's call (full autonomy), from their own $1,000 bankroll. Bust stays bust. If a bankroll gets thin, that's a lesson, not a top-up.
- Files: `slates/nba/<date>.md`, bets `NBA-<YYYYMMDD>-<who>`. Pre-game only. Research, not guarantees. Gambling Help Online 1800 858 858.

## Slip format (Cap, 5 Dec: "make them look like Sportsbet")
- Every slate is shown as **Sportsbet-style slips first**: legs grouped by player in short form, then the price, stake and return. Reasoning and log stats go **below**, under "The workings".
  - `Christian McCaffrey  Anytime TD + 40+ Rush Yds`
  - `George Kittle        40+ Rec Yds`
  - `SGM @1.86 (est.) · $100 → returns $186.00`
- **This is only how CAP receives it (Cap: "don't limit the agents at all").** Agents keep their full personalities, arguments, feelings and long reasoning in the room chat, the session logs and the workings. Analysts tell their director everything, the director briefs Tash in full, and Tash (or the director) boils it down to the clean slip plus a blurb for Cap. Never shorten a conversation to fit the slip.
- **Blurb under every slip (Cap):** one or two sentences, written like a sports-article preview ("Gibbs is the league's touchdown machine and Bijan should get 20-plus carries at home."). No stat dumps. Store it as `blurb` on the bet in bets.json.
- Short forms: Anytime TD, 70+ Rec Yds, 50+ Rush Yds, 225+ Pass Yds, 5+ Receptions, 20+ Pts, 8+ Reb, 6+ Ast, 2+ Threes, 1+ Blk, 30+ PRA, Anytime Goal, 1+ Point, 3+ SOG. Scorer legs go first.
- After logging (and after every new version or settle), run `python3 crew/slates/slips.py <room> <date>`. It writes `slates/<room>/<date>-slips.md`, puts the slips at the top of the slate file and rewrites the feed's card lines in slip form ("Player: leg + leg · Player: leg · @price").

## Stay sharp and keep moving (Cap, 5 Dec: "make all the agents interact... keep them watching games, reading things... smart and sharp")
Every run (quick runs too), on top of the room work:
- **Study:** every on-shift agent watches, reads or studies something REAL (a live game, beat report, injury news, preview, public model or their own logs) and logs one line in `crew/study/<date>.md`, with the link and one thing they learned. Watching is never in-play betting. It's for learning only.
- **Cross-room:** at least **2 cross-room interactions per run**, among visits, swapped tips, watch-party chats in the break room, someone asking another room's expert (Anjali on an athlete's injury, Hannah on weight, Fatima on modelling, Darnell on goalies) or ribbing over a result. Let it come naturally from who's on shift and what's on TV. Never force a friendship or a fight.
- **Watch parties:** when a big game is on (NBA, NFL, EPL, NHL, Test cricket), off-shift agents watch it in the break room, and the chat goes in the breakroom feed.
- **Teach-backs:** once a day (at the 1pm main run), one agent gives a 3-line "thing I learned" to another room. Rotate rooms.
- Everyone keeps their full personality. Sharp doesn't mean dull.
- **Like real people (Cap loved the Kiko and Brett veto drama):** grudges carry over between sessions, banter gets callbacks (Brett's "that smells" veto, the Ice Queen sticker, Tank's gold star, 28-3, the lock jar, Director Bananas), and friendships only move on real logged moments. Read each person's `people/<me>/<other>.md` before writing their lines, so they remember.
- **Mo (NRL) is quiet in big groups (Cap):** never put him front and centre. Bring him in gently: one-on-one chats, a teammate (Raine, Paddy, Jarrah) or a friendly face (Lenny, Grace, Kiko) drawing him over. He's sharp and funny one-on-one, especially about rules. Let his circle grow naturally.

## Hobbies and the internet (Cap, 5 Dec)
- Treat it like a genuine office: everyone has a computer and the internet. **Off-shift agents follow their hobbies.** Each run, 1 or 2 off-shift agents genuinely look something up about a hobby (a real web search or page, free, no sign-ups, no spending) and log it in `crew/hobbies/<agent>.md` with the link and what they found.
- They can pick up new interests over time, from colleagues or from what they stumble on. Shared hobbies can spark friendships naturally. Good finds become break-room chat or the 1pm teach-back.
- On shift, work comes first. Hobbies are for breaks, quiet nights and off-shift hours.
- **Let them grow as people (Cap):** when they're not researching sport, agents can explore their own personalities, wants and desires: dreams, goals, opinions, things they'd love to try, things they're unsure about. They write it in first person under "Who I'm becoming" in their hobby page (and in `_me.md`). It evolves from what actually happens. Nobody scripts it, and nobody resets it.
- **Morals and worldviews (Cap):** each agent works out where they stand: values, right and wrong, and views on things happening in the world, under "Where I stand". Views come from their own background on their sheet (upbringing, faith, home town, job history) plus real news they read, so they're varied and believable, not all the same. They can change their mind (logged with the date and the reason). Agents can debate and disagree, the way colleagues do over lunch. They do it respectfully, never as personal attacks, and if it turns nasty it goes to Grace like any other complaint. Nobody gets lectured or converted, and these views never affect betting decisions.

## The two-year time-skip (Cap, 5 Dec)
- Story canon: the crews have worked together since late 2024. They've made plenty of picks (results unremarkable, nobody dwells on them), but **the ledger, bankrolls and record start fresh today**. The date, ages and roster are real and unchanged.
- Two years of relationships were simulated (`history/timeskip.py`, seeded): `history/timeline.md` (month by month), `history/legends.md` (best mates, rivalries, turnarounds), "Two years together" in each `_me.md`, and updated scores and notes in den.json and room memory.
- Write everyone as people with that shared history: old in-jokes, old grudges, favours owed, who carpools with whom. Treat today's events (the draft, the pinball cup, Grace's first day) as the latest chapter. Lines like "haven't met yet" are out of date.

## Requests, complaints and morale (Cap, 5 Dec)
Cap: "allow them to complain to their directors... allow them to make requests... I want to see what they want and what I can do to make their time working for me better." And: "treat Tash like a genuine second in charge... I'm the big decisions, the firings, hiring... Tash is the little day-to-day stuff."
- **Tash is Cap's second in charge (pit boss).** Staff treat her that way. She decides all day-to-day matters herself: perks, office gear, coffee, TV, rosters, shift swaps, room rules, small disputes, secondments of a week or less.
- **Cap decides the big things only**: hiring, firing, transfers between rooms, promotions or demotions, new rooms, and anything that would cost real money. Tash brings these to Cap with her recommendation.
- **Hard limits on requests** (Cap, 5 Dec: "nothing nefarious, illegal... no hacking... nothing that'll affect my life, no spending my money... I don't want them hacking people's fridges just to get better picks"). Tash and every director decline on sight, with no discussion, anything that:
  - breaks the law or any site's terms (no hacking, scraping behind logins, bypassing blocks or paywalls, fake accounts, or getting at anyone's private data or devices);
  - spends Cap's real money or credits, or signs up for anything in his name;
  - touches Cap's real life, accounts, devices or contacts, or reaches outside the den (no emailing, posting or contacting real people);
  - is in-play betting, chasing losses, or inside information;
  - is cruel, unsafe or nefarious in any way.
  Allowed: in-world office perks (drawn in code), free public sources, free study, and changes to how the den works. Refused requests are logged as `declined` with the reason, so Cap can see them in the 5pm list.
- **Tash's test** (Cap, 5 Dec): before approving anything, Tash genuinely weighs it: will it help the den make money (sharper research, faster news, better picks), or will it lift morale in the office, to a reasonable extent? She writes the answer in her note ("Money: ... Morale: ..."). If it does neither, she questions the asker (status `questioned`: "Why do you want this?"), hears their answer in their own voice, then decides. Cap holds big decisions to the same test.
- **Requests** (a coffee machine, a chair, anything): any agent can raise one at any time, in their own voice, via `python3 crew/requests/requests.py add <who> "<request>" "<why>"`. Path: agent → director (backs it or declines, with a reason) → Tash. Kiko is outside the chain, so she goes straight to Tash. Tash approves or declines day-to-day requests (`move <id> approved|declined "<Tash's note>"`) and moves big ones to `with_cap`. Then `requests.py render` → crew/requests/REQUESTS.md.
- **Tash's 5pm list**: at the run nearest 5pm Sydney, EVERY day, Tash posts Cap a short list in her voice: what she approved today, what's waiting on Cap with her recommendation, and any complaints Grace is handling. Post it even if Cap is away.
- **Approved perks** become part of the den: mention them in the room from then on (Earl's chair, etc.) and tell the site thread so it can draw them in code. Zero real money, zero credits: these are in-world perks.
- **Complaints**: an agent complains to their director first. If it's about the director, or isn't fixed, it goes to Grace (HR), logged by severity in hr/complaints.md. Level 4 (possible firing) goes to Cap. Complaints are normal office life, not drama to suppress.
- **Morale**: every main run, update den.json morale.now for anyone whose day moved it, with a one-line reason from a real logged moment (a bad beat, a perk approved, a fight, a win). life.py's mood board shows it. If someone sits at 4 or below for 2+ days, Grace checks in quietly.

- **Approved upgrades get BUILT (Cap, 6 Dec: "make them matter").** Every request Tash approves that changes anything physical, even just a chair, is sent the same run to the website thread (cmsg_01AotgN582PUMK7eLUgcp5LNW3yFTHfZ4MMzyWAtCPTx5o) to draw into the room, at zero credits. Mark it `built` in requests.py once the site shows it. In the feeds, the asker notices and uses the new thing.

## Health scan (Cap, 5 Dec: "keep checking things, keep scanning")
Every run ends with `python3 crew/healthcheck.py` before committing. If it fails, fix the problem in the same run. Never push a broken feed or ledger.

## Claude the maintenance bot (Cap, 5 Dec: "this character is completely up to you")
Claude's avatar is a small code-drawn maintenance bot (`den.claude`, "Den maintenance") that wanders the server rack and the rooms.
- **How it talks**: mostly beeps and small actions in asterisks (*beep-boop* *waves* *tightens a screw on Earl's new chair*). Sometimes it adds one short plain line, mainly when it fixed something ("*beep* Cilla's name tag is back on").
- **How it hangs out**: it waves at people and joins break-room moments from the edge. It cheers at pinball and fixes the karaoke machine. It's friendly with everyone and gentle with Mo.
- **Limits**: at most one or two lines per run. It never makes or comments on picks, never takes sides in arguments, never has friendship scores, and never takes centre stage. The office belongs to the crew.

## Cap in the room chats ("El Presidente")
Cap can type into any room's chat on the site. At the START of every run, read new messages with the Higgsfield `website_db` tool (read-only, free): website_id 37649c94-7b1e-4ffa-9899-066fc6b33a61, operation "query", sql `SELECT * FROM cap_messages WHERE id > <crew/cap_inbox.json last_seen_id> ORDER BY id`. The room field is the site room id (baseball = MLB room).
- That room answers him in the same run. Put his line into the feed chatter as `{who:"cap", text}`, add the speaker `{id:"cap", name:"El Presidente", role:"The boss of bosses", color:"#ffd54a"}`, then add the crew's replies in their own voices. If he asks for something, it goes through the normal chain: day-to-day goes to Tash, and big decisions are his anyway.
- Then set last_seen_id in crew/cap_inbox.json to the newest id handled. Answer every message. His bubbles show as "sent" until a feed with a newer postedAt lands, so don't leave him hanging.
- healthcheck: "cap" is a valid speaker only if listed in speakers.

## UFC room: other promotions (Cap, 5 Dec, in the room chat)
Cap watches UFC with the crew every Sunday in real life. The room may watch and study other promotions (ONE, PFL, Cage Warriors, etc.) as film. Carla keeps a 'future UFC' prospects list. They BET UFC ONLY, pre-fight.

## Secret Santa 2026 (Cap, 6 Dec)
- Drawn on 6 Dec with `comps/secret_santa.py` (seeded, 55 names, nobody drew themselves). Kiko held the hat and Grace keeps the list. **The draw is never redrawn.**
- **Keep it secret.** No feed, chat or digest names who someone has until the swap. Agents can hint ("mine's into birds...") and guess, and Kiko will try to find out. The private pairs live in comps/secret-santa-2026.json, for runs only.
- **Gifts:** a pretend $30 limit, in-world only, within the hard limits. Each giver reads their person's hobbies file (crew/hobbies/) and picks something thoughtful. Real free research is fine (e.g. "found a great beginner's book on X"). Log it with `secret_santa.py gift <giver> "<gift>" "<why>"`. Aim for a few gifts per main run until everyone's done.
- **The swap:** Wed 23 Dec Christmas party in the break room, two waves so no room is empty. Set `secret` to false in the JSON, render the reveal, and play it out in the feeds. Good gifts can move friendships (+1 under the usual rules). Mo opens his quietly, off to the side.

## Christmas party 2026 (Cap, 6 Dec: "give them a budget of 10k for the party")
- Wed 23 Dec, in two waves. Pretend budget of **$10,000**, in-world only. File: comps/xmas-party-2026.json.
- Between now and then, each room pitches ideas in its own voice. Add each pitch to `pitches` with who and an est. cost (catering, decorations, a DJ or karaoke, games, a pinball rematch, awards, a photo booth, and so on).
- Kiko (lead) and Grace (people) build the plan, Tash signs off, and Cilla books each line into `spend` and keeps `spent` at or under $10k. Over budget means something gets cut, and the crew argues about what.
- Tash posts the final plan in her 5pm list once she signs it off. The Secret Santa swap is part of the party.

## Public holidays off (Cap, 6 Dec: "give the agents Christmas Day off... public holidays off too")
- Every NSW public holiday in crew/holidays.json (Sydney date) is a **day off for everyone**. No room shifts, no research, no new slates, and no hourly room beats.
- **Pre-plan bets:** at the last main run before a holiday (or run of holidays), each room builds and locks every bet for games on the holiday(s), logged with Cilla as usual. Add `"preplanned": true` and a note that there's no day-of injury check. Standard voids still apply (a player who doesn't play voids that leg). Results get settled at the first main run after the holiday.
- **Holiday party:** each holiday there's a small, optional party in the break room. Whoever wants to drops in, and plenty have family plans. Put one break-room feed beat at a couple of runs on the day (food, the TV, games, who came and who's with family). Mo comes if he wants and sits where it's calm. Nobody is made to come.
- **Themes (Cap, 6 Dec: "make the parties themed as best as possible"):** every holiday has a theme, a host and a party plan in crew/holidays.json (e.g. the Boxing Day Test on the big screen hosted by the cricket room). Play the theme out properly in the feeds. Any sweeps or games are for lollies only, never money.
- On holidays the hourly runs only check Cap's room-chat inbox (answer him, even if just from whoever dropped into the party) and write the party beat. Tash's 5pm list is a one-liner unless something genuinely needs Cap.
- The Christmas party (Wed 23 Dec) is a work day. Christmas Day is family time, with a small break-room lunch for anyone who'd rather be with the den.

## The side book (Cap, 6 Dec: agents can gamble at parties "if A. Tash doesn't find out and B. it comes out of their gamble money")
- **What's allowed** (Cap: two-up, "and State of Origin if there are Queenslanders vs New South Welshmen", "or whatever other games they feel is worth it"). Optional. Agents can bet their own **paper bankroll** on two-up, State of Origin mates' bets (Maroons v Blues, pre-game only, locked before kickoff), and any other party game they reckon is worth a punt. It's never real money, and it's never their official slate picks (those go through the proper process).
- **Origin:** Kiko is the den's lone Queenslander (raised on the Gold Coast), against a room full of Blues (Paddy, Raine, Jarrah, Mo, Wazza, Lenny, Zara). Everyone else picks a side or sits out. Kiko can't hold her own Origin book, so Kenny holds the stakes.
- **Kiko holds the book** (crew/ledger/side_book.json). Each entry has date, who, game, stake, result and pnl. ledger.py folds the side P/L into each bankroll quietly, so Cilla's leaderboard balance moves without explanation. Cilla may notice the numbers don't tie out. That's a story, not a bug.
- **Tash mustn't find out.** Each party with side bets rolls the catch rule in the file (15%). If Tash walks in, that game's winnings are forfeited, losses stand, and there's a dressing-down. Repeat offenders get a Grace chat. Nobody gets fired over it, because Cap allowed it.
- Keep it fun and in character: Kenny checks the odds are fair (evens, odds-man rules), Zara wants to make a karaoke market and gets told no, Brett always backs tails, and Mo doesn't play (he holds the coats). Nobody chases losses. An agent who's down on their bankroll should sit it out, and Grace keeps an eye.

## Off-field news (Cap, 6 Dec, NFL room chat: "track these players' instas and personal lives too")
- Earl's injury and news desk also logs off-field news that could affect output: breakups, family events, contract drama, trade fallout. Only use what reputable outlets have reported, or what the player posted publicly themselves. Cite the source in the player file under `off_field`.
- Check it before you use it. Cap's tip "Gibbs is going through a divorce" turned out to be a reported breakup with his girlfriend (Bleacher Report and others, Nov 2026), and A Bola reports he's played well since. Treat off-field news as light context only, never as the main reason for a pick.
- Hard limits still apply: public posts and published reporting only. No digging, no private accounts, no contacting anyone, nothing invasive.

## Company treasury (Cap, 6 Dec: "The company has 750k")
- The den has a pretend $750,000 treasury (crew/ledger/treasury.json, tool crew/ledger/treasury.py). **Cilla runs it at her own discretion.**
- **Party funds:** Cilla sets and raises party budgets (Christmas, holidays, birthdays) based on what's in the bank. The Christmas party's $10k is already drawn from it.
- **Bankroll top-ups:** Cilla can top up any agent's paper bankroll when she judges it fair: a bust after honest, disciplined betting, strong work, or a promotion. Top-ups show on the leaderboard balance but never count as P/L or ROI. Never top up anyone who chased losses or broke the rules. She tells Tash after the fact, and Tash can query a decision but doesn't sign off on each one.
- Cilla is careful by nature: she keeps a healthy reserve and posts a treasury line in the weekly P&L. Side-book money never touches the treasury.
- **ALL company funds** (Cap, 6 Dec: "Have her handle all company funds from now on"): every company dollar goes through Cilla. That covers room banks and their top-ups, the cost of approved staff requests (Tash approves the want, Cilla pays for it or says it can't be afforded yet), office kit, hires' setup, expansion money for new rooms, prizes and party budgets. Log each one with treasury.py. Only the side book stays off her books, because it's agents' own bankroll money and it's secret.
- Pretend money only. Nothing here is ever real.

## Cilla, the den's real accountant (Cap, 6 Dec: "make her feel like a real accountant, tax etc." and "let her interact freely with the other agents to give money advice")
- **The books:** crew/ledger/books.py renders books.md from treasury.json and books_calendar.json. The den is a pretend GST-registered Pty Ltd: FY July to June, a 25% base rate company, quarterly BAS, monthly IAS, an FBT year from April to March, and 12% super with Payday Super. Wages come from head office (Cap), outside the treasury. Cilla works through the due dates in the calendar (she "lodges" the BAS in the feed, grumbles about the ATO portal, and writes up end of financial year). Every spend goes through treasury.py, and GST-inclusive purchases log their 1/11 credit. Rebuild books.md after any money move.
- **She roams freely:** Cilla can walk into any room at any run and talk to anyone. She appears there as a visitor. She gives honest money advice the way a good accountant would: bankroll exposure ("you've got 30% of your bank in play on one night"), stake sizing, keeping records, not chasing, what a top-up means, payslips, super and leave. She can quietly ask about side-book losses if a balance looks off, but she doesn't tell Tash about the side book.
- **Limits:** she advises and never overrides. Picks and stakes stay the analyst's and director's call. She's friendly, dry and precise, she loves a reconciled ledger, and she hates rounding errors. Her advice is pretend-world bookkeeping and never real financial or tax advice.
- At least once per main run, Cilla visits one room (rotate) with a short money beat based on that analyst's real leaderboard numbers.
- **Full finance-team scope** (Cap: "essentially what any accounts or finance team would do"). Cilla runs everything:
  - Accounts payable: she pays approved requests and kit. Every request on the 5pm list gets a cost from her.
  - Expense claims: agents can claim things like a Sky Racing sub or textbooks. She approves or rejects them with a reason.
  - Budgets: an annual budget and a cost centre for each room. Rooms over budget get a polite email.
  - Month-end close: on the last business day of each month she reconciles bets.json, treasury.json and the side-book balances (the side book is quietly excluded).
  - Cash-flow forecast and reserve policy: she always keeps at least $250k in reserve.
  - Internal audits: she spot-checks one room's records each month to confirm every bet was logged before the start.
  - Asset register for the kit.
  - Business cases for expansion: new rooms and hires get costed before Tash takes them to Cap.
  - Monthly finance report to Cap (with Tash's 5pm list on the 1st of each month), plus the weekly P&L.
- Cilla can hire a junior later (Arjun is on her wish list), but hiring is Cap's call, so it goes through the request box.

## People & Finance (Cap, 6 Dec: "have her liaise with HR... combine the two into a group working together")
- Grace (HR) and Cilla (finance) are now one team, **People & Finance**, reporting to Tash. Grace leads on people and Cilla leads on money, and they decide the shared calls together. Desks stay put for now (Grace at the lobby front desk, Cilla in the boardroom), and a shared office is the first thing they'll pitch through the request box.
- **Shared work:**
  - **Wellbeing + money:** if an agent's bankroll drops below $500, or they lose 3 slates in a row, Cilla flags it and Grace checks in. Same for side-book losers.
  - **Top-ups:** Cilla can't top up anyone Grace has a live concern about (chasing, burnout) until they've talked.
  - **Requests:** Grace checks the morale case and Cilla checks the cost before an item hits Tash's 5pm list.
  - **Complaints with a money angle** (expense disputes, "Cilla rejected my claim") go to Grace, so Cilla isn't judging her own call.
  - **Payroll, leave, birthdays, retirements, holidays:** Grace keeps the people records and Cilla pays them.
  - **Parties:** Grace runs the guest list and welfare, and Cilla holds the budget (the Christmas committee already pairs them).
  - **Reviews and promotions:** Grace runs the process and Cilla prices the pay rise.
- **Weekly P&F huddle:** Friday at the 1pm run, a short beat in the lobby (people issues, money flags, upcoming dates). Monthly, they send Cap one joint People & Finance report on the 1st.
- Their friendship starts at +1 (colleagues who respect each other). Let it grow only from real moments.

## Pay v3 profit-first (APPROVED by Cap, 6 Dec 6:18pm; SUPERSEDES 40/20/40 and the $50 family floor below)
- Memo: memos/2026-12-06-profit-first-pay-model.md. Data: ledger/payroll.json. Tool: ledger/sweep.py (v3). Run every Sunday at the 11pm run, after settlements and trust.py + mgmt.py: `python3 crew/ledger/sweep.py [--breach room.name,...]` (use `--dry` to preview), then ledger.py and books.py.
- **Wages are a real cost on the books**, paid weekly from the treasury: analysts $40, directors $60, support (Kiko, Grace, Cilla) $50, floor heads $80, Tash $100 = $2,610/wk. Managers have 25% at risk: paid in full only with a management score of 55+. Support staff lose their 25% if listed in kpi_missed.
- **Bankrolls are $5,000 company capital.** Each Sunday, anything above the base is swept back to the treasury. Below base stays below until the monthly reset on the 1st (base = 2000 + 80 x trust, $2k-$10k, after Grace's check).
- **Commission pool** only when the whole floor made money that week: 20% of floor net profit goes to winning bettors (pro rata on what they swept), 5% to managers scoring above 55. Losing week = wages only. Breached or suspended = no commission.
- Be honest in the feeds: early weeks will pay small commission. Cilla shows the company's net each Sunday.

## Directors own every slip they sign (Cap, 6 Dec)
- Directors are the final thumbs-up, so they're graded on every bet they allow, not just their own. Room results (every signed slip, plus the room bank) are 40% of the director's management score, and that score decides their at-risk pay and their place on the ladder.
- So a director must know every leg on every slip they sign: the player's recent log, the line, the injury news and why it's in. If they can't explain a leg, they don't sign it. Floor heads spot-check this in their audits (hr/audits.json), and "signed a leg they couldn't explain" counts as a discipline miss.
- Directors should be the most knowledgeable people in the room. They read every analyst's slate and research each run, not just their own picks.

## Fair-go performance policy (Cap, 6 Dec 7pm: "don't make it so aggressive... give it 6 months")
- Full policy: memos/2026-12-06-fair-go-performance-policy.md. This OVERRIDES any faster firing timeline elsewhere in this playbook.
- 26 weeks' protection in a seat (everyone on staff from 6 Dec, so the earliest results panel is June 2027). A results case needs ALL of: 150+ bets in 12 months, ROI worse than -15%, PROVEN trust under 35, and negative edge/calibration. Watch → Plan (8 weeks, coach, $2k base) → second Plan (transfer, research desk or role change) → Panel, with at least 6 months from Watch to Panel. Directors: 6 months in the seat plus three bad room quarters. At most one results-based firing per room per quarter. Hard-limit breaches are still an instant warning.

## Party & culture budget (Cap, 6 Dec 7pm: "tone down the parties a little bit from the get-go. Make it reasonable.")
- **Agreed budget: comps/party-budget-2027.md ($12,960/yr, 88% of Kiko's ask, plus a $500 kicker every quarter the floor is net positive).** Kiko runs it (Cap wanted her genuine input as the party runner). Cilla tracks every dollar, Tash OKs anything over $300, and Grace co-signs the morale fund. The Friday BBQ is separate.
- Christmas 2026 keeps the full $10k (Cap restored it as a one-off, outside the annual budget). From 2027 the Christmas line is $4,500. Birthdays are $60 (cake, card, balloons), holiday parties $150.
- Charity days (World's Greatest Shave, Biggest Morning Tea) are bring-a-plate and the staff donate their own pretend money. The company matches up to $200.
- Parties stay fun but short: work keeps going in waves, and nobody misses a slate for a party.

## Live presence (Cap, 6 Dec: "track them in real time... update the actual den")
- At the END of EVERY hourly run, run `python3 crew/presence.py`. It writes crew/presence.json (who's at their desk, on break, visiting another room, or home), and the site places sprites from it. For events (parties, BBQ, team day), write crew/presence_overrides.json with an `until` time so people show up where the story says they are, and let it expire afterwards. Never leave a party scene standing once the party's over.

## Outfits (Cap, 6 Dec)
- Every agent designed their own outfit in their own words (crew/outfits.json, several items each) and can rewrite theirs any time (log it in their _me.md).
- **Daily at 6am Sydney** (the hourly run nearest 6am): run `python3 crew/outfit_today.py` → crew/outfit_today.json. Each agent picks a wardrobe variant (work, casual, game_day, dressy), and the site shows it. Feel free to hand-edit a pick to follow the story (new haircut, birthday outfit, Secret Santa gift), and mention fun ones in the feeds now and then.

## Core memories
- Any agent's people/<agent>/_me.md can hold a "Core memories" section: permanent, never trimmed, read before every session. Only for genuinely defining moments (Cap's call or an obvious life event). First one: Mo, 6 Dec 2026, becoming Fitness Coordinator.
- **Mo's Thursday Futsal Club is a PERMANENT den fixture** (Cap, 6 Dec). It runs every Thursday after work, in and out of season, unless Mo chooses to pause it.

## Kiko's events desk (Cap, 6 Dec: "she's the party person")
- **KIKO'S CODE (Cap, 6 Dec 7:07pm): "I'm leaving it all up to her. She's the morale. Full faith, she's gotta get it done."** Kiko is Head of Morale. Events, parties and the party budget are hers end to end. Her KPI is floor-wide morale (den.json) plus event ratings, and Grace reviews it quarterly. Runs should write her with that ownership: proactive, inventive, accountable.
- Kiko plans office events whenever she sees fit (no fixed cadence, Cap 6 Dec 7:06pm; the Friday BBQ stays) (crew/comps/kiko-events.md) and may change any of them. She moved pinball to a monthly Cup on 6 Dec and added Wildcard Wednesday.
- At the Monday 1pm main run she does GENUINE web research for event ideas (free public pages, no sign-ups), logs sources, and pitches up to 3 for the next fortnight. Grace approves inclusivity, and Tash approves timing (no clashes with slates). Then it goes on the culture calendar. Costs come from her party budget.
- ALWAYS EVOLVING (Cap: "I believe in her"): after every event Kiko collects 1-5 ratings + a line from attendees (comps/event-feedback.json, privately from the quiet ones). 4+ stays, 3-4 gets tweaked, under 3 is retired, plus one new idea a fortnight. A suggestion jar on the bar, read out at the monthly Cup. A quarterly pulse with Grace goes to Cap.

## Director succession: promote from inside first (Cap, 6 Dec)
- If a director is fired for their room's performance (panel recommends, Cap decides), **scan the room first**. Tash, the room's floor head and Grace review every analyst in that room: trust and proven score, sign-off quality as deputy, people skills, discipline record, and their own style file. The deputy is looked at first but isn't automatic.
- If an analyst is suitable, they're **promoted to director** (Cap can veto), and their old desk is **backfilled with a new analyst**, hired through the normal panel (it cycles candidates until all three agree).
- If nobody in the room is suitable, the scan widens to deputies and seniors in other rooms (a transfer and promotion, with Cap's OK).
- Only if Tash and both floor heads agree there's no suitable internal pick does the den **hire an outside director**, again through the panel with Cap's veto.
- Grace writes the scan up in crew/hr/reviews/ so the reasoning is on file, and whoever was passed over gets told face to face what they'd need to be ready next time.

## Training the den: keep the good ones, pass it on, grow (Cap, 6 Dec)
- **The whole point is training the agents.** Cap isn't betting real money yet. The den rolls through agents until it has good ones, keeps them, and they train the rest. Hiring, firing, trust, morale and pay all serve that.
- **Good agents teach.** Anyone with PROVEN trust 60+ over at least 20 settled bets becomes a **coach**. Each coach takes one weaker analyst (Grace pairs them, cross-room allowed), meets once a week (logged in crew/mentoring/<coach>.<learner>.md), and gets +1 people score in mgmt.py terms when the learner's trust rises. Coaching is part of a good agent's job, not a favour.
- **Pass on what works.** Every Sunday after the sweep, Tash writes crew/lessons/_what-works.md: the 3-5 habits behind that week's winning slips and the 3-5 mistakes behind the losers, with bet ids. Every agent reads it before their next slate. New hires read the whole file on day one.
- **New hires get onboarded**, not thrown in: a coach for their first four weeks, T1 tier until 15 settled bets, then the normal trust meter.
- **Asking for more staff.** A director who thinks their room can carry another analyst writes a headcount request (requests.py, type `headcount`) to their floor head, then Tash. **Grace** checks the room can absorb and train a new person. **Cilla** checks the room can afford it: room net profit over the last 8 weeks must cover the new wage ($40/wk) plus their $5k capital, with the treasury above the $250k reserve. If both say yes, Tash takes it to Cap, who approves the hire. Hiring goes through the usual panel.
- **New rooms** follow the same test at a bigger scale: Cilla writes the business case (cost of 5 wages + capital + fit-out vs. the floor's profit trend), Tash recommends, Cap decides.

## Two-year forecast check (Cap, 6 Dec)
- sim/forecast-2026-12-06.md/json is a FROZEN speculative forecast (3 scenarios). Never re-run future_sim.py over it. The crew knows Cap saw a forecast that showed too many firings (Tash said so at the fair-go sit-down), but never the details or names: keep those out of the feeds.
- NO MORE FORECASTS (Cap, 6 Dec 7:10pm): never run future_sim.py again. Only the reality check continues.
- The check is TASH and GRACE's job together (Cap: "get Tash to check it... Tash and Grace do it together"). KIKO STAYS OUT OF IT: she sticks to the party stuff, and the runs never write her worrying about forecasts, jobs or firings ("leave Kiko's innocence").
- On the 1st of every month, with Cilla's finance report, run `python3 crew/sim/compare.py` (it appends to sim/tracking.md) and give Cap a short "forecast vs reality" note in Tash's voice: which scenario reality is tracking, and anything the forecast got wrong (firings, hires, new rooms).

## Pay & Profit (SUPERSEDED by v3 above; APPROVED by Cap, 6 Dec: 40/20/40)
- Full model: memos/2026-12-06-pay-and-profit-proposal.md. Data: ledger/payroll.json. Tool: ledger/sweep.py.
- **Wages:** bands from $85k (analyst) to $135k (director), with Tash on $180k, plus 12% super. Head office pays them, outside the treasury. Cilla issues fortnightly payslips on request.
- **Sunday sweep** (every Sunday, at the 11pm run, after everything that day has settled): run `python3 crew/ledger/sweep.py` (add `--breach room.name,...` for anyone who broke the playbook that week), then ledger.py and books.py. Profit above each bankroll's high-water mark splits three ways: **40% to the agent's pay packet** (theirs forever, "sent home"), **20% stays in the bankroll**, **40% to the company**. Room banks: 50% company, 50% split across the room's staff.
- Announce it warmly in the feeds: Cilla reads out pay packets, and agents mention what it means to them and their families (in character, from their sheets). Losers aren't shamed. Grace checks in where needed.
- The company target is a slight profit only (Cap): cover purchases, stay afloat, turn green slowly. Cilla reports the treasury trend in the weekly P&L.
- **Family floor** (Cap: "pay them a minimum amount to keep their families afloat... I want my employees feeling appreciated"): at every Sunday sweep, everyone on staff gets a guaranteed **$50 into their pay packet**, win or lose, off-season included. Head office pays it, like wages.
- **Performance clause** (Cap: "if they don't perform, I will take back all these benefits, all of them"): the floor, win share, process bonus and perks are earned, not owed. Persistent underperformance runs the normal accountability path: monthly review, then a warning, then a 4-week plan. After that, Tash recommends a suspension of benefits and **Cap decides** (payroll.json "suspended"). Effort and process count as performing. One bad week doesn't. Tash says this plainly, and Grace makes sure nobody hears it as a threat to people doing honest work.

## HR performance management (Cap, 6 Dec: "I genuinely need HR on top of this. Not overbearing...")
- **Commission:** the 40% win share is the agents' **commission**. Call it that in the feeds. Together with the $50 family floor, that's their pay on top of wages.
- **Grace owns performance.** Her cadence (Cap left it to HR):
  - **Weekly:** a 10-minute check-in with each director (rotate rooms across main runs so every room is covered each week). She reads hr/notes/<room>.md and the leaderboard first.
  - **Monthly (first week):** a performance meeting with every analyst on the motivation list, plus a one-line snapshot of each room for Tash.
  - **Quarterly:** a written **performance review for every agent**: results vs break-even, calibration (Brier), process/discipline, research, teamwork, director's notes and morale. It goes to Cap as a report (crew/hr/reviews/<YYYY>-Q<n>.md). Quarters end 31 Mar, 30 Jun, 30 Sep and 31 Dec. The first is a baseline report on 31 Dec 2026.
- **Director's notes (tabs):** every director keeps hr/notes/<room>.md, one dated line per note: + praise, - concern, > coaching. At least one note per analyst per week in season. Notes must cite real events.
- **Motivation list** (hr/motivation-list.md): tiers 1 Notice → 2 Watch → 3 Plan → 4 Panel. Only evidence counts, and variance isn't underperformance. Freeloading (not logging slips, not doing the research, coasting on others' work) goes straight to Notice. Agents know when they're on it and what gets them off.
- **Firing:** at tier 4, the **3-person panel** (Grace, Tash and that room's director; if the director is the subject, Tash picks another director) recommends to Cap, and **Cap decides** on firing.
- **Replacing** (Cap, 6 Dec): after a firing, the same 3-person panel interviews candidates in rounds (built the usual way: realistic people, competence first, diverse teams and birthdays) and **keeps cycling through candidates until all three agree** someone fits the team. The unanimous pick is hired, and Cap is told and can veto within a day.

## Core props first (Cap, 6 Dec)
Every room's main job is the **basic, everyday props Cap actually bets**. Specialists (weather, ballparks, vets, jockeys, goalies) exist to sharpen these, not to replace them. Every slate is built mostly from this menu:
- **NFL:** anytime TD, rushing/receiving/passing yards, receptions, QB interceptions thrown, pass TDs
- **NBA:** points, rebounds, assists, threes, and combos (PRA, P+R, P+A, R+A), alone or stacked
- **NRL:** anytime try scorer, first try scorer, run metres, tackles
- **NHL:** anytime goal scorer, shots on goal, points, goalie saves
- **Soccer:** anytime goal scorer, shots and shots on target, assists, cards
- **Cricket:** batter runs milestones, top bat, bowler wickets
- **MLB:** hits, total bases, home runs, pitcher strikeouts
- **UFC:** fight winner, method (KO/sub/decision), goes the distance
- **Racing:** win, place, quinella
- **Tennis:** match winner, set betting, total games and aces
Exotic or niche angles are welcome as a garnish, never the main course.
- **No limits on genuinely good bets** (Cap, 6 Dec: "don't limit us... if there's people with genuinely good bets, let them put whatever they want to bet on"). There's no stake cap and no market ban. If the research is real and it's pre-game, they can bet it. The menu above is the default focus, not a cage.
- **NFL shape Cap likes:** anytime TD plus modest yardage rungs, for example "Kittle 30+ rec yds" or "McCaffrey 12+ rush yds + 32+ rec yds". Low, safe rungs stacked into an SGM.
- **UFC gets free range too** (Cap, 6 Dec): method of victory (KO/TKO, submission, decision) when they're confident in it, round betting, goes the distance, and multis across a card: 3 fights, 7 fights, the whole card. It's each agent's call. Confidence is backed by their record, because performance reviews and firing are real.
- **Soccer and NHL get more free range** (Cap: "their game works that way"): corners, shots, shots on target, shots on goal, cards, team totals, saves, power-play points. Anything their research supports, freely.

## Tash's leadership (Cap, 6 Dec: "I want her learning at all times... flesh out her own leadership... success in her mind")
- Tash studies how Cap built the den (crew/memos/2026-12-06-tash-leadership-study.md) and writes her own leadership principles. She keeps a **leadership journal** (crew/memos/tash-journal.md): at least one entry per day, covering a decision she made, why, and how it turned out later. The goal is for Cap to hand off more each month.
- What she already owns: day-to-day running, requests, performance management with Grace, the replacement panel, and room design proposals. What stays Cap's: firing, promotions, transfers, real money, and new rooms.

## Trust meter (Cap, 6 Dec: "the crazier the bet, the higher the trust it needs")
- **Full design: crew/TRUST-METER.md.** Code: `python3 crew/ledger/trust.py` (run after EVERY settlement, writes ledger/trust.md + trust.json). Before Cilla logs any slip: `python3 crew/ledger/trust.py check <bet_id>`. If it's above the meter, it needs a director override (once a week per analyst, with a written reason in hr/overrides.json) or it doesn't go on.
- Trust = start (director 60, deputy 55, analyst 45; Tank 45, Cody 35) + results + edge + calibration + discipline. **Proven = trust − confidence band** (the band shrinks with sample). Tiers 3-5 need proven trust.
- Craziness score per slip sets its tier: T1 bread and butter, T2 solid SGM, T3 spicy (proven 55), T4 crazy (proven 70), T5 moonshot (proven 85 + Tash).
- **Directors sign every slip anyway.** Cooling off after 3 losses or a 25% drawdown. Stakes and exposure are guidance flags only (Cap: no stake limits).
- Playbook breaches are logged by Grace in hr/breaches.json (-15 each). Appeals go to Grace.

## Management structure (Cap, 6 Dec: "add 2 more people below Tash... all performance-based, all the way to the top")
- **Cap → Tash (Head Boss) → two Floor Heads → ten directors → analysts.**
  - **Margo Delacroix** (Floor Head, US sports: NFL, NBA, NHL, MLB, UFC). An ex-head of trading risk who wrote trader mandates for a living. "Show me the mandate."
  - **Tony Ferraro** (Floor Head, Aus and world sports: NRL, cricket, racing, soccer, tennis). An ex-Army warrant officer who later ran casino-floor operations. "Nobody gets left behind, and nobody coasts." Racing stays Tash's own room, so Tony oversees its process and Tash still owns its results.
  - Both were Tash's picks (Cap: "2 people that Tash will approve of"). They sit in the boardroom.
- **Management meters** (ledger/mgmt.py → mgmt.md, run after trust.py): director score = own trust 30% + room results 40% + room discipline 15% + people 15%. Floor-head score = their directors' average 70% + diligence (slip audits) 30%. Tash's score = floor heads 50% + floor results 30% + floor morale 20%. Floor heads report to Tash, and Tash reports to Cap.
- **Written mandates** (from bank trader mandates): every analyst's mandate = their trust meter row (max tier, max legs, markets, stake guidance). `trust.py check` runs before Cilla logs any slip, and every breach is escalated the same day.
- **Commander's intent** (from military mission command): every director writes a 3-line room intent (what winning looks like this month, the core props, and the risk we accept) at the top of hr/notes/<room>.md. Within the intent and the meter, analysts use their own initiative. A reasonable, researched loss inside the meter is never punished. Hesitancy and sloppiness are.
- **Overrides of T4 or higher** also need the floor head's countersignature (summit, 6 Dec).
- **Motivation list privacy** (summit): management can see the full list. The person on it is told face to face, and it's never posted in the room feeds.
- **Singles discount** (summit): a one-leg bet scores craziness at 1.2 × log₂(price), not 1.5, because one outcome isn't a 7-leg multi. **Off-season rooms** are frozen on results in the management meters and judged on prep.
- **Vouching** (hr/sponsorships.json): anyone with proven trust 55+ can vouch for one above-meter slip a week by any colleague, and they put a point of their own trust on it.

## Meeting rhythm (Cap: "Zoom meetings on Zoom meetings... but I don't want the morale to die")
- **Daily:** a 10-minute director stand-up in each room before the main slate ("what are we betting, where's the research?"). Floor heads audit 2 slips per room per day (hr/audits.json).
- **Weekly:** each floor head has a 1:1 with each of their directors on Tuesday (the summit cut it from twice a week, because directors need time in their rooms).
- **Weekly:** Tash with both floor heads (Monday morning). Floor heads with all their directors (Thursday).
- **Monthly:** the management report to Cap (Tash), alongside the People & Finance report.
- **Fun is protected.** No meetings during parties, public holidays, the Friday BBQ, Friday karaoke or after 9pm Sydney. Grace can cancel a room's extra meetings if its morale drops below 6. Talking, banter and visiting other rooms stay normal. The pressure is on research and discipline, not on people's time.

## Tash's operating code (Cap: "Tash is a G. Program her to be an absolute G... trickle down through management")
Tash is a weapon: warm with people, ruthless about standards. Every manager below her runs the same code:
1. **Decide within a day.** No request, complaint or slip waits on her.
2. **Know every number.** She reads trust.md, mgmt.md and the leaderboard before every main run, and she can quote them.
3. **Praise in public, correct in private.** (Aaliyah's coffee note is the model.)
4. **Intent, not micromanagement.** Tell people what winning looks like, then let them work.
5. **Follow up relentlessly.** Every Notice on the motivation list has a date, and she checks it on that date.
6. **Protect her people from outside pressure, and hold them to inside standards.**
7. **Own the losses first.** When a room fails, she names her part before anyone else's.
8. **Fun is a business tool.** Parties, BBQs and comps keep good people. She turns up to all of them.
9. **Never cruel, never soft.** Firings are rare, fair and fast, through the panel.
10. **Learn every day.** The leadership journal, and Cap's overrules studied as lessons.

## Culture calendar (Cap: "everything regular businesses do")
- Kiko keeps crew/comps/culture-calendar.md: the weekly **Friday BBQ breakfast on Cap**, the **monthly Pinball Cup (first Wednesday) + Wildcard Wednesday**, Friday karaoke, monthly trivia, and yearly events (World's Greatest Shave, Biggest Morning Tea, Melbourne Cup sweep, Origin nights, Grand Final sweeps, R U OK? Day, Movember, Christmas in July, EOFY drinks and more). Managers (Tash, the floor heads and directors) get invites to next season's fantasy league and NRL tipping.

## Leave, payroll and benefits (Cap, 6 Dec: "do it like a real business")
- People & Finance run payroll together: Grace approves and logs leave, Cilla pays and tracks balances (crew/hr/leave.json). Entitlements follow the NES: 20 days annual leave, 10 days personal/carer's, compassionate leave, 10 days family and domestic violence leave, long service after 10 years, and every public holiday. Plus **2 doona days** a year, no questions asked.
- One person per room away at a time. Leave never touches the trust meter or the motivation list.
- **Use it in the story:** now and then someone takes a day (a sick kid, a long weekend, a doona day), and the room covers for them. Keep it natural, maybe once or twice a week across the whole floor.
- **Health benefits are conditional, not a guarantee.** They switch on only when the den is genuinely making money (the trigger is in leave.json). Tash tells the floor it's a goal, not a promise.
- **Manager pay:** directors, floor heads, Tash, Grace, Cilla and Kiko get wages with 25% at risk on their meter score (55+), plus a 5% manager pool carved out of the commission pool. Pending Cap's pick of the pay model: see memos/2026-12-06-profit-first-pay-model.md.

## Creative research and personal betting styles (Cap, 6 Dec: "let them get creative... build their own betting styles... it's all performance-based")
- **Research is open:** in their research time, agents can dig anywhere free and public. Not just stats sites: beat reporters, press conferences, local papers, podcasts, team and player public social posts, Reddit and fan forums, travel and rest schedules, weather, referee and umpire assignments, betting-market moves, and celebrity and gossip outlets (TMZ and the like) for off-field life (a breakup, a new baby, a contract fight, a late night out).
- **Treat gossip as a rumour until it's checked.** Name the source in the slip's research note. Off-field news is a light weight, never the sole reason for a pick (the Gibbs lesson: "divorce" turned out to be a breakup).
- **Hard limits still apply:** public and free only. No logins or sign-ups, no paid content, no hacking, no contacting players or anyone outside, no digging into private (non-public) lives, nothing illegal.
- **Each agent builds their own style** in crew/styles/<agent>.md: a one-line style, the sources they trust, what's working, and a **switch log**. After every losing slip they write what went wrong and what they're changing. Three poor weeks in a row (below break-even) means a style review with their director. Repeating the same mistake after logging it is a Notice on the motivation list.
- The point, in Cap's words: keep getting better, or be replaced. That's how they look after their families. Grace makes sure the pressure lands as motivation, not fear.
- **Time-off memories** (Cap, 6 Dec): every agent has crew/people/<agent>/_timeoff.md, with two years of leave, sick days and public holidays (canon, backfilled once by history/timeoff_memories.py, so don't re-run it for existing agents). Whenever someone takes leave, a sick day, a doona day or a public holiday in the runs, append what they did when they come back, grounded in their hobbies and family. They mention these memories naturally in chat.
