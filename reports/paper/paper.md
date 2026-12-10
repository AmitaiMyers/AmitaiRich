# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 21 of paper trading (data to 2026-12-09).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 21 | $31,387 | -1.92% | -7.5% | 2 |
| v0m | 21 | $31,377 | -1.95% | -7.3% | 2 |
| v7 | 21 | $32,082 | +0.26% | -7.1% | 2 |
| BENCH SPY | 21 | $30,911 | -3.31% | -9.1% | 0 |
| BENCH RSP | 21 | $31,591 | -1.18% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 250.36 | -1.0% |
| CRL | 2026-11-11 | 4 | 347.38 | 341.34 | -1.7% |
| BBY | 2026-11-11 | 19 | 103.12 | 100.92 | -2.1% |
| CDW | 2026-11-11 | 10 | 171.15 | 183.67 | +7.3% |
| CRWD | 2026-11-11 | 5 | 235.35 | 246.37 | +4.7% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1712.7 | -2.8% |
| RVTY | 2026-11-11 | 10 | 161.07 | 151.54 | -5.9% |
| WDAY | 2026-11-11 | 10 | 190.49 | 172.24 | -9.6% |
| DLTR | 2026-11-11 | 13 | 139.88 | 145.84 | +4.3% |
| A | 2026-11-11 | 14 | 178.99 | 182.74 | +2.1% |
| IQV | 2026-11-11 | 8 | 276.89 | 260.69 | -5.9% |
| TMO | 2026-11-11 | 3 | 719.69 | 696.4 | -3.2% |
| MPC | 2026-11-11 | 3 | 394.85 | 365.9 | -7.3% |
| ACN | 2026-11-11 | 7 | 255.18 | 243.7 | -4.5% |
| CAH | 2026-11-11 | 9 | 275.45 | 267.46 | -2.9% |
| FDS | 2026-11-11 | 6 | 323.8 | 330.46 | +2.1% |
| SWK | 2026-11-17 | 1 | 109.95 | 106.98 | -2.7% |
| VEEV | 2026-11-20 | 7 | 259.25 | 276.22 | +6.5% |
| BDX | 2026-11-20 | 1 | 213.26 | 211.51 | -0.8% |
| REGN | 2026-11-24 | 1 | 950.0 | 1052.01 | +10.7% |

Closed trades: 2, longest losing streak 2.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 341.34 | -1.7% |
| BBY | 2026-11-11 | 19 | 103.12 | 100.92 | -2.1% |
| CDW | 2026-11-11 | 10 | 171.15 | 183.67 | +7.3% |
| CRWD | 2026-11-11 | 5 | 235.35 | 246.37 | +4.7% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1712.7 | -2.8% |
| RVTY | 2026-11-11 | 10 | 161.07 | 151.54 | -5.9% |
| WDAY | 2026-11-11 | 10 | 190.49 | 172.24 | -9.6% |
| DLTR | 2026-11-11 | 13 | 139.88 | 145.84 | +4.3% |
| A | 2026-11-11 | 14 | 178.99 | 182.74 | +2.1% |
| IQV | 2026-11-11 | 8 | 276.89 | 260.69 | -5.9% |
| TMO | 2026-11-11 | 3 | 719.69 | 696.4 | -3.2% |
| MPC | 2026-11-11 | 3 | 394.85 | 365.9 | -7.3% |
| ACN | 2026-11-11 | 7 | 255.18 | 243.7 | -4.5% |
| CAH | 2026-11-11 | 9 | 275.45 | 267.46 | -2.9% |
| FDS | 2026-11-11 | 6 | 323.8 | 330.46 | +2.1% |
| NTAP | 2026-11-11 | 4 | 183.89 | 180.82 | -1.7% |
| SWK | 2026-11-11 | 1 | 115.17 | 106.98 | -7.1% |
| VEEV | 2026-11-20 | 7 | 259.25 | 276.22 | +6.5% |
| BDX | 2026-11-20 | 1 | 213.26 | 211.51 | -0.8% |
| REGN | 2026-11-24 | 1 | 950.0 | 1052.01 | +10.7% |

Closed trades: 2, longest losing streak 2.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** BUY CSCO

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 99.05 | -3.3% |
| NTAP | 2026-11-11 | 17 | 183.89 | 180.82 | -1.7% |
| REGN | 2026-11-11 | 3 | 904.07 | 1052.01 | +16.4% |
| EXPD | 2026-11-11 | 16 | 189.48 | 203.9 | +7.6% |
| MPC | 2026-11-11 | 8 | 394.85 | 365.9 | -7.3% |
| XEL | 2026-11-11 | 39 | 80.14 | 79.29 | -1.1% |
| FTV | 2026-11-11 | 46 | 67.72 | 66.92 | -1.2% |
| UDR | 2026-11-11 | 87 | 36.16 | 36.45 | +0.8% |
| APP | 2026-11-17 | 7 | 412.56 | 437.0 | +5.9% |

Closed trades: 2, longest losing streak 1.
