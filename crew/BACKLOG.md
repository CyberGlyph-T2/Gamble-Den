# Improvement backlog (Cap, 5 Dec: "keep improving... as long as it's improvements")
Every MAIN run (8am, 1pm, 7pm, 11pm) picks the top unticked item it can finish in that run, does it, ticks it with the date and commit, and adds anything new it spots at the bottom. Zero money, zero credits, free sources only. Quick runs don't touch this.

## Data (winning comes from here)
- [x] players_db.py + stats_import.py + slate_check.py (5 Dec)
- [x] NBA game logs: Tatum, Avdija, Clingan, Jerome, Coward, Ausar, George, Reed, Queta (5 Dec)
- [x] NFL TD map week 14 from ESPN leaders (nfl/td_map.py, nfl/td-map-2026-wk14.md) (5 Dec)
- [x] NBA: Cap's named stars loaded (Giannis, Wemby, Brunson, KAT, Shai) + nba/stars.py star board (5 Dec)
- [ ] NBA: logs for every other team's top 2 stars (ESPN roster page → id → gamelog)
- [ ] NBA: opponent-allowed splits (pts/reb allowed to position), to feed vs-opponent context
- [ ] NFL: RB receiving and WR depth beyond the top 50 (team stats pages), red-zone touches if a free page has them
- [ ] NFL: per-player weekly game logs for the main TD scorers in the games Cap likes (single-game SGMs)
- [ ] Calibration: after 20 settled legs, compare est_hit vs actual in ledger.py's Brier table and retune price.py CVs
- [ ] slate_check: add a correlation adjustment between teammates (pts legs on the same team compete for shots)
- [ ] NHL / cricket / soccer / UFC / racing: seed players.json (or runners/fighters) on first sessions

## People and culture
- [x] Grace onboarded (sheet, people files, complaint log) (5 Dec)
- [x] life.py: 14-day calendar, rituals, mood board, friendship watch (5 Dec)
- [ ] Quiz Night results table (crew/comps/quiz.json) + pink trophy holder on the corkboard
- [ ] FIFA/2K ladder table (crew/comps/ladder.json)
- [ ] Analyst of the Month scoring script from the ledger + peer reports (Dec 31 first award)
- [ ] _me.md files for every agent (only NBA + Cilla have them)

## Site (coordinate with the site thread before touching it)
- [ ] Show LIFE.md's "next 3 events" on the lobby noticeboard
- [ ] Show the TD map / slate check on the NFL and NBA room boards
