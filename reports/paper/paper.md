# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 24 of paper trading (data to 2026-12-14).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 24 | $29,995 | -6.26% | -7.5% | 2 |
| v0m | 24 | $29,991 | -6.28% | -7.3% | 2 |
| v7 | 24 | $30,909 | -3.41% | -7.1% | 2 |
| BENCH SPY | 24 | $29,764 | -6.90% | -9.1% | 0 |
| BENCH RSP | 24 | $30,435 | -4.80% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 227.18 | -10.1% |
| CRL | 2026-11-11 | 4 | 347.38 | 321.46 | -7.5% |
| BBY | 2026-11-11 | 19 | 103.12 | 94.23 | -8.6% |
| CDW | 2026-11-11 | 10 | 171.15 | 166.6 | -2.7% |
| CRWD | 2026-11-11 | 5 | 235.35 | 227.34 | -3.4% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1663.44 | -5.6% |
| RVTY | 2026-11-11 | 10 | 161.07 | 146.6 | -9.0% |
| WDAY | 2026-11-11 | 10 | 190.49 | 163.14 | -14.4% |
| DLTR | 2026-11-11 | 13 | 139.88 | 145.93 | +4.3% |
| A | 2026-11-11 | 14 | 178.99 | 174.7 | -2.4% |
| IQV | 2026-11-11 | 8 | 276.89 | 256.59 | -7.3% |
| TMO | 2026-11-11 | 3 | 719.69 | 672.39 | -6.6% |
| MPC | 2026-11-11 | 3 | 394.85 | 344.2 | -12.8% |
| ACN | 2026-11-11 | 7 | 255.18 | 233.94 | -8.3% |
| CAH | 2026-11-11 | 9 | 275.45 | 265.02 | -3.8% |
| FDS | 2026-11-11 | 6 | 323.8 | 299.97 | -7.4% |
| SWK | 2026-11-17 | 1 | 109.95 | 98.14 | -10.7% |
| VEEV | 2026-11-20 | 7 | 259.25 | 265.19 | +2.3% |
| BDX | 2026-11-20 | 1 | 212.19 | 208.38 | -1.8% |
| REGN | 2026-11-24 | 1 | 950.0 | 1034.47 | +8.9% |

Closed trades: 2, longest losing streak 2.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 321.46 | -7.5% |
| BBY | 2026-11-11 | 19 | 103.12 | 94.23 | -8.6% |
| CDW | 2026-11-11 | 10 | 171.15 | 166.6 | -2.7% |
| CRWD | 2026-11-11 | 5 | 235.35 | 227.34 | -3.4% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1663.44 | -5.6% |
| RVTY | 2026-11-11 | 10 | 161.07 | 146.6 | -9.0% |
| WDAY | 2026-11-11 | 10 | 190.49 | 163.14 | -14.4% |
| DLTR | 2026-11-11 | 13 | 139.88 | 145.93 | +4.3% |
| A | 2026-11-11 | 14 | 178.99 | 174.7 | -2.4% |
| IQV | 2026-11-11 | 8 | 276.89 | 256.59 | -7.3% |
| TMO | 2026-11-11 | 3 | 719.69 | 672.39 | -6.6% |
| MPC | 2026-11-11 | 3 | 394.85 | 344.2 | -12.8% |
| ACN | 2026-11-11 | 7 | 255.18 | 233.94 | -8.3% |
| CAH | 2026-11-11 | 9 | 275.45 | 265.02 | -3.8% |
| FDS | 2026-11-11 | 6 | 323.8 | 299.97 | -7.4% |
| NTAP | 2026-11-11 | 4 | 183.89 | 164.91 | -10.3% |
| SWK | 2026-11-11 | 1 | 115.17 | 98.14 | -14.8% |
| VEEV | 2026-11-20 | 7 | 259.25 | 265.19 | +2.3% |
| BDX | 2026-11-20 | 1 | 212.19 | 208.38 | -1.8% |
| REGN | 2026-11-24 | 1 | 950.0 | 1034.47 | +8.9% |

Closed trades: 2, longest losing streak 2.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 88.03 | -14.1% |
| NTAP | 2026-11-11 | 17 | 183.89 | 164.91 | -10.3% |
| REGN | 2026-11-11 | 3 | 904.07 | 1034.47 | +14.4% |
| EXPD | 2026-11-11 | 16 | 189.48 | 199.36 | +5.2% |
| MPC | 2026-11-11 | 8 | 394.85 | 344.2 | -12.8% |
| XEL | 2026-11-11 | 39 | 80.14 | 76.98 | -3.9% |
| FTV | 2026-11-11 | 46 | 67.72 | 62.84 | -7.2% |
| UDR | 2026-11-11 | 87 | 36.16 | 37.09 | +2.6% |
| APP | 2026-11-17 | 7 | 412.56 | 431.93 | +4.7% |
| CSCO | 2026-12-14 | 26 | 119.07 | 119.01 | -0.1% |

Closed trades: 2, longest losing streak 1.
