# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 16 of paper trading (data to 2026-12-02).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 16 | $31,513 | -1.52% | -7.2% | 2 |
| v0m | 16 | $31,516 | -1.51% | -6.7% | 2 |
| v7 | 16 | $31,945 | -0.17% | -7.1% | 1 |
| BENCH SPY | 16 | $31,504 | -1.45% | -9.1% | 0 |
| BENCH RSP | 16 | $31,787 | -0.57% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** BUY ALLE

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 252.67 | -0.0% |
| CRL | 2026-11-11 | 4 | 347.38 | 362.55 | +4.4% |
| BBY | 2026-11-11 | 19 | 103.12 | 103.82 | +0.7% |
| CDW | 2026-11-11 | 10 | 171.15 | 173.3 | +1.3% |
| CRWD | 2026-11-11 | 5 | 235.35 | 239.25 | +1.7% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1692.98 | -3.9% |
| RVTY | 2026-11-11 | 10 | 161.07 | 156.67 | -2.7% |
| WDAY | 2026-11-11 | 10 | 190.49 | 176.15 | -7.5% |
| DLTR | 2026-11-11 | 13 | 139.88 | 147.69 | +5.6% |
| A | 2026-11-11 | 14 | 178.99 | 183.92 | +2.8% |
| IQV | 2026-11-11 | 8 | 276.89 | 261.15 | -5.7% |
| TMO | 2026-11-11 | 3 | 719.69 | 702.5 | -2.4% |
| MPC | 2026-11-11 | 3 | 394.85 | 378.74 | -4.1% |
| ACN | 2026-11-11 | 7 | 255.18 | 235.43 | -7.7% |
| TECH | 2026-11-11 | 62 | 72.75 | 72.99 | +0.3% |
| VEEV | 2026-11-20 | 7 | 259.25 | 272.2 | +5.0% |
| BDX | 2026-11-20 | 1 | 213.26 | 215.85 | +1.2% |
| SWK | 2026-11-20 | 1 | 107.0 | 111.86 | +4.5% |
| REGN | 2026-11-23 | 1 | 923.18 | 998.61 | +8.2% |

Closed trades: 2, longest losing streak 2.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** BUY ALLE, BUY ROP

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 362.55 | +4.4% |
| BBY | 2026-11-11 | 19 | 103.12 | 103.82 | +0.7% |
| CDW | 2026-11-11 | 10 | 171.15 | 173.3 | +1.3% |
| CRWD | 2026-11-11 | 5 | 235.35 | 239.25 | +1.7% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1692.98 | -3.9% |
| RVTY | 2026-11-11 | 10 | 161.07 | 156.67 | -2.7% |
| WDAY | 2026-11-11 | 10 | 190.49 | 176.15 | -7.5% |
| DLTR | 2026-11-11 | 13 | 139.88 | 147.69 | +5.6% |
| A | 2026-11-11 | 14 | 178.99 | 183.92 | +2.8% |
| IQV | 2026-11-11 | 8 | 276.89 | 261.15 | -5.7% |
| TMO | 2026-11-11 | 3 | 719.69 | 702.5 | -2.4% |
| MPC | 2026-11-11 | 3 | 394.85 | 378.74 | -4.1% |
| ACN | 2026-11-11 | 7 | 255.18 | 235.43 | -7.7% |
| TECH | 2026-11-11 | 72 | 72.75 | 72.99 | +0.3% |
| VEEV | 2026-11-20 | 7 | 259.25 | 272.2 | +5.0% |
| BDX | 2026-11-20 | 1 | 213.26 | 215.85 | +1.2% |
| SWK | 2026-11-20 | 1 | 107.0 | 111.86 | +4.5% |
| REGN | 2026-11-23 | 1 | 923.18 | 998.61 | +8.2% |

Closed trades: 2, longest losing streak 2.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 100.92 | -1.5% |
| REGN | 2026-11-11 | 3 | 904.07 | 998.61 | +10.5% |
| EXPD | 2026-11-11 | 16 | 189.48 | 207.4 | +9.5% |
| MPC | 2026-11-11 | 8 | 394.85 | 378.74 | -4.1% |
| XEL | 2026-11-11 | 39 | 80.14 | 82.02 | +2.3% |
| FTV | 2026-11-11 | 47 | 67.72 | 67.93 | +0.3% |
| NTAP | 2026-11-11 | 17 | 183.89 | 167.55 | -8.9% |
| UDR | 2026-11-11 | 87 | 36.16 | 36.68 | +1.5% |
| VEEV | 2026-11-11 | 10 | 309.93 | 272.2 | -12.2% |
| APP | 2026-11-17 | 7 | 412.56 | 422.37 | +2.4% |

Closed trades: 1, longest losing streak 0.
