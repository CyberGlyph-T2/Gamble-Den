# Improvement backlog (Cap, 5 Dec: "keep improving... as long as it's improvements")
Every MAIN run (8am, 1pm, 7pm, 11pm) picks the top unticked item it can finish in that run, does it, ticks it with the date and commit, and adds anything new it spots at the bottom. Zero money, zero credits, free sources only. Quick runs don't touch this.

## Data (winning comes from here)
- [x] players_db.py + stats_import.py + slate_check.py (5 Dec)
- [x] NBA game logs: Tatum, Avdija, Clingan, Jerome, Coward, Ausar, George, Reed, Queta (5 Dec)
- [x] NFL TD map week 14 from ESPN leaders (nfl/td_map.py, nfl/td-map-2026-wk14.md) (5 Dec)
- [x] NBA: Cap's named stars loaded (Giannis, Wemby, Brunson, KAT, Shai) + nba/stars.py star board (5 Dec)
- [x] NBA stars added: Jokic, Luka, Cade, Edwards (only 4 games, check his status) (5 Dec)
- [ ] NBA: logs for every other team's top 2 stars (ESPN roster page → id → gamelog)
- [ ] NBA: opponent-allowed splits. ESPN opponent page has no team names in WebFetch; try basketball-reference or team pages
- [ ] NFL: RB receiving and WR depth beyond the top 50 (team stats pages), red-zone touches if a free page has them
- [x] nfl/logs_import.py + logs for Gibbs, St. Brown, Bijan, London; td_map prefers logs. FOUND: ESPN leader pages mis-match names and stats (Gibbs 9 vs 16 rush TDs) (5 Dec)
- [ ] NFL: pull logs for every main scorer in Week 14 games before the 8am slate (leader-page rows are unreliable)
- [x] backtest.py: walk-forward backtest of price.py on 19 players' logs. Model is well calibrated (said 60-70% → hit 68%, 80-90% → 87%). Best CVs pts .34, reb .34, ast .50, pra .24, all within noise of current, so unchanged (5 Dec). Re-run weekly.
- [ ] Calibration on SETTLED legs: after 20, compare est_hit vs actual in ledger.py's Brier table
- [x] slate_check: teammate check on shared dates (move together / compete / independent). First finding: Jerome+Coward compete (7/16 vs 51%) (5 Dec)
- [x] NHL: nhl/leaders.py + players.json (top 50) + prop-map.md (anytime goal, 1+/2+ pts, 3+ SOG) (5 Dec)
- [x] Soccer: soccer/leaders.py + EPL scorer map (5 Dec)
- [ ] Cricket / UFC / racing: seed players.json (or runners/fighters) on first sessions

## People and culture
- [x] Grace onboarded (sheet, people files, complaint log) (5 Dec)
- [x] life.py: 14-day calendar, rituals, mood board, friendship watch (5 Dec)
- [x] comps/community.py: Quiz Night (fair mixed-room draw, results, pink trophy) + FIFA/2K Elo ladder (5 Dec)
- [x] ledger/aotm.py Analyst of the Month scorer (accuracy/discipline/research/teamwork) (5 Dec)
- [x] me_files.py: _me.md for all 49 remaining agents, seeded from real relationships (5 Dec)

## Site (coordinate with the site thread before touching it)
- [ ] Show LIFE.md's "next 3 events" on the lobby noticeboard
- [ ] Show the TD map / slate check on the NFL and NBA room boards
