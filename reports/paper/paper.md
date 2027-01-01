# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 35 of paper trading (data to 2026-12-30).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 35 | $31,592 | -1.28% | -7.5% | 4 |
| v0m | 35 | $31,654 | -1.08% | -7.3% | 4 |
| v7 | 35 | $33,216 | +3.80% | -7.1% | 2 |
| BENCH SPY | 35 | $31,218 | -2.35% | -9.2% | 0 |
| BENCH RSP | 35 | $31,291 | -2.12% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 259.88 | +2.8% |
| CRL | 2026-11-11 | 4 | 347.38 | 360.53 | +3.8% |
| BBY | 2026-11-11 | 19 | 102.07 | 94.11 | -7.8% |
| CDW | 2026-11-11 | 10 | 171.15 | 189.61 | +10.8% |
| CRWD | 2026-11-11 | 5 | 235.35 | 272.1 | +15.6% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1672.94 | -5.0% |
| RVTY | 2026-11-11 | 10 | 161.07 | 156.12 | -3.1% |
| DLTR | 2026-11-11 | 13 | 139.88 | 149.38 | +6.8% |
| A | 2026-11-11 | 14 | 178.99 | 183.71 | +2.6% |
| IQV | 2026-11-11 | 8 | 276.89 | 274.02 | -1.0% |
| TMO | 2026-11-11 | 3 | 719.19 | 724.79 | +0.8% |
| MPC | 2026-11-11 | 3 | 394.85 | 376.13 | -4.7% |
| CAH | 2026-11-11 | 9 | 275.45 | 282.94 | +2.7% |
| FDS | 2026-11-11 | 6 | 323.8 | 310.84 | -4.0% |
| SWK | 2026-11-17 | 1 | 109.95 | 99.36 | -9.6% |
| VEEV | 2026-11-20 | 7 | 259.25 | 277.95 | +7.2% |
| BDX | 2026-11-20 | 1 | 212.19 | 213.74 | +0.7% |
| REGN | 2026-11-24 | 1 | 950.0 | 1038.25 | +9.3% |
| PTC | 2026-12-17 | 9 | 196.67 | 197.14 | +0.2% |
| ACN | 2026-12-18 | 6 | 219.0 | 231.25 | +5.6% |

Closed trades: 4, longest losing streak 4.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 360.53 | +3.8% |
| BBY | 2026-11-11 | 19 | 102.07 | 94.11 | -7.8% |
| CDW | 2026-11-11 | 10 | 171.15 | 189.61 | +10.8% |
| CRWD | 2026-11-11 | 5 | 235.35 | 272.1 | +15.6% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1672.94 | -5.0% |
| RVTY | 2026-11-11 | 10 | 161.07 | 156.12 | -3.1% |
| DLTR | 2026-11-11 | 13 | 139.88 | 149.38 | +6.8% |
| A | 2026-11-11 | 14 | 178.99 | 183.71 | +2.6% |
| IQV | 2026-11-11 | 8 | 276.89 | 274.02 | -1.0% |
| TMO | 2026-11-11 | 3 | 719.19 | 724.79 | +0.8% |
| MPC | 2026-11-11 | 3 | 394.85 | 376.13 | -4.7% |
| CAH | 2026-11-11 | 9 | 275.45 | 282.94 | +2.7% |
| FDS | 2026-11-11 | 6 | 323.8 | 310.84 | -4.0% |
| NTAP | 2026-11-11 | 4 | 183.89 | 206.05 | +12.1% |
| SWK | 2026-11-11 | 1 | 115.17 | 99.36 | -13.7% |
| VEEV | 2026-11-20 | 7 | 259.25 | 277.95 | +7.2% |
| BDX | 2026-11-20 | 1 | 212.19 | 213.74 | +0.7% |
| REGN | 2026-11-24 | 1 | 950.0 | 1038.25 | +9.3% |
| PTC | 2026-12-17 | 9 | 196.67 | 197.14 | +0.2% |
| ACN | 2026-12-18 | 6 | 219.0 | 231.25 | +5.6% |

Closed trades: 4, longest losing streak 4.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 92.15 | -10.0% |
| NTAP | 2026-11-11 | 17 | 183.89 | 206.05 | +12.1% |
| REGN | 2026-11-11 | 3 | 904.07 | 1038.25 | +14.8% |
| EXPD | 2026-11-11 | 16 | 189.48 | 203.85 | +7.6% |
| MPC | 2026-11-11 | 8 | 394.85 | 376.13 | -4.7% |
| XEL | 2026-11-11 | 39 | 79.55 | 78.84 | -0.9% |
| FTV | 2026-11-11 | 46 | 67.72 | 64.19 | -5.2% |
| UDR | 2026-11-11 | 88 | 36.01 | 37.66 | +4.6% |
| APP | 2026-11-17 | 7 | 412.56 | 495.14 | +20.0% |
| CSCO | 2026-12-14 | 26 | 119.07 | 137.38 | +15.4% |

Closed trades: 2, longest losing streak 1.
