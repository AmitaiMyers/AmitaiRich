# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 28 of paper trading (data to 2026-12-18).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 28 | $31,002 | -3.12% | -7.5% | 4 |
| v0m | 28 | $31,089 | -2.85% | -7.3% | 4 |
| v7 | 28 | $32,479 | +1.50% | -7.1% | 2 |
| BENCH SPY | 28 | $31,022 | -2.96% | -9.2% | 0 |
| BENCH RSP | 28 | $31,127 | -2.63% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 240.76 | -4.8% |
| CRL | 2026-11-11 | 4 | 347.38 | 345.66 | -0.5% |
| BBY | 2026-11-11 | 19 | 102.07 | 95.92 | -6.0% |
| CDW | 2026-11-11 | 10 | 171.15 | 186.1 | +8.7% |
| CRWD | 2026-11-11 | 5 | 235.35 | 255.14 | +8.4% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1666.55 | -5.4% |
| RVTY | 2026-11-11 | 10 | 161.07 | 158.05 | -1.9% |
| DLTR | 2026-11-11 | 13 | 139.88 | 151.14 | +8.0% |
| A | 2026-11-11 | 14 | 178.99 | 184.58 | +3.1% |
| IQV | 2026-11-11 | 8 | 276.89 | 268.91 | -2.9% |
| TMO | 2026-11-11 | 3 | 719.19 | 712.39 | -0.9% |
| MPC | 2026-11-11 | 3 | 394.85 | 359.81 | -8.9% |
| CAH | 2026-11-11 | 9 | 275.45 | 268.2 | -2.6% |
| FDS | 2026-11-11 | 6 | 323.8 | 303.49 | -6.3% |
| SWK | 2026-11-17 | 1 | 109.95 | 99.47 | -9.5% |
| VEEV | 2026-11-20 | 7 | 259.25 | 270.53 | +4.4% |
| BDX | 2026-11-20 | 1 | 212.19 | 207.93 | -2.0% |
| REGN | 2026-11-24 | 1 | 950.0 | 1029.9 | +8.4% |
| PTC | 2026-12-17 | 9 | 196.67 | 195.9 | -0.4% |
| ACN | 2026-12-18 | 6 | 219.0 | 222.15 | +1.4% |

Closed trades: 4, longest losing streak 4.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 345.66 | -0.5% |
| BBY | 2026-11-11 | 19 | 102.07 | 95.92 | -6.0% |
| CDW | 2026-11-11 | 10 | 171.15 | 186.1 | +8.7% |
| CRWD | 2026-11-11 | 5 | 235.35 | 255.14 | +8.4% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1666.55 | -5.4% |
| RVTY | 2026-11-11 | 10 | 161.07 | 158.05 | -1.9% |
| DLTR | 2026-11-11 | 13 | 139.88 | 151.14 | +8.0% |
| A | 2026-11-11 | 14 | 178.99 | 184.58 | +3.1% |
| IQV | 2026-11-11 | 8 | 276.89 | 268.91 | -2.9% |
| TMO | 2026-11-11 | 3 | 719.19 | 712.39 | -0.9% |
| MPC | 2026-11-11 | 3 | 394.85 | 359.81 | -8.9% |
| CAH | 2026-11-11 | 9 | 275.45 | 268.2 | -2.6% |
| FDS | 2026-11-11 | 6 | 323.8 | 303.49 | -6.3% |
| NTAP | 2026-11-11 | 4 | 183.89 | 198.07 | +7.7% |
| SWK | 2026-11-11 | 1 | 115.17 | 99.47 | -13.6% |
| VEEV | 2026-11-20 | 7 | 259.25 | 270.53 | +4.4% |
| BDX | 2026-11-20 | 1 | 212.19 | 207.93 | -2.0% |
| REGN | 2026-11-24 | 1 | 950.0 | 1029.9 | +8.4% |
| PTC | 2026-12-17 | 9 | 196.67 | 195.9 | -0.4% |
| ACN | 2026-12-18 | 6 | 219.0 | 222.15 | +1.4% |

Closed trades: 4, longest losing streak 4.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 89.32 | -12.8% |
| NTAP | 2026-11-11 | 17 | 183.89 | 198.07 | +7.7% |
| REGN | 2026-11-11 | 3 | 904.07 | 1029.9 | +13.9% |
| EXPD | 2026-11-11 | 16 | 189.48 | 199.45 | +5.3% |
| MPC | 2026-11-11 | 8 | 394.85 | 359.81 | -8.9% |
| XEL | 2026-11-11 | 39 | 80.14 | 77.96 | -2.7% |
| FTV | 2026-11-11 | 46 | 67.72 | 64.46 | -4.8% |
| UDR | 2026-11-11 | 88 | 36.01 | 37.07 | +2.9% |
| APP | 2026-11-17 | 7 | 412.56 | 491.71 | +19.2% |
| CSCO | 2026-12-14 | 26 | 119.07 | 130.97 | +10.0% |

Closed trades: 2, longest losing streak 1.
