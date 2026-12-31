# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 34 of paper trading (data to 2026-12-29).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 34 | $31,635 | -1.14% | -7.5% | 4 |
| v0m | 34 | $31,706 | -0.92% | -7.3% | 4 |
| v7 | 34 | $33,261 | +3.94% | -7.1% | 2 |
| BENCH SPY | 34 | $31,498 | -1.47% | -9.2% | 0 |
| BENCH RSP | 34 | $31,581 | -1.21% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 251.0 | -0.7% |
| CRL | 2026-11-11 | 4 | 347.38 | 361.58 | +4.1% |
| BBY | 2026-11-11 | 19 | 102.07 | 95.12 | -6.8% |
| CDW | 2026-11-11 | 10 | 171.15 | 188.5 | +10.1% |
| CRWD | 2026-11-11 | 5 | 235.35 | 263.13 | +11.8% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1687.43 | -4.2% |
| RVTY | 2026-11-11 | 10 | 161.07 | 158.08 | -1.9% |
| DLTR | 2026-11-11 | 13 | 139.88 | 151.14 | +8.0% |
| A | 2026-11-11 | 14 | 178.99 | 185.13 | +3.4% |
| IQV | 2026-11-11 | 8 | 276.89 | 276.31 | -0.2% |
| TMO | 2026-11-11 | 3 | 719.19 | 729.65 | +1.5% |
| MPC | 2026-11-11 | 3 | 394.85 | 376.57 | -4.6% |
| CAH | 2026-11-11 | 9 | 275.45 | 282.1 | +2.4% |
| FDS | 2026-11-11 | 6 | 323.8 | 309.96 | -4.3% |
| SWK | 2026-11-17 | 1 | 109.95 | 101.56 | -7.6% |
| VEEV | 2026-11-20 | 7 | 259.25 | 277.2 | +6.9% |
| BDX | 2026-11-20 | 1 | 212.19 | 214.39 | +1.0% |
| REGN | 2026-11-24 | 1 | 950.0 | 1048.05 | +10.3% |
| PTC | 2026-12-17 | 9 | 196.67 | 197.19 | +0.3% |
| ACN | 2026-12-18 | 6 | 219.0 | 230.71 | +5.3% |

Closed trades: 4, longest losing streak 4.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 361.58 | +4.1% |
| BBY | 2026-11-11 | 19 | 102.07 | 95.12 | -6.8% |
| CDW | 2026-11-11 | 10 | 171.15 | 188.5 | +10.1% |
| CRWD | 2026-11-11 | 5 | 235.35 | 263.13 | +11.8% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1687.43 | -4.2% |
| RVTY | 2026-11-11 | 10 | 161.07 | 158.08 | -1.9% |
| DLTR | 2026-11-11 | 13 | 139.88 | 151.14 | +8.0% |
| A | 2026-11-11 | 14 | 178.99 | 185.13 | +3.4% |
| IQV | 2026-11-11 | 8 | 276.89 | 276.31 | -0.2% |
| TMO | 2026-11-11 | 3 | 719.19 | 729.65 | +1.5% |
| MPC | 2026-11-11 | 3 | 394.85 | 376.57 | -4.6% |
| CAH | 2026-11-11 | 9 | 275.45 | 282.1 | +2.4% |
| FDS | 2026-11-11 | 6 | 323.8 | 309.96 | -4.3% |
| NTAP | 2026-11-11 | 4 | 183.89 | 201.59 | +9.6% |
| SWK | 2026-11-11 | 1 | 115.17 | 101.56 | -11.8% |
| VEEV | 2026-11-20 | 7 | 259.25 | 277.2 | +6.9% |
| BDX | 2026-11-20 | 1 | 212.19 | 214.39 | +1.0% |
| REGN | 2026-11-24 | 1 | 950.0 | 1048.05 | +10.3% |
| PTC | 2026-12-17 | 9 | 196.67 | 197.19 | +0.3% |
| ACN | 2026-12-18 | 6 | 219.0 | 230.71 | +5.3% |

Closed trades: 4, longest losing streak 4.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 92.88 | -9.3% |
| NTAP | 2026-11-11 | 17 | 183.89 | 201.59 | +9.6% |
| REGN | 2026-11-11 | 3 | 904.07 | 1048.05 | +15.9% |
| EXPD | 2026-11-11 | 16 | 189.48 | 204.52 | +7.9% |
| MPC | 2026-11-11 | 8 | 394.85 | 376.57 | -4.6% |
| XEL | 2026-11-11 | 39 | 79.55 | 79.73 | +0.2% |
| FTV | 2026-11-11 | 46 | 67.72 | 64.97 | -4.1% |
| UDR | 2026-11-11 | 88 | 36.01 | 38.3 | +6.3% |
| APP | 2026-11-17 | 7 | 412.56 | 493.94 | +19.7% |
| CSCO | 2026-12-14 | 26 | 119.07 | 134.95 | +13.3% |

Closed trades: 2, longest losing streak 1.
