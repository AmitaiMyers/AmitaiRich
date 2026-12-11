# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 22 of paper trading (data to 2026-12-10).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 22 | $30,520 | -4.62% | -7.5% | 2 |
| v0m | 22 | $30,513 | -4.65% | -7.3% | 2 |
| v7 | 22 | $31,360 | -2.00% | -7.1% | 2 |
| BENCH SPY | 22 | $30,019 | -6.10% | -9.1% | 0 |
| BENCH RSP | 22 | $30,725 | -3.89% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 238.7 | -5.6% |
| CRL | 2026-11-11 | 4 | 347.38 | 327.65 | -5.7% |
| BBY | 2026-11-11 | 19 | 103.12 | 99.23 | -3.8% |
| CDW | 2026-11-11 | 10 | 171.15 | 171.6 | +0.3% |
| CRWD | 2026-11-11 | 5 | 235.35 | 234.57 | -0.3% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1665.34 | -5.5% |
| RVTY | 2026-11-11 | 10 | 161.07 | 147.52 | -8.4% |
| WDAY | 2026-11-11 | 10 | 190.49 | 166.35 | -12.7% |
| DLTR | 2026-11-11 | 13 | 139.88 | 144.59 | +3.4% |
| A | 2026-11-11 | 14 | 178.99 | 176.63 | -1.3% |
| IQV | 2026-11-11 | 8 | 276.89 | 254.99 | -7.9% |
| TMO | 2026-11-11 | 3 | 719.69 | 673.88 | -6.4% |
| MPC | 2026-11-11 | 3 | 394.85 | 358.23 | -9.3% |
| ACN | 2026-11-11 | 7 | 255.18 | 240.05 | -5.9% |
| CAH | 2026-11-11 | 9 | 275.45 | 267.83 | -2.8% |
| FDS | 2026-11-11 | 6 | 323.8 | 315.58 | -2.5% |
| SWK | 2026-11-17 | 1 | 109.95 | 100.16 | -8.9% |
| VEEV | 2026-11-20 | 7 | 259.25 | 270.39 | +4.3% |
| BDX | 2026-11-20 | 1 | 212.19 | 205.3 | -3.2% |
| REGN | 2026-11-24 | 1 | 950.0 | 1035.6 | +9.0% |

Closed trades: 2, longest losing streak 2.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 327.65 | -5.7% |
| BBY | 2026-11-11 | 19 | 103.12 | 99.23 | -3.8% |
| CDW | 2026-11-11 | 10 | 171.15 | 171.6 | +0.3% |
| CRWD | 2026-11-11 | 5 | 235.35 | 234.57 | -0.3% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1665.34 | -5.5% |
| RVTY | 2026-11-11 | 10 | 161.07 | 147.52 | -8.4% |
| WDAY | 2026-11-11 | 10 | 190.49 | 166.35 | -12.7% |
| DLTR | 2026-11-11 | 13 | 139.88 | 144.59 | +3.4% |
| A | 2026-11-11 | 14 | 178.99 | 176.63 | -1.3% |
| IQV | 2026-11-11 | 8 | 276.89 | 254.99 | -7.9% |
| TMO | 2026-11-11 | 3 | 719.69 | 673.88 | -6.4% |
| MPC | 2026-11-11 | 3 | 394.85 | 358.23 | -9.3% |
| ACN | 2026-11-11 | 7 | 255.18 | 240.05 | -5.9% |
| CAH | 2026-11-11 | 9 | 275.45 | 267.83 | -2.8% |
| FDS | 2026-11-11 | 6 | 323.8 | 315.58 | -2.5% |
| NTAP | 2026-11-11 | 4 | 183.89 | 172.75 | -6.1% |
| SWK | 2026-11-11 | 1 | 115.17 | 100.16 | -13.0% |
| VEEV | 2026-11-20 | 7 | 259.25 | 270.39 | +4.3% |
| BDX | 2026-11-20 | 1 | 212.19 | 205.3 | -3.2% |
| REGN | 2026-11-24 | 1 | 950.0 | 1035.6 | +9.0% |

Closed trades: 2, longest losing streak 2.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** BUY CSCO

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 91.56 | -10.6% |
| NTAP | 2026-11-11 | 17 | 183.89 | 172.75 | -6.1% |
| REGN | 2026-11-11 | 3 | 904.07 | 1035.6 | +14.5% |
| EXPD | 2026-11-11 | 16 | 189.48 | 200.59 | +5.9% |
| MPC | 2026-11-11 | 8 | 394.85 | 358.23 | -9.3% |
| XEL | 2026-11-11 | 39 | 80.14 | 77.9 | -2.8% |
| FTV | 2026-11-11 | 46 | 67.72 | 63.95 | -5.6% |
| UDR | 2026-11-11 | 87 | 36.16 | 36.36 | +0.6% |
| APP | 2026-11-17 | 7 | 412.56 | 438.37 | +6.3% |

Closed trades: 2, longest losing streak 1.
