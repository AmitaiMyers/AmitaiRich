# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 32 of paper trading (data to 2026-12-24).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 32 | $31,413 | -1.83% | -7.5% | 4 |
| v0m | 32 | $31,503 | -1.55% | -7.3% | 4 |
| v7 | 32 | $33,286 | +4.02% | -7.1% | 2 |
| BENCH SPY | 32 | $31,664 | -0.95% | -9.2% | 0 |
| BENCH RSP | 32 | $31,649 | -1.00% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 250.86 | -0.8% |
| CRL | 2026-11-11 | 4 | 347.38 | 360.28 | +3.7% |
| BBY | 2026-11-11 | 19 | 102.07 | 92.65 | -9.2% |
| CDW | 2026-11-11 | 10 | 171.15 | 188.06 | +9.9% |
| CRWD | 2026-11-11 | 5 | 235.35 | 259.64 | +10.3% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1692.52 | -3.9% |
| RVTY | 2026-11-11 | 10 | 161.07 | 158.55 | -1.6% |
| DLTR | 2026-11-11 | 13 | 139.88 | 147.31 | +5.3% |
| A | 2026-11-11 | 14 | 178.99 | 185.35 | +3.6% |
| IQV | 2026-11-11 | 8 | 276.89 | 276.67 | -0.1% |
| TMO | 2026-11-11 | 3 | 719.19 | 728.27 | +1.3% |
| MPC | 2026-11-11 | 3 | 394.85 | 366.14 | -7.3% |
| CAH | 2026-11-11 | 9 | 275.45 | 278.85 | +1.2% |
| FDS | 2026-11-11 | 6 | 323.8 | 310.44 | -4.1% |
| SWK | 2026-11-17 | 1 | 109.95 | 102.17 | -7.1% |
| VEEV | 2026-11-20 | 7 | 259.25 | 274.38 | +5.8% |
| BDX | 2026-11-20 | 1 | 212.19 | 212.41 | +0.1% |
| REGN | 2026-11-24 | 1 | 950.0 | 1049.51 | +10.5% |
| PTC | 2026-12-17 | 9 | 196.67 | 196.94 | +0.1% |
| ACN | 2026-12-18 | 6 | 219.0 | 225.76 | +3.1% |

Closed trades: 4, longest losing streak 4.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 360.28 | +3.7% |
| BBY | 2026-11-11 | 19 | 102.07 | 92.65 | -9.2% |
| CDW | 2026-11-11 | 10 | 171.15 | 188.06 | +9.9% |
| CRWD | 2026-11-11 | 5 | 235.35 | 259.64 | +10.3% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1692.52 | -3.9% |
| RVTY | 2026-11-11 | 10 | 161.07 | 158.55 | -1.6% |
| DLTR | 2026-11-11 | 13 | 139.88 | 147.31 | +5.3% |
| A | 2026-11-11 | 14 | 178.99 | 185.35 | +3.6% |
| IQV | 2026-11-11 | 8 | 276.89 | 276.67 | -0.1% |
| TMO | 2026-11-11 | 3 | 719.19 | 728.27 | +1.3% |
| MPC | 2026-11-11 | 3 | 394.85 | 366.14 | -7.3% |
| CAH | 2026-11-11 | 9 | 275.45 | 278.85 | +1.2% |
| FDS | 2026-11-11 | 6 | 323.8 | 310.44 | -4.1% |
| NTAP | 2026-11-11 | 4 | 183.89 | 206.18 | +12.1% |
| SWK | 2026-11-11 | 1 | 115.17 | 102.17 | -11.3% |
| VEEV | 2026-11-20 | 7 | 259.25 | 274.38 | +5.8% |
| BDX | 2026-11-20 | 1 | 212.19 | 212.41 | +0.1% |
| REGN | 2026-11-24 | 1 | 950.0 | 1049.51 | +10.5% |
| PTC | 2026-12-17 | 9 | 196.67 | 196.94 | +0.1% |
| ACN | 2026-12-18 | 6 | 219.0 | 225.76 | +3.1% |

Closed trades: 4, longest losing streak 4.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 92.18 | -10.0% |
| NTAP | 2026-11-11 | 17 | 183.89 | 206.18 | +12.1% |
| REGN | 2026-11-11 | 3 | 904.07 | 1049.51 | +16.1% |
| EXPD | 2026-11-11 | 16 | 189.48 | 202.91 | +7.1% |
| MPC | 2026-11-11 | 8 | 394.85 | 366.14 | -7.3% |
| XEL | 2026-11-11 | 39 | 80.14 | 80.22 | +0.1% |
| FTV | 2026-11-11 | 46 | 67.72 | 65.05 | -3.9% |
| UDR | 2026-11-11 | 88 | 36.01 | 38.71 | +7.5% |
| APP | 2026-11-17 | 7 | 412.56 | 505.65 | +22.6% |
| CSCO | 2026-12-14 | 26 | 119.07 | 133.23 | +11.9% |

Closed trades: 2, longest losing streak 1.
