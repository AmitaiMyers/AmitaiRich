# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 15 of paper trading (data to 2026-12-01).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 15 | $30,886 | -3.48% | -7.2% | 2 |
| v0m | 15 | $30,931 | -3.34% | -6.7% | 2 |
| v7 | 15 | $31,921 | -0.25% | -7.1% | 1 |
| BENCH SPY | 15 | $31,512 | -1.43% | -9.1% | 0 |
| BENCH RSP | 15 | $31,638 | -1.03% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** BUY ALLE

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 238.53 | -5.6% |
| CRL | 2026-11-11 | 4 | 347.38 | 344.8 | -0.7% |
| BBY | 2026-11-11 | 19 | 103.12 | 103.59 | +0.5% |
| CDW | 2026-11-11 | 10 | 171.15 | 172.85 | +1.0% |
| CRWD | 2026-11-11 | 5 | 235.35 | 232.97 | -1.0% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1686.39 | -4.3% |
| RVTY | 2026-11-11 | 10 | 161.07 | 152.0 | -5.6% |
| WDAY | 2026-11-11 | 10 | 190.49 | 173.2 | -9.1% |
| DLTR | 2026-11-11 | 13 | 139.88 | 142.59 | +1.9% |
| A | 2026-11-11 | 14 | 178.99 | 179.81 | +0.5% |
| IQV | 2026-11-11 | 8 | 276.89 | 252.39 | -8.8% |
| TMO | 2026-11-11 | 3 | 719.69 | 676.96 | -5.9% |
| MPC | 2026-11-11 | 3 | 394.85 | 379.86 | -3.8% |
| ACN | 2026-11-11 | 7 | 255.18 | 227.66 | -10.8% |
| TECH | 2026-11-11 | 62 | 72.75 | 72.99 | +0.3% |
| VEEV | 2026-11-20 | 7 | 259.25 | 265.71 | +2.5% |
| BDX | 2026-11-20 | 1 | 213.26 | 213.43 | +0.1% |
| SWK | 2026-11-20 | 1 | 107.0 | 111.54 | +4.2% |
| REGN | 2026-11-23 | 1 | 923.18 | 977.83 | +5.9% |

Closed trades: 2, longest losing streak 2.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** BUY ALLE, BUY LH

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 344.8 | -0.7% |
| BBY | 2026-11-11 | 19 | 103.12 | 103.59 | +0.5% |
| CDW | 2026-11-11 | 10 | 171.15 | 172.85 | +1.0% |
| CRWD | 2026-11-11 | 5 | 235.35 | 232.97 | -1.0% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1686.39 | -4.3% |
| RVTY | 2026-11-11 | 10 | 161.07 | 152.0 | -5.6% |
| WDAY | 2026-11-11 | 10 | 190.49 | 173.2 | -9.1% |
| DLTR | 2026-11-11 | 13 | 139.88 | 142.59 | +1.9% |
| A | 2026-11-11 | 14 | 178.99 | 179.81 | +0.5% |
| IQV | 2026-11-11 | 8 | 276.89 | 252.39 | -8.8% |
| TMO | 2026-11-11 | 3 | 719.69 | 676.96 | -5.9% |
| MPC | 2026-11-11 | 3 | 394.85 | 379.86 | -3.8% |
| ACN | 2026-11-11 | 7 | 255.18 | 227.66 | -10.8% |
| TECH | 2026-11-11 | 72 | 72.75 | 72.99 | +0.3% |
| VEEV | 2026-11-20 | 7 | 259.25 | 265.71 | +2.5% |
| BDX | 2026-11-20 | 1 | 213.26 | 213.43 | +0.1% |
| SWK | 2026-11-20 | 1 | 107.0 | 111.54 | +4.2% |
| REGN | 2026-11-23 | 1 | 923.18 | 977.83 | +5.9% |

Closed trades: 2, longest losing streak 2.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 100.92 | -1.5% |
| REGN | 2026-11-11 | 3 | 904.07 | 977.83 | +8.2% |
| EXPD | 2026-11-11 | 16 | 189.48 | 203.45 | +7.4% |
| MPC | 2026-11-11 | 8 | 394.85 | 379.86 | -3.8% |
| XEL | 2026-11-11 | 39 | 80.14 | 81.12 | +1.2% |
| FTV | 2026-11-11 | 47 | 67.72 | 67.63 | -0.1% |
| NTAP | 2026-11-11 | 17 | 183.89 | 179.74 | -2.3% |
| UDR | 2026-11-11 | 87 | 36.16 | 36.24 | +0.2% |
| VEEV | 2026-11-11 | 10 | 309.93 | 265.71 | -14.3% |
| APP | 2026-11-17 | 7 | 412.56 | 427.82 | +3.7% |

Closed trades: 1, longest losing streak 0.
