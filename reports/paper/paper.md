# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 33 of paper trading (data to 2026-12-28).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 33 | $31,514 | -1.52% | -7.5% | 4 |
| v0m | 33 | $31,630 | -1.16% | -7.3% | 4 |
| v7 | 33 | $33,109 | +3.46% | -7.1% | 2 |
| BENCH SPY | 33 | $31,595 | -1.17% | -9.2% | 0 |
| BENCH RSP | 33 | $31,630 | -1.06% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 234.82 | -7.1% |
| CRL | 2026-11-11 | 4 | 347.38 | 361.4 | +4.0% |
| BBY | 2026-11-11 | 19 | 102.07 | 94.98 | -6.9% |
| CDW | 2026-11-11 | 10 | 171.15 | 188.68 | +10.2% |
| CRWD | 2026-11-11 | 5 | 235.35 | 259.28 | +10.2% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1686.86 | -4.3% |
| RVTY | 2026-11-11 | 10 | 161.07 | 158.08 | -1.9% |
| DLTR | 2026-11-11 | 13 | 139.88 | 153.58 | +9.8% |
| A | 2026-11-11 | 14 | 178.99 | 184.84 | +3.3% |
| IQV | 2026-11-11 | 8 | 276.89 | 275.4 | -0.5% |
| TMO | 2026-11-11 | 3 | 719.19 | 727.25 | +1.1% |
| MPC | 2026-11-11 | 3 | 394.85 | 365.38 | -7.5% |
| CAH | 2026-11-11 | 9 | 275.45 | 279.77 | +1.6% |
| FDS | 2026-11-11 | 6 | 323.8 | 312.78 | -3.4% |
| SWK | 2026-11-17 | 1 | 109.95 | 102.49 | -6.8% |
| VEEV | 2026-11-20 | 7 | 259.25 | 277.66 | +7.1% |
| BDX | 2026-11-20 | 1 | 212.19 | 213.05 | +0.4% |
| REGN | 2026-11-24 | 1 | 950.0 | 1040.0 | +9.5% |
| PTC | 2026-12-17 | 9 | 196.67 | 196.95 | +0.1% |
| ACN | 2026-12-18 | 6 | 219.0 | 227.42 | +3.8% |

Closed trades: 4, longest losing streak 4.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 361.4 | +4.0% |
| BBY | 2026-11-11 | 19 | 102.07 | 94.98 | -6.9% |
| CDW | 2026-11-11 | 10 | 171.15 | 188.68 | +10.2% |
| CRWD | 2026-11-11 | 5 | 235.35 | 259.28 | +10.2% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1686.86 | -4.3% |
| RVTY | 2026-11-11 | 10 | 161.07 | 158.08 | -1.9% |
| DLTR | 2026-11-11 | 13 | 139.88 | 153.58 | +9.8% |
| A | 2026-11-11 | 14 | 178.99 | 184.84 | +3.3% |
| IQV | 2026-11-11 | 8 | 276.89 | 275.4 | -0.5% |
| TMO | 2026-11-11 | 3 | 719.19 | 727.25 | +1.1% |
| MPC | 2026-11-11 | 3 | 394.85 | 365.38 | -7.5% |
| CAH | 2026-11-11 | 9 | 275.45 | 279.77 | +1.6% |
| FDS | 2026-11-11 | 6 | 323.8 | 312.78 | -3.4% |
| NTAP | 2026-11-11 | 4 | 183.89 | 200.73 | +9.2% |
| SWK | 2026-11-11 | 1 | 115.17 | 102.49 | -11.0% |
| VEEV | 2026-11-20 | 7 | 259.25 | 277.66 | +7.1% |
| BDX | 2026-11-20 | 1 | 212.19 | 213.05 | +0.4% |
| REGN | 2026-11-24 | 1 | 950.0 | 1040.0 | +9.5% |
| PTC | 2026-12-17 | 9 | 196.67 | 196.95 | +0.1% |
| ACN | 2026-12-18 | 6 | 219.0 | 227.42 | +3.8% |

Closed trades: 4, longest losing streak 4.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 92.76 | -9.4% |
| NTAP | 2026-11-11 | 17 | 183.89 | 200.73 | +9.2% |
| REGN | 2026-11-11 | 3 | 904.07 | 1040.0 | +15.0% |
| EXPD | 2026-11-11 | 16 | 189.48 | 203.71 | +7.5% |
| MPC | 2026-11-11 | 8 | 394.85 | 365.38 | -7.5% |
| XEL | 2026-11-11 | 39 | 79.55 | 79.64 | +0.1% |
| FTV | 2026-11-11 | 46 | 67.72 | 65.04 | -4.0% |
| UDR | 2026-11-11 | 88 | 36.01 | 38.62 | +7.2% |
| APP | 2026-11-17 | 7 | 412.56 | 499.06 | +21.0% |
| CSCO | 2026-12-14 | 26 | 119.07 | 132.2 | +11.0% |

Closed trades: 2, longest losing streak 1.
