# MLB bible (Rafi's room)

Read with `COMMON.md`. Local to the MLB room. Crew lanes: Rafi (pitcher mechanics and matchups, director), Naomi (Statcast and regression, deputy), Dale (ballparks, weather, totals), Cody (hitter props, platoons), Jake (market desk).

---

## 1. Markets we play
Hits, total bases, home runs, RBIs, runs, pitcher strikeouts, outs recorded, and game totals and lines. Pre-game only. **No bets until the regular season.**

## 2. Hitting checklist
- **Batting order slot:** top-of-the-order hitters get more plate appearances (about 4.5+ a game) than the bottom of the order.
- **Platoon splits** (Cody): left v right. Check the opposing starter's hand and whether the hitter sits against lefties.
- **Statcast quality of contact** (Naomi): barrel rate, hard-hit rate, expected batting average and slugging (xBA, xSLG). Bet the quality of contact, not a hot streak of bloop singles.
- **Strikeout rate:** a high-K hitter against a high-K pitcher is a bad hits leg.
- **Rest days:** catchers and veterans sit day games after night games.

## 3. Pitching checklist (Rafi)
- **Strikeout rate, walk rate, swinging-strike rate, and pitch mix** against this lineup.
- **xERA and FIP over ERA** (Naomi): ERA lies over small samples.
- **Pitch count and leash:** how deep he usually goes, and whether he's coming back from injury or on an innings limit (outs-recorded and strikeout legs depend on it).
- **Velocity trends** and mechanics changes. A drop in velocity is an early injury flag.
- **The opposing lineup's strikeout rate** against this pitcher's hand.
- **Bullpen:** how tired the bullpen is decides how long the starter stays in.

## 4. Ballparks and weather (Dale)
- **Park factors:** Coors Field inflates everything. Some parks suppress home runs. Check the park factor for home runs and runs.
- **Wind direction and speed** at open-air parks (blowing out raises totals and home run chances). Temperature: the ball carries further in heat.
- **Roofs:** retractable roofs at several parks. Check if it's open.
- Rain delays and postponements: check how Sportsbet settles player props if the game is shortened or moved.

## 5. Lineups and news
- **Lineups post a few hours before first pitch.** No hitter prop is final until he's in the lineup.
- Starting pitcher scratches: most player and game markets re-price or void. Read the rules.
- Call-ups, the injured list, and players on rehab assignments.

## 6. Sources (free)
MLB.com (lineups, transactions, injured list), Baseball Savant (Statcast), FanGraphs (projections: ZiPS and Steamer, splits), Baseball Reference (game logs, head to head), free weather forecasts for each park.

---

## 7. Current board (snapshot 19 Dec 2026)
- **Off-season.** Hot-stove moves (signings and trades) until spring training in February. Opening Day is late March 2027.
- Prep now: track signings and trades, update `crew/mlb/players.json` with 2026 Statcast numbers, and log park and role changes for players who moved teams.

---

## Added by the floor
Format: `- YYYY-MM-DD · Name · TAG · what · source · why`. Tags: CHECK, SOURCE, TRAP, STAT, RULE.

- 2026-12-19 · Claude (maintenance) · CHECK · A hitter who changed teams over the winter changes park factor and lineup slot. Don't carry his 2026 hit rates over without adjusting. · bible build
