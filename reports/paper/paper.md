# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 14 of paper trading (data to 2026-11-30).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 14 | $31,119 | -2.75% | -7.2% | 2 |
| v0m | 14 | $31,147 | -2.66% | -6.7% | 2 |
| v7 | 14 | $31,367 | -1.98% | -7.1% | 1 |
| BENCH SPY | 14 | $31,255 | -2.23% | -9.1% | 0 |
| BENCH RSP | 14 | $31,510 | -1.43% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** BUY ALLE

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 243.8 | -3.6% |
| CRL | 2026-11-11 | 4 | 347.38 | 346.64 | -0.2% |
| BBY | 2026-11-11 | 19 | 103.12 | 102.75 | -0.4% |
| CDW | 2026-11-11 | 10 | 171.15 | 170.07 | -0.6% |
| CRWD | 2026-11-11 | 5 | 235.35 | 235.24 | -0.0% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1703.42 | -3.3% |
| RVTY | 2026-11-11 | 10 | 161.07 | 153.86 | -4.5% |
| WDAY | 2026-11-11 | 10 | 190.49 | 177.6 | -6.8% |
| DLTR | 2026-11-11 | 13 | 139.88 | 147.31 | +5.3% |
| A | 2026-11-11 | 14 | 178.99 | 181.25 | +1.3% |
| IQV | 2026-11-11 | 8 | 276.89 | 254.69 | -8.0% |
| TMO | 2026-11-11 | 3 | 719.69 | 687.9 | -4.4% |
| MPC | 2026-11-11 | 3 | 394.85 | 371.64 | -5.9% |
| ACN | 2026-11-11 | 7 | 255.18 | 238.35 | -6.6% |
| TECH | 2026-11-11 | 62 | 72.75 | 72.88 | +0.2% |
| VEEV | 2026-11-20 | 7 | 259.25 | 264.85 | +2.2% |
| BDX | 2026-11-20 | 1 | 213.26 | 216.79 | +1.7% |
| SWK | 2026-11-20 | 1 | 107.82 | 110.13 | +2.1% |
| REGN | 2026-11-23 | 1 | 923.18 | 969.6 | +5.0% |

Closed trades: 2, longest losing streak 2.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** BUY ALLE, BUY MCK

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 346.64 | -0.2% |
| BBY | 2026-11-11 | 19 | 103.12 | 102.75 | -0.4% |
| CDW | 2026-11-11 | 10 | 171.15 | 170.07 | -0.6% |
| CRWD | 2026-11-11 | 5 | 235.35 | 235.24 | -0.0% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1703.42 | -3.3% |
| RVTY | 2026-11-11 | 10 | 161.07 | 153.86 | -4.5% |
| WDAY | 2026-11-11 | 10 | 190.49 | 177.6 | -6.8% |
| DLTR | 2026-11-11 | 13 | 139.88 | 147.31 | +5.3% |
| A | 2026-11-11 | 14 | 178.99 | 181.25 | +1.3% |
| IQV | 2026-11-11 | 8 | 276.89 | 254.69 | -8.0% |
| TMO | 2026-11-11 | 3 | 719.69 | 687.9 | -4.4% |
| MPC | 2026-11-11 | 3 | 394.85 | 371.64 | -5.9% |
| ACN | 2026-11-11 | 7 | 255.18 | 238.35 | -6.6% |
| TECH | 2026-11-11 | 72 | 72.75 | 72.88 | +0.2% |
| VEEV | 2026-11-20 | 7 | 259.25 | 264.85 | +2.2% |
| BDX | 2026-11-20 | 1 | 213.26 | 216.79 | +1.7% |
| SWK | 2026-11-20 | 1 | 107.82 | 110.13 | +2.1% |
| REGN | 2026-11-23 | 1 | 923.18 | 969.6 | +5.0% |

Closed trades: 2, longest losing streak 2.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 100.86 | -1.5% |
| REGN | 2026-11-11 | 3 | 904.07 | 969.6 | +7.2% |
| EXPD | 2026-11-11 | 16 | 190.25 | 199.15 | +4.7% |
| MPC | 2026-11-11 | 8 | 394.85 | 371.64 | -5.9% |
| XEL | 2026-11-11 | 39 | 80.14 | 80.78 | +0.8% |
| FTV | 2026-11-11 | 47 | 67.72 | 66.64 | -1.6% |
| NTAP | 2026-11-11 | 17 | 183.89 | 169.2 | -8.0% |
| UDR | 2026-11-11 | 87 | 36.16 | 36.23 | +0.2% |
| VEEV | 2026-11-11 | 10 | 309.93 | 264.85 | -14.5% |
| APP | 2026-11-17 | 7 | 412.56 | 408.9 | -0.9% |

Closed trades: 1, longest losing streak 0.
