# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 18 of paper trading (data to 2026-12-04).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 18 | $32,082 | +0.26% | -7.5% | 2 |
| v0m | 18 | $31,998 | -0.01% | -7.3% | 2 |
| v7 | 18 | $31,873 | -0.40% | -7.1% | 1 |
| BENCH SPY | 18 | $31,051 | -2.87% | -9.1% | 0 |
| BENCH RSP | 18 | $31,810 | -0.50% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** BUY PANW

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 253.34 | +0.2% |
| CRL | 2026-11-11 | 4 | 347.38 | 363.49 | +4.6% |
| BBY | 2026-11-11 | 19 | 103.12 | 105.61 | +2.4% |
| CDW | 2026-11-11 | 10 | 171.15 | 183.99 | +7.5% |
| CRWD | 2026-11-11 | 5 | 235.35 | 267.31 | +13.6% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1711.17 | -2.9% |
| RVTY | 2026-11-11 | 10 | 161.07 | 157.53 | -2.2% |
| WDAY | 2026-11-11 | 10 | 190.49 | 173.52 | -8.9% |
| DLTR | 2026-11-11 | 13 | 139.88 | 152.82 | +9.3% |
| A | 2026-11-11 | 14 | 178.99 | 184.37 | +3.0% |
| IQV | 2026-11-11 | 8 | 276.89 | 265.18 | -4.2% |
| TMO | 2026-11-11 | 3 | 719.69 | 705.92 | -1.9% |
| MPC | 2026-11-11 | 3 | 394.85 | 376.21 | -4.7% |
| ACN | 2026-11-11 | 7 | 255.18 | 256.63 | +0.6% |
| CAH | 2026-11-11 | 9 | 275.45 | 270.11 | -1.9% |
| FDS | 2026-11-11 | 6 | 323.8 | 332.06 | +2.5% |
| VEEV | 2026-11-20 | 7 | 259.25 | 274.73 | +6.0% |
| BDX | 2026-11-20 | 2 | 213.26 | 217.58 | +2.0% |
| REGN | 2026-11-23 | 1 | 923.18 | 1018.84 | +10.4% |

Closed trades: 2, longest losing streak 2.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 363.49 | +4.6% |
| BBY | 2026-11-11 | 19 | 103.12 | 105.61 | +2.4% |
| CDW | 2026-11-11 | 10 | 171.15 | 183.99 | +7.5% |
| CRWD | 2026-11-11 | 5 | 235.35 | 267.31 | +13.6% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1711.17 | -2.9% |
| RVTY | 2026-11-11 | 10 | 161.07 | 157.53 | -2.2% |
| WDAY | 2026-11-11 | 10 | 190.49 | 173.52 | -8.9% |
| DLTR | 2026-11-11 | 13 | 139.88 | 152.82 | +9.3% |
| A | 2026-11-11 | 14 | 178.99 | 184.37 | +3.0% |
| IQV | 2026-11-11 | 8 | 276.89 | 265.18 | -4.2% |
| TMO | 2026-11-11 | 3 | 719.69 | 705.92 | -1.9% |
| MPC | 2026-11-11 | 3 | 394.85 | 376.21 | -4.7% |
| ACN | 2026-11-11 | 7 | 255.18 | 256.63 | +0.6% |
| CAH | 2026-11-11 | 9 | 275.45 | 270.11 | -1.9% |
| FDS | 2026-11-11 | 6 | 323.8 | 332.06 | +2.5% |
| NTAP | 2026-11-11 | 4 | 183.89 | 172.42 | -6.2% |
| SWK | 2026-11-11 | 1 | 115.17 | 109.58 | -4.9% |
| VEEV | 2026-11-20 | 7 | 259.25 | 274.73 | +6.0% |
| BDX | 2026-11-20 | 1 | 213.26 | 217.58 | +2.0% |
| REGN | 2026-11-24 | 1 | 950.0 | 1018.84 | +7.2% |

Closed trades: 2, longest losing streak 2.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 99.53 | -2.8% |
| REGN | 2026-11-11 | 3 | 904.07 | 1018.84 | +12.7% |
| EXPD | 2026-11-11 | 16 | 189.48 | 206.97 | +9.2% |
| MPC | 2026-11-11 | 8 | 394.85 | 376.21 | -4.7% |
| XEL | 2026-11-11 | 39 | 80.14 | 81.76 | +2.0% |
| FTV | 2026-11-11 | 47 | 67.72 | 68.43 | +1.1% |
| NTAP | 2026-11-11 | 17 | 183.89 | 172.42 | -6.2% |
| UDR | 2026-11-11 | 87 | 36.16 | 37.37 | +3.4% |
| VEEV | 2026-11-11 | 10 | 309.93 | 274.73 | -11.4% |
| APP | 2026-11-17 | 7 | 412.56 | 387.49 | -6.1% |

Closed trades: 1, longest losing streak 0.
