# The Trust Meter
*Built 6 Dec 2026 on Cap's order: "the crazier the bet, the higher the trust it needs... put every bit of effort into this trust meter." Designed at a sit-down with Tash, Grace, Cilla and all ten directors. Code: `crew/ledger/trust.py`. Rules: `crew/ledger/trust_rules.json`. Live table: `crew/ledger/trust.md`.*

## What it does, in one breath
Every agent has a **trust score (0 to 100)** and a **confidence band**. Every slip gets a **craziness score (0 to 10)**, which puts it in a **tier (T1 to T5)**. You can only place a slip in a tier your trust has unlocked. Wins raise trust, losses cut it, and losses on crazy bets cut it harder. Directors still sign every slip. The meter is the ceiling, not a licence.

## 1. The trust score: five parts
| Part | What it measures | Range | Why it's built this way |
|---|---|---|---|
| **Start** | Role at hire | Director 60, deputy 55, analyst 45 (Tank 45 until proven, Cody 35 while in mentoring) | Cap's hires get respect on day one. Nobody starts at "crazy". |
| **Results** | ROI of settled slips, shrunk toward 0 with a $3,000 "prior" | ±20 | One lucky night shouldn't make anyone trusted. Aaliyah's 4/4 is worth +5.8, not +20. Shrinkage is the standard fix for small samples. |
| **Edge** | Legs hit minus the legs they *said* they'd hit (their own est. %), shrunk by 30 legs | ±15 | This rewards being right *about your own numbers*, not just winning. A 4-leg slip at 60% each that hits 3 is fine. Claiming 90% and hitting 2 is not. |
| **Calibration** | Brier score vs the 0.25 coin-flip line | ±5 | Honest estimates are the foundation of pricing. Over-confident agents get found out here first. |
| **Discipline** | Lessons written (+1 each, max +3), chasing (-5 each: a stake 1.5x bigger placed after a loss is known), playbook breaches (-15 each), and a director's failed overrides (-2 each) | open | Process is the part an agent controls. Pro betting is a discipline business first. |

