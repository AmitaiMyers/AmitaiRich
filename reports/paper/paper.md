# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 20 of paper trading (data to 2026-12-08).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 20 | $31,907 | -0.29% | -7.5% | 2 |
| v0m | 20 | $31,829 | -0.53% | -7.3% | 2 |
| v7 | 20 | $32,039 | +0.12% | -7.1% | 2 |
| BENCH SPY | 20 | $30,895 | -3.36% | -9.1% | 0 |
| BENCH RSP | 20 | $31,522 | -1.40% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** BUY PANW

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 256.68 | +1.5% |
| CRL | 2026-11-11 | 4 | 347.38 | 341.69 | -1.6% |
| BBY | 2026-11-11 | 19 | 103.12 | 101.75 | -1.3% |
| CDW | 2026-11-11 | 10 | 171.15 | 184.17 | +7.6% |
| CRWD | 2026-11-11 | 5 | 235.35 | 257.23 | +9.3% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1718.87 | -2.4% |
| RVTY | 2026-11-11 | 10 | 161.07 | 155.06 | -3.7% |
| WDAY | 2026-11-11 | 10 | 190.49 | 176.4 | -7.4% |
| DLTR | 2026-11-11 | 13 | 139.88 | 149.9 | +7.2% |
| A | 2026-11-11 | 14 | 178.99 | 184.04 | +2.8% |
| IQV | 2026-11-11 | 8 | 276.89 | 266.06 | -3.9% |
| TMO | 2026-11-11 | 3 | 719.69 | 714.15 | -0.8% |
| MPC | 2026-11-11 | 3 | 394.85 | 362.08 | -8.3% |
| ACN | 2026-11-11 | 7 | 255.18 | 251.95 | -1.3% |
| CAH | 2026-11-11 | 9 | 275.45 | 269.39 | -2.2% |
| FDS | 2026-11-11 | 6 | 323.8 | 338.01 | +4.4% |
| VEEV | 2026-11-20 | 7 | 259.25 | 279.52 | +7.8% |
| BDX | 2026-11-20 | 2 | 213.26 | 214.56 | +0.6% |
| REGN | 2026-11-23 | 1 | 923.18 | 1060.48 | +14.9% |

Closed trades: 2, longest losing streak 2.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 341.69 | -1.6% |
| BBY | 2026-11-11 | 19 | 103.12 | 101.75 | -1.3% |
| CDW | 2026-11-11 | 10 | 171.15 | 184.17 | +7.6% |
| CRWD | 2026-11-11 | 5 | 235.35 | 257.23 | +9.3% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1718.87 | -2.4% |
| RVTY | 2026-11-11 | 10 | 161.07 | 155.06 | -3.7% |
| WDAY | 2026-11-11 | 10 | 190.49 | 176.4 | -7.4% |
| DLTR | 2026-11-11 | 13 | 139.88 | 149.9 | +7.2% |
| A | 2026-11-11 | 14 | 178.99 | 184.04 | +2.8% |
| IQV | 2026-11-11 | 8 | 276.89 | 266.06 | -3.9% |
| TMO | 2026-11-11 | 3 | 719.69 | 714.15 | -0.8% |
| MPC | 2026-11-11 | 3 | 394.85 | 362.08 | -8.3% |
| ACN | 2026-11-11 | 7 | 255.18 | 251.95 | -1.3% |
| CAH | 2026-11-11 | 9 | 275.45 | 269.39 | -2.2% |
| FDS | 2026-11-11 | 6 | 323.8 | 338.01 | +4.4% |
| NTAP | 2026-11-11 | 4 | 183.89 | 176.27 | -4.1% |
| SWK | 2026-11-11 | 1 | 115.17 | 107.15 | -7.0% |
| VEEV | 2026-11-20 | 7 | 259.25 | 279.52 | +7.8% |
| BDX | 2026-11-20 | 1 | 213.26 | 214.56 | +0.6% |
| REGN | 2026-11-24 | 1 | 950.0 | 1060.48 | +11.6% |

Closed trades: 2, longest losing streak 2.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** BUY CSCO

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 99.56 | -2.8% |
| NTAP | 2026-11-11 | 17 | 183.89 | 176.27 | -4.1% |
| REGN | 2026-11-11 | 3 | 904.07 | 1060.48 | +17.3% |
| EXPD | 2026-11-11 | 16 | 189.48 | 205.71 | +8.6% |
| MPC | 2026-11-11 | 8 | 394.85 | 362.08 | -8.3% |
| XEL | 2026-11-11 | 39 | 80.14 | 79.78 | -0.4% |
| FTV | 2026-11-11 | 46 | 67.72 | 66.23 | -2.2% |
| UDR | 2026-11-11 | 87 | 36.16 | 36.83 | +1.9% |
| APP | 2026-11-17 | 7 | 412.56 | 433.38 | +5.0% |

Closed trades: 2, longest losing streak 1.
