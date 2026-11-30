---
name: Micro - game theory, oligopoly, collusion, cartels
description: Pingali deck slides 75-83; classroom grade prisoners' dilemma (alpha/beta), cigarette advertising ban, repeated games and discount factor, Sony vs Microsoft console pricing numbers, explicit vs tacit collusion, cement cartel conditions, modern collusion issues
type: reference
---
# Oligopoly and Game Theory (slides 75-83)

## Oligopoly traits (slide 78 drawing)
Very few firms; very strong entry (and exit) barriers; strategy matters. Robert Axelrod: tit-for-tat.

## The classroom grade game (76-77)
Each student picks alpha (compete hard) or beta (cooperate/relax). Payoff = own grade, A=4, B=3, C=2, D=1.
| You \ Rival | alpha | beta |
|---|---|---|
| alpha | C, C (2,2) | A, D (4,1) |
| beta | D, A (1,4) | B, B (3,3) |
- alpha is dominant for each; (alpha, alpha) is the Nash equilibrium; (beta, beta) is the social optimum. Classic **prisoners' dilemma**: private benefit vs social optimum.
- Class poll: **70% chose alpha, 30% beta.**

## Cigarette advertising ban (77)
Marlboro vs Benson: both advertise -> 50% share each minus ad cost c; one advertises -> 90% - c vs 10%; neither -> 50%/50% with no cost. Advertising is the dominant strategy but both are worse off. A government ban **enforces the cooperative outcome**, so the companies agreed to it.

## Repeated game (78)
Infinite repetition, discount factor 0 < delta < 1.
- Cooperate forever: 3 + 3delta + 3delta^2 + ... = 3/(1-delta).
- Deviate once, then punished to (2,2): 4 + 2delta/(1-delta).
- Cooperate iff 3/(1-delta) >= 4 + 2delta/(1-delta) -> **delta >= 1/2**.
- Notes: "When future is bright, it makes sense to cooperate, not because you are selfless, but because you are selfish. When future is bright, selflessness is the ultimate selfish policy."
- **Competitive strategy is a choice between short-term survival (alpha) and long-term growth (beta).** Can occur as explicit or tacit cartels.

## Sony PlayStation vs Microsoft Xbox (74, 80-81)
Using exhibit data: overheads = fixed cost; materials, labour, distribution = variable costs. Gross-margin payoffs (Sony, Microsoft):
| Sony \ MSFT | 399 | 299 |
|---|---|---|
| 399 | 1033, 960 | 767, 1013 |
| 299 | 1187, 527 | 979, 920 (end point) |
- 299 is dominant for both; Nash at (299, 299) = (979, 920).
- Repeated game: Sony cooperates at 399 iff 1033/(1-delta) >= 1187 + 979delta/(1-delta) -> delta >= 154/208 ~ 0.74. Microsoft iff 960/(1-delta) >= 1013 + 920delta/(1-delta) -> delta >= 53/93 ~ 0.57. (Computed from slide numbers; Sony has more temptation, so it needs more patience.)
- Slogan: **"GROSS MARGIN IS YOUR GUIDE"** (decisions are about contribution, not accounting profit with overheads).

## When cartels succeed (82, cement cartel, price parallelism)
1. Rosy future (high delta)
2. Free flow of information (detect cheating)
3. Entry barriers
4. Ability to punish
5. Low deviation temptation (small one-time gain)
Not easy: each condition is fragile.

## Further collusion issues (83)
- Tacit collusion vs simply high prices (hard to prove).
- Why labour unions are allowed (production houses vs multiplexes).
- Algorithmic collusion; **price-matching guarantees** as collusion devices (they remove gain from undercutting).
- Bid-rigging in government contracts (coal auctions arbitrage); over-time collusion on government procurement portals.
- Private equity common ownership; conglomerates, Keiretsu, Chaebol.

## Interpretation
- The deck's game theory reduces to one inequality: cooperation holds iff long-run value of cooperation beats short-run deviation gain plus punishment path. Everything that raises delta or detection, or lowers deviation gain, sustains high prices.
- Competition-policy reading: things that look pro-consumer (price-match guarantees, transparent price portals) can facilitate collusion.
- Strategy reading: in oligopoly, pricing is never a unilateral decision; model rival response and horizon.
