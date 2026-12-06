# Analyst leaderboard (Cilla's ledger)

Pretend money only (Cap's paper period). Every analyst started with a $1,000 bankroll. Each room's joint bets use a separate $1,000 room bank. Every bet was logged before the start. Ranked by bankroll, then leg hit rate.

| # | Analyst | Room | Bankroll | In play | Slates | Won-Lost | Slate hit % | Break-even % | Beating the price? | Legs hit | P/L | ROI |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Zara | NBA | $730.00 | $270.00 | 2 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 2 | Gunnar | NBA | $840.00 | $160.00 | 2 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 3 | Matej | NBA | $850.00 | $150.00 | 2 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 4 | Aaliyah | NBA | $700.00 | $300.00 | 2 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 5 | Danny | NBA | $820.00 | $180.00 | 2 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 6 | Priya | NFL | $880.00 | $120.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 7 | Earl | NFL | $920.00 | $80.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 8 | Brett | NFL | $940.00 | $60.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 9 | Theo | NFL | $900.00 | $100.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 10 | Remy | NFL | $900.00 | $100.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 11 | Luis | SOCCER | $900.00 | $100.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 12 | Jiwoo | SOCCER | $900.00 | $100.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 13 | Kenny | SOCCER | $900.00 | $100.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 14 | Callum | SOCCER | $900.00 | $100.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 15 | Samira | SOCCER | $900.00 | $100.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 16 | Wazza | RACING | $950.00 | $50.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 17 | Ahmed | RACING | $970.00 | $30.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 18 | Anjali | RACING | $940.00 | $60.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 19 | Lenny | RACING | $960.00 | $40.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 20 | Aiko | RACING | $960.00 | $40.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 21 | Ray | UFC | $900.00 | $100.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 22 | Tank | UFC | $940.00 | $60.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 23 | Tav | UFC | $880.00 | $120.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 24 | Carla | UFC | $930.00 | $70.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 25 | Hannah | UFC | $920.00 | $80.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 26 | NBA room bank (joint bets) | NBA | $800.00 | $200.00 | 2 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 27 | NFL room bank (joint bets) | NFL | $900.00 | $100.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 28 | SOCCER room bank (joint bets) | SOCCER | $900.00 | $100.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 29 | RACING room bank (joint bets) | RACING | $950.00 | $50.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |
| 30 | UFC room bank (joint bets) | UFC | $950.00 | $50.00 | 1 | 0-0 | 0% | - | - | 0/0 | +$0.00 | +0% |

## Calibration (are their hit estimates honest?)

Expected leg hits (from their own est. %) vs actual. A Brier score under 0.20 is good, and lower is better. Over-confident analysts hit fewer legs than they expected.

| Analyst | Legs | Expected hits | Actual hits | Brier |
|---|---|---|---|---|

Break-even % is the hit rate you need at your average price (the average of 1/odds; @1.50 needs 67%, @3.00 needs 33%). Short prices are fine: what matters is beating your own break-even. Leg hit rate is the fairest early signal. Slate results swing a lot on small samples (Matej's rule: no conclusions before about 30 slates each).

## Departments: current week (in-season rooms only, ranked by ROI)

Only rooms with games and bets in the last 7 days are ranked, so it's fair (Cap's rule). Ranked by ROI, not raw dollars.

| # | Room | Bets | Won-Lost | Hit % | Break-even % | ROI | P/L |
|---|---|---|---|---|---|---|---|
| 1 | NBA | 12 | 0-0 | 0% | - | +0% | +$0.00 |
| 2 | NFL | 6 | 0-0 | 0% | - | +0% | +$0.00 |
| 3 | SOCCER | 6 | 0-0 | 0% | - | +0% | +$0.00 |
| 4 | RACING | 6 | 0-0 | 0% | - | +0% | +$0.00 |
| 5 | UFC | 6 | 0-0 | 0% | - | +0% | +$0.00 |

## Departments: full-year standings (every room, all season long)

Every room is on the table all year. Off-season rooms sit at 0 until their season starts. Ranked by ROI.

| # | Room | Bets | Won-Lost | Hit % | Break-even % | ROI | P/L |
|---|---|---|---|---|---|---|---|
| 1 | NFL | 6 | 0-0 | 0% | - | +0% | +$0.00 |
| 2 | NBA | 12 | 0-0 | 0% | - | +0% | +$0.00 |
| 3 | TENNIS | 0 | 0-0 | 0% | - | +0% | +$0.00 |
| 4 | NRL | 0 | 0-0 | 0% | - | +0% | +$0.00 |
| 5 | MLB | 0 | 0-0 | 0% | - | +0% | +$0.00 |
| 6 | NHL | 0 | 0-0 | 0% | - | +0% | +$0.00 |
| 7 | CRICKET | 0 | 0-0 | 0% | - | +0% | +$0.00 |
| 8 | RACING | 6 | 0-0 | 0% | - | +0% | +$0.00 |
| 9 | UFC | 6 | 0-0 | 0% | - | +0% | +$0.00 |
| 10 | SOCCER | 6 | 0-0 | 0% | - | +0% | +$0.00 |

Cap checks these tables. The directors of lagging rooms should be ready to explain what's going on.
