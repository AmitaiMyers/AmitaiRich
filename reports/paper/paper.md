# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 17 of paper trading (data to 2026-12-03).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 17 | $31,604 | -1.24% | -7.5% | 2 |
| v0m | 17 | $31,556 | -1.39% | -7.3% | 2 |
| v7 | 17 | $31,878 | -0.38% | -7.1% | 1 |
| BENCH SPY | 17 | $31,517 | -1.41% | -9.1% | 0 |
| BENCH RSP | 17 | $31,833 | -0.42% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** BUY PANW

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 245.96 | -2.7% |
| CRL | 2026-11-11 | 4 | 347.38 | 359.54 | +3.5% |
| BBY | 2026-11-11 | 19 | 103.12 | 104.43 | +1.3% |
| CDW | 2026-11-11 | 10 | 171.15 | 181.21 | +5.9% |
| CRWD | 2026-11-11 | 5 | 235.35 | 271.62 | +15.4% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1697.7 | -3.6% |
| RVTY | 2026-11-11 | 10 | 161.07 | 155.86 | -3.2% |
| WDAY | 2026-11-11 | 10 | 190.49 | 170.55 | -10.5% |
| DLTR | 2026-11-11 | 13 | 139.88 | 148.4 | +6.1% |
| A | 2026-11-11 | 14 | 178.99 | 181.73 | +1.5% |
| IQV | 2026-11-11 | 8 | 276.89 | 260.73 | -5.8% |
| TMO | 2026-11-11 | 3 | 719.69 | 694.51 | -3.5% |
| MPC | 2026-11-11 | 3 | 394.85 | 375.78 | -4.8% |
| ACN | 2026-11-11 | 7 | 255.18 | 249.7 | -2.1% |
| CAH | 2026-11-11 | 9 | 275.45 | 268.23 | -2.6% |
| FDS | 2026-11-11 | 6 | 323.8 | 324.19 | +0.1% |
| VEEV | 2026-11-20 | 7 | 259.25 | 267.48 | +3.2% |
| BDX | 2026-11-20 | 2 | 213.26 | 215.12 | +0.9% |
| REGN | 2026-11-23 | 1 | 923.18 | 1001.37 | +8.5% |

Closed trades: 2, longest losing streak 2.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 359.54 | +3.5% |
| BBY | 2026-11-11 | 19 | 103.12 | 104.43 | +1.3% |
| CDW | 2026-11-11 | 10 | 171.15 | 181.21 | +5.9% |
| CRWD | 2026-11-11 | 5 | 235.35 | 271.62 | +15.4% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1697.7 | -3.6% |
| RVTY | 2026-11-11 | 10 | 161.07 | 155.86 | -3.2% |
| WDAY | 2026-11-11 | 10 | 190.49 | 170.55 | -10.5% |
| DLTR | 2026-11-11 | 13 | 139.88 | 148.4 | +6.1% |
| A | 2026-11-11 | 14 | 178.99 | 181.73 | +1.5% |
| IQV | 2026-11-11 | 8 | 276.89 | 260.73 | -5.8% |
| TMO | 2026-11-11 | 3 | 719.69 | 694.51 | -3.5% |
| MPC | 2026-11-11 | 3 | 394.85 | 375.78 | -4.8% |
| ACN | 2026-11-11 | 7 | 255.18 | 249.7 | -2.1% |
| CAH | 2026-11-11 | 9 | 275.45 | 268.23 | -2.6% |
| FDS | 2026-11-11 | 6 | 323.8 | 324.19 | +0.1% |
| NTAP | 2026-11-11 | 4 | 183.89 | 175.19 | -4.7% |
| SWK | 2026-11-11 | 1 | 115.17 | 109.36 | -5.0% |
| VEEV | 2026-11-20 | 7 | 259.25 | 267.48 | +3.2% |
| BDX | 2026-11-20 | 1 | 213.26 | 215.12 | +0.9% |
| REGN | 2026-11-24 | 1 | 950.0 | 1001.37 | +5.4% |

Closed trades: 2, longest losing streak 2.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 99.48 | -2.9% |
| REGN | 2026-11-11 | 3 | 904.07 | 1001.37 | +10.8% |
| EXPD | 2026-11-11 | 16 | 189.48 | 207.94 | +9.7% |
| MPC | 2026-11-11 | 8 | 394.85 | 375.78 | -4.8% |
| XEL | 2026-11-11 | 39 | 80.14 | 82.41 | +2.8% |
| FTV | 2026-11-11 | 47 | 67.72 | 68.0 | +0.4% |
| NTAP | 2026-11-11 | 17 | 183.89 | 175.19 | -4.7% |
| UDR | 2026-11-11 | 87 | 36.16 | 37.07 | +2.5% |
| VEEV | 2026-11-11 | 10 | 309.93 | 267.48 | -13.7% |
| APP | 2026-11-17 | 7 | 412.56 | 400.83 | -2.8% |

Closed trades: 1, longest losing streak 0.
