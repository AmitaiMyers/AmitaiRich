# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 36 of paper trading (data to 2026-12-31).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 36 | $31,425 | -1.80% | -7.5% | 4 |
| v0m | 36 | $31,487 | -1.60% | -7.3% | 4 |
| v7 | 36 | $32,954 | +2.98% | -7.1% | 2 |
| BENCH SPY | 36 | $30,958 | -3.16% | -9.2% | 0 |
| BENCH RSP | 36 | $30,992 | -3.05% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 255.01 | +0.9% |
| CRL | 2026-11-11 | 4 | 347.38 | 358.59 | +3.2% |
| BBY | 2026-11-11 | 19 | 102.07 | 93.44 | -8.5% |
| CDW | 2026-11-11 | 10 | 171.15 | 186.96 | +9.2% |
| CRWD | 2026-11-11 | 5 | 235.35 | 269.57 | +14.5% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1660.33 | -5.8% |
| RVTY | 2026-11-11 | 10 | 161.07 | 156.31 | -3.0% |
| DLTR | 2026-11-11 | 13 | 139.88 | 147.44 | +5.4% |
| A | 2026-11-11 | 14 | 178.99 | 182.35 | +1.9% |
| IQV | 2026-11-11 | 8 | 276.89 | 272.96 | -1.4% |
| TMO | 2026-11-11 | 3 | 719.19 | 720.36 | +0.2% |
| MPC | 2026-11-11 | 3 | 394.85 | 379.12 | -4.0% |
| CAH | 2026-11-11 | 9 | 275.45 | 280.96 | +2.0% |
| FDS | 2026-11-11 | 6 | 323.8 | 310.12 | -4.2% |
| SWK | 2026-11-17 | 1 | 109.95 | 96.9 | -11.9% |
| VEEV | 2026-11-20 | 7 | 259.25 | 277.59 | +7.1% |
| BDX | 2026-11-20 | 1 | 212.19 | 211.2 | -0.5% |
| REGN | 2026-11-24 | 1 | 950.0 | 1026.73 | +8.1% |
| PTC | 2026-12-17 | 9 | 196.67 | 197.14 | +0.2% |
| ACN | 2026-12-18 | 6 | 219.0 | 234.04 | +6.9% |

Closed trades: 4, longest losing streak 4.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 358.59 | +3.2% |
| BBY | 2026-11-11 | 19 | 102.07 | 93.44 | -8.5% |
| CDW | 2026-11-11 | 10 | 171.15 | 186.96 | +9.2% |
| CRWD | 2026-11-11 | 5 | 235.35 | 269.57 | +14.5% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1660.33 | -5.8% |
| RVTY | 2026-11-11 | 10 | 161.07 | 156.31 | -3.0% |
| DLTR | 2026-11-11 | 13 | 139.88 | 147.44 | +5.4% |
| A | 2026-11-11 | 14 | 178.99 | 182.35 | +1.9% |
| IQV | 2026-11-11 | 8 | 276.89 | 272.96 | -1.4% |
| TMO | 2026-11-11 | 3 | 719.19 | 720.36 | +0.2% |
| MPC | 2026-11-11 | 3 | 394.85 | 379.12 | -4.0% |
| CAH | 2026-11-11 | 9 | 275.45 | 280.96 | +2.0% |
| FDS | 2026-11-11 | 6 | 323.8 | 310.12 | -4.2% |
| NTAP | 2026-11-11 | 4 | 183.89 | 202.35 | +10.0% |
| SWK | 2026-11-11 | 1 | 115.17 | 96.9 | -15.9% |
| VEEV | 2026-11-20 | 7 | 259.25 | 277.59 | +7.1% |
| BDX | 2026-11-20 | 1 | 212.19 | 211.2 | -0.5% |
| REGN | 2026-11-24 | 1 | 950.0 | 1026.73 | +8.1% |
| PTC | 2026-12-17 | 9 | 196.67 | 197.14 | +0.2% |
| ACN | 2026-12-18 | 6 | 219.0 | 234.04 | +6.9% |

Closed trades: 4, longest losing streak 4.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 91.92 | -10.3% |
| NTAP | 2026-11-11 | 17 | 183.89 | 202.35 | +10.0% |
| REGN | 2026-11-11 | 3 | 904.07 | 1026.73 | +13.6% |
| EXPD | 2026-11-11 | 16 | 189.48 | 203.53 | +7.4% |
| MPC | 2026-11-11 | 8 | 394.85 | 379.12 | -4.0% |
| XEL | 2026-11-11 | 39 | 79.55 | 78.56 | -1.2% |
| FTV | 2026-11-11 | 46 | 67.72 | 63.3 | -6.5% |
| UDR | 2026-11-11 | 88 | 36.01 | 37.31 | +3.6% |
| APP | 2026-11-17 | 7 | 412.56 | 493.24 | +19.6% |
| CSCO | 2026-12-14 | 26 | 119.07 | 134.31 | +12.8% |

Closed trades: 2, longest losing streak 1.