## 2. The confidence band ("how sure are we?")
Borrowed from the **Glicko rating system** used in chess. A rating comes with a *rating deviation* that shrinks as you play more ([Glicko, Wikipedia](https://en.wikipedia.org/wiki/Glicko_rating_system)).
- **band = 25 / √(1 + settled legs ÷ 10)**: 25 points with no sample, 11 after 40 legs, 8 after 90.
- **Proven trust = trust − band.** Tiers 1 and 2 go on trust. **Tiers 3 to 5 need proven trust.** This is Cap's "maybe we don't do 7-fight multis until he's proven" written as maths: you can't unlock the crazy stuff on one hot night, because your band is still wide.

## 3. The craziness score of a slip (0 to 10)
| Ingredient | Points | Why |
|---|---|---|
| Price | 1.5 × log₂(price) | Doubling the price is a constant step up in risk (@2 = 1.5, @4 = 3, @8 = 4.5, @16 = 6, @32 = 7.5) |
| Legs beyond 3 | +0.4 each | Every extra leg is another way to die |
| Coin-flip legs (est. under 50%) | +0.6 each | One weak leg sinks the whole multi. That's how Clingan's 8+ rebounds sank four slips on 6 Dec |
| Volatile-list player (e.g. Klay) | +1.0 | Cap's volatile list |
| Exotic market (first scorer, exact method, round) outside soccer, NHL and UFC | +0.5 | Soccer, NHL and UFC have free range (Cap) |
| Every leg at 75%+ | −0.5 | Bread-and-butter stacks are the den's style. Reward them |
**Tiers:** T1 under 2.5 (bread and butter) · T2 under 4 (solid SGM) · T3 under 5.5 (spicy) · T4 under 7 (crazy) · T5 7+ (moonshot).
**Unlocks:** T1 always · T2 at trust 40 · T3 at proven 55 · T4 at proven 70 · T5 at proven 85 **plus Tash's signature.** Max legs = 2 + trust ÷ 15.

## 4. Same-game multis and correlation
Bookmakers adjust SGM prices for correlated legs. A correlated 3-leg SGP can pay well under the multiplied odds ([Caesars SGP guide](https://www.caesars.com/sportsbook-and-casino/betting-guide/same-game-parlay)). So the meter scores the **price actually offered**, not the multiplied legs, and analysts must log the real SGM price once it's checked in the app. Cilla re-scores at settlement on the settled price.

## 5. Tilt guard: cooling off
3 losing slips in a row, **or** a 25%+ drawdown from your bankroll peak, drops your max tier by one for 48 hours, and Grace checks in. This exists to stop the chase before it starts.

## 6. Stakes and exposure: guidance, not caps
Cap's rule stands: **no stake limits.** But pro bettors size bets with **fractional Kelly**, because full Kelly assumes you know the true probabilities, and you never do. Researchers note the practical need for "additional risk-control methods" ([Uhrín et al., arXiv 2107.08827](https://ar5iv.labs.arxiv.org/html/2107.08827)). So the meter publishes **guidance** that Cilla flags and the director weighs:
- Suggested max stake per slip: **(2% + trust ÷ 20 %) of bankroll**, halved for each tier above T2.
- Suggested max in play per night: **(10% + trust ÷ 5 %) of bankroll.**

## 7. UFC specifics (Cap: method bets and full-card multis, "until he's proven")
Method bets need **proven 50**. Card multi size: **2 + proven ÷ 20 fights** (proven 20 = 3 fights, 60 = 5, 100 = 7). Tank's 7-fight dream needs a proven 100, earned on the cards.

## 8. Directors: power with a check
- **Every slip still goes past the director.** "Nah, that's a bit crazy, Tank" is always allowed, even within the meter.
- **Override:** once a week per analyst, a director can approve one tier above the meter, with a written reason in `hr/overrides.json`. If it loses, the director loses 2 trust. Directors' own slips are signed by Tash.
- **Room trust** (the room's average) sets the ceiling for **team bets**, which need the director *and* Tash.

## 9. Closing-line value: a planned add-on
CLV (beating the price the market closes at) is the industry's favourite skill signal, but it isn't proof of profit, because many positive-CLV bettors still lose to the margin ([Karl Whelan](https://www.karlwhelan.com/?p=2595)). We'll add it as a small extra part (±5) **once analysts log the closing Sportsbet price**. Until then it's left out rather than guessed.

## 10. How often bets actually hit (our own game logs)
From the den's player databases. **Caveat:** we track mostly top options, so these run higher than league-wide numbers. Rooms refine them at every main run.
| Sport | Leg | Hit rate |
|---|---|---|
| NFL | Main RB anytime TD | 80% (55 games) |
| NFL | RB 30+ / 50+ / 70+ rush yds | 98% / 85% / 58% |
| NFL | WR anytime TD | 46% |
| NFL | WR 30+ / 50+ / 70+ rec yds | 91% / 81% / 65% |
| NFL | TE 30+ / 50+ rec yds | 80% / 70% |
| NFL | QB 200+ / 250+ pass yds | 82% / 45% |
| NBA | Star (24+ ppg) 20+ / 25+ pts | 77% / 43% |
| NBA | Star 6+ ast | 86% |
| NBA | Big (9+ rpg) 8+ / 10+ reb | 90% / 76% |
| NBA | Non-star 20+ pts / 8+ reb | 59% / 44% |
**Lesson for the meter:** "star 25+ points" sounds safe and is a coin flip (43%), so it counts as a coin-flip leg. Cap's low rungs (RB 12+ rush, TE 30+ rec) are 80%+ legs, which is exactly why his style scores as bread and butter.
Other rooms' starting estimates are in `trust_rules.json` until their databases fill up.

## 11. Fairness built in
- Every agent can see their meter and *why* it moved (each part is shown on the board).
- **Appeals** go to Grace, who reviews the logs with the director within a day.
- **Off-season** rooms are frozen: no decay and no penalty for not betting.
- **Quarterly recalibration:** Cilla checks whether high-trust agents actually make more money. If not, the weights change, and Cap is told.
- It feeds the **quarterly performance reviews**, the **motivation list**, and (if the profit-first pay model is approved) **capital allocation**: bankroll target = $2,000 + $80 × trust.
