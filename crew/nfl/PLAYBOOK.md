# NFL Room playbook

How a room session runs. A scheduled session follows this file from top to bottom. Everything uses free public sources. No paid APIs, no logins, no paywalls, and no Higgsfield credits.

## Files
- `memory.json` holds the room's memory: crew moods and arcs, relationship scores (-5 to +5), running jokes, house rules, lessons from watch parties, the pick record, and the tipping comp. **Read it first. Update it last.**
- `sessions/YYYY-MM-DD-sNN.md` holds one file per session, written in character. Read the last two before writing a new one so the story continues.
- `../../site/src/den/feeds/nfl.ts` is what the den site shows in the NFL room (latest card, chatter, comp, record). Regenerate it each session.
- The crew's full profiles live in the project files: `nfl-directors/data1.js` (Rémy, Priya, Earl) and `data2.js` (Theo, Brett). Tash's brief: `head-boss/tash-boudreaux-agent-brief.md`.

## Session types (Sydney time)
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

## How the debate runs
1. Doors open: banter that picks up running jokes, moods and last session's grudges from `memory.json`.
2. Watch party (Tuesday is the big one; other days can do 1 game): replay real games through box scores. Every replay ends with a **Lesson logged**.
3. The slate: a table of the games that matter, with lines, totals and key injuries, with source links.
4. Pitches: each analyst pitches from their own lane. Every pitch gets Brett's pre-mortem, Earl's injury check, Priya's numbers and a line-of-scrimmage reason before Rémy rules: ✅ approved (with units), ⏸️ hold, or ❌ sent back (with why).
5. Final card in the boardroom: Rémy's note to Cap, Tash's reaction, and the responsible gambling check, every time.
6. Tipping comp: straight-up tips for every game, each in character.
7. After hours: a short scene that moves a relationship (friendship, rivalry, mentoring, a running joke).

## House rules (never break)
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

## After each session
1. Write `sessions/<date>-sNN.md`.
2. Update `memory.json`: sessions count, moods, arcs, relationships, jokes, lessons, record (settle pending picks with real results), comp standings, watchlist.
3. Regenerate `site/src/den/feeds/nfl.ts` from the new session.
4. Commit and push.
