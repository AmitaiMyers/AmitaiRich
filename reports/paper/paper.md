# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 23 of paper trading (data to 2026-12-11).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 23 | $30,318 | -5.26% | -7.5% | 2 |
| v0m | 23 | $30,286 | -5.36% | -7.3% | 2 |
| v7 | 23 | $31,058 | -2.94% | -7.1% | 2 |
| BENCH SPY | 23 | $30,094 | -5.86% | -9.1% | 0 |
| BENCH RSP | 23 | $30,677 | -4.04% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 235.11 | -7.0% |
| CRL | 2026-11-11 | 4 | 347.38 | 326.71 | -6.0% |
| BBY | 2026-11-11 | 19 | 103.12 | 97.54 | -5.4% |
| CDW | 2026-11-11 | 10 | 171.15 | 167.82 | -1.9% |
| CRWD | 2026-11-11 | 5 | 235.35 | 231.4 | -1.7% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1669.49 | -5.2% |
| RVTY | 2026-11-11 | 10 | 161.07 | 147.57 | -8.4% |
| WDAY | 2026-11-11 | 10 | 190.49 | 163.99 | -13.9% |
| DLTR | 2026-11-11 | 13 | 139.88 | 147.88 | +5.7% |
| A | 2026-11-11 | 14 | 178.99 | 176.13 | -1.6% |
| IQV | 2026-11-11 | 8 | 276.89 | 255.74 | -7.6% |
| TMO | 2026-11-11 | 3 | 719.69 | 671.34 | -6.7% |
| MPC | 2026-11-11 | 3 | 394.85 | 347.71 | -11.9% |
| ACN | 2026-11-11 | 7 | 255.18 | 238.93 | -6.4% |
| CAH | 2026-11-11 | 9 | 275.45 | 267.29 | -3.0% |
| FDS | 2026-11-11 | 6 | 323.8 | 308.14 | -4.8% |
| SWK | 2026-11-17 | 1 | 109.95 | 101.71 | -7.5% |
| VEEV | 2026-11-20 | 7 | 259.25 | 264.62 | +2.1% |
| BDX | 2026-11-20 | 1 | 212.19 | 209.73 | -1.2% |
| REGN | 2026-11-24 | 1 | 950.0 | 1041.1 | +9.6% |

Closed trades: 2, longest losing streak 2.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 326.71 | -6.0% |
| BBY | 2026-11-11 | 19 | 103.12 | 97.54 | -5.4% |
| CDW | 2026-11-11 | 10 | 171.15 | 167.82 | -1.9% |
| CRWD | 2026-11-11 | 5 | 235.35 | 231.4 | -1.7% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1669.49 | -5.2% |
| RVTY | 2026-11-11 | 10 | 161.07 | 147.57 | -8.4% |
| WDAY | 2026-11-11 | 10 | 190.49 | 163.99 | -13.9% |
| DLTR | 2026-11-11 | 13 | 139.88 | 147.88 | +5.7% |
| A | 2026-11-11 | 14 | 178.99 | 176.13 | -1.6% |
| IQV | 2026-11-11 | 8 | 276.89 | 255.74 | -7.6% |
| TMO | 2026-11-11 | 3 | 719.69 | 671.34 | -6.7% |
| MPC | 2026-11-11 | 3 | 394.85 | 347.71 | -11.9% |
| ACN | 2026-11-11 | 7 | 255.18 | 238.93 | -6.4% |
| CAH | 2026-11-11 | 9 | 275.45 | 267.29 | -3.0% |
| FDS | 2026-11-11 | 6 | 323.8 | 308.14 | -4.8% |
| NTAP | 2026-11-11 | 4 | 183.89 | 164.13 | -10.7% |
| SWK | 2026-11-11 | 1 | 115.17 | 101.71 | -11.7% |
| VEEV | 2026-11-20 | 7 | 259.25 | 264.62 | +2.1% |
| BDX | 2026-11-20 | 1 | 212.19 | 209.73 | -1.2% |
| REGN | 2026-11-24 | 1 | 950.0 | 1041.1 | +9.6% |

Closed trades: 2, longest losing streak 2.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** BUY CSCO

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 88.72 | -13.4% |
| NTAP | 2026-11-11 | 17 | 183.89 | 164.13 | -10.7% |
| REGN | 2026-11-11 | 3 | 904.07 | 1041.1 | +15.2% |
| EXPD | 2026-11-11 | 16 | 189.48 | 201.22 | +6.2% |
| MPC | 2026-11-11 | 8 | 394.85 | 347.71 | -11.9% |
| XEL | 2026-11-11 | 39 | 80.14 | 75.51 | -5.8% |
| FTV | 2026-11-11 | 46 | 67.72 | 63.91 | -5.6% |
| UDR | 2026-11-11 | 87 | 36.16 | 36.53 | +1.0% |
| APP | 2026-11-17 | 7 | 412.56 | 448.53 | +8.7% |

Closed trades: 2, longest losing streak 1.
