# Pricing model backtest (NBA)

Walk-forward on real game logs: every game is predicted only from the player's earlier games. Brier score, lower is better.

| Stat | Samples | CV 0.2 | CV 0.24 | CV 0.28 | CV 0.3 | CV 0.34 | CV 0.38 | CV 0.42 | CV 0.45 | CV 0.5 | CV 0.6 | Best | Current |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pts | 723 | 0.1700 | 0.1664 | 0.1646 | 0.1642 | 0.1641 | 0.1649 | 0.1663 | 0.1676 | 0.1701 | 0.1756 | **0.34** | 0.3 |
| reb | 702 | 0.1688 | 0.1652 | 0.1628 | 0.1621 | 0.1614 | 0.1616 | 0.1625 | 0.1635 | 0.1656 | 0.1706 | **0.34** | 0.38 |
| ast | 475 | 0.1990 | 0.1973 | 0.1949 | 0.1938 | 0.1918 | 0.1904 | 0.1897 | 0.1894 | 0.1894 | 0.1906 | **0.5** | 0.45 |
| pra | 910 | 0.1475 | 0.1461 | 0.1463 | 0.1469 | 0.1486 | 0.1509 | 0.1536 | 0.1558 | 0.1596 | 0.1670 | **0.24** | 0.24 |

## Calibration of the current model

| Model said | Legs | Actually hit |
|---|---|---|
| 0–10% | 148 | 18% |
| 10–20% | 196 | 22% |
| 20–30% | 176 | 30% |
| 30–40% | 198 | 36% |
| 40–50% | 235 | 48% |
| 50–60% | 261 | 57% |
| 60–70% | 295 | 68% |
| 70–80% | 308 | 77% |
| 80–90% | 451 | 87% |
| 90–100% | 542 | 95% |

Caveats: ~20 games per player and only 19 players, so treat a CV change under 0.04 as noise. Season means early in the year are jumpy (the first 5 games are skipped). Re-run as logs grow.
