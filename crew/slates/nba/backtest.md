# Pricing model backtest (NBA)

Walk-forward on real game logs: every game is predicted only from the player's earlier games. Brier score, lower is better.

| Stat | Samples | CV 0.2 | CV 0.24 | CV 0.28 | CV 0.3 | CV 0.34 | CV 0.38 | CV 0.42 | CV 0.45 | CV 0.5 | CV 0.6 | Best | Current |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pts | 853 | 0.1653 | 0.1618 | 0.1600 | 0.1596 | 0.1597 | 0.1607 | 0.1622 | 0.1636 | 0.1663 | 0.1721 | **0.3** | 0.3 |
| reb | 830 | 0.1688 | 0.1650 | 0.1625 | 0.1617 | 0.1610 | 0.1612 | 0.1621 | 0.1631 | 0.1652 | 0.1703 | **0.34** | 0.38 |
| ast | 574 | 0.1907 | 0.1886 | 0.1862 | 0.1851 | 0.1833 | 0.1822 | 0.1818 | 0.1817 | 0.1821 | 0.1841 | **0.45** | 0.45 |
| pra | 1061 | 0.1393 | 0.1379 | 0.1382 | 0.1388 | 0.1406 | 0.1432 | 0.1461 | 0.1484 | 0.1525 | 0.1605 | **0.24** | 0.24 |

## Calibration of the current model

| Model said | Legs | Actually hit |
|---|---|---|
| 0–10% | 149 | 17% |
| 10–20% | 223 | 21% |
| 20–30% | 185 | 30% |
| 30–40% | 223 | 35% |
| 40–50% | 262 | 46% |
| 50–60% | 311 | 55% |
| 60–70% | 330 | 67% |
| 70–80% | 383 | 77% |
| 80–90% | 554 | 87% |
| 90–100% | 698 | 96% |

Caveats: ~20 games per player and only 22 players, so treat a CV change under 0.04 as noise. Season means early in the year are jumpy (the first 5 games are skipped). Re-run as logs grow.
