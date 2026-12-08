# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 19 of paper trading (data to 2026-12-07).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 19 | $31,734 | -0.83% | -7.5% | 2 |
| v0m | 19 | $31,633 | -1.15% | -7.3% | 2 |
| v7 | 19 | $31,840 | -0.50% | -7.1% | 1 |
| BENCH SPY | 19 | $30,760 | -3.78% | -9.1% | 0 |
| BENCH RSP | 19 | $31,522 | -1.40% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** BUY PANW

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 258.39 | +2.2% |
| CRL | 2026-11-11 | 4 | 347.38 | 344.0 | -1.0% |
| BBY | 2026-11-11 | 19 | 103.12 | 102.68 | -0.4% |
| CDW | 2026-11-11 | 10 | 171.15 | 184.04 | +7.5% |
| CRWD | 2026-11-11 | 5 | 235.35 | 245.47 | +4.3% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1703.96 | -3.3% |
| RVTY | 2026-11-11 | 10 | 161.07 | 157.26 | -2.4% |
| WDAY | 2026-11-11 | 10 | 190.49 | 171.19 | -10.1% |
| DLTR | 2026-11-11 | 13 | 139.88 | 150.17 | +7.4% |
| A | 2026-11-11 | 14 | 178.99 | 184.95 | +3.3% |
| IQV | 2026-11-11 | 8 | 276.89 | 263.74 | -4.7% |
| TMO | 2026-11-11 | 3 | 719.69 | 709.34 | -1.4% |
| MPC | 2026-11-11 | 3 | 394.85 | 370.3 | -6.2% |
| ACN | 2026-11-11 | 7 | 255.18 | 247.95 | -2.8% |
| CAH | 2026-11-11 | 9 | 275.45 | 268.01 | -2.7% |
| FDS | 2026-11-11 | 6 | 323.8 | 327.52 | +1.1% |
| VEEV | 2026-11-20 | 7 | 259.25 | 280.92 | +8.4% |
| BDX | 2026-11-20 | 2 | 213.26 | 219.91 | +3.1% |
| REGN | 2026-11-23 | 1 | 923.18 | 1035.23 | +12.1% |

Closed trades: 2, longest losing streak 2.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 344.0 | -1.0% |
| BBY | 2026-11-11 | 19 | 103.12 | 102.68 | -0.4% |
| CDW | 2026-11-11 | 10 | 171.15 | 184.04 | +7.5% |
| CRWD | 2026-11-11 | 5 | 235.35 | 245.47 | +4.3% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1703.96 | -3.3% |
| RVTY | 2026-11-11 | 10 | 161.07 | 157.26 | -2.4% |
| WDAY | 2026-11-11 | 10 | 190.49 | 171.19 | -10.1% |
| DLTR | 2026-11-11 | 13 | 139.88 | 150.17 | +7.4% |
| A | 2026-11-11 | 14 | 178.99 | 184.95 | +3.3% |
| IQV | 2026-11-11 | 8 | 276.89 | 263.74 | -4.7% |
| TMO | 2026-11-11 | 3 | 719.69 | 709.34 | -1.4% |
| MPC | 2026-11-11 | 3 | 394.85 | 370.3 | -6.2% |
| ACN | 2026-11-11 | 7 | 255.18 | 247.95 | -2.8% |
| CAH | 2026-11-11 | 9 | 275.45 | 268.01 | -2.7% |
| FDS | 2026-11-11 | 6 | 323.8 | 327.52 | +1.1% |
| NTAP | 2026-11-11 | 4 | 183.89 | 172.51 | -6.2% |
| SWK | 2026-11-11 | 1 | 115.17 | 109.94 | -4.5% |
| VEEV | 2026-11-20 | 7 | 259.25 | 280.92 | +8.4% |
| BDX | 2026-11-20 | 1 | 213.26 | 219.91 | +3.1% |
| REGN | 2026-11-24 | 1 | 950.0 | 1035.23 | +9.0% |

Closed trades: 2, longest losing streak 2.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 98.98 | -3.4% |
| REGN | 2026-11-11 | 3 | 904.07 | 1035.23 | +14.5% |
| EXPD | 2026-11-11 | 16 | 189.48 | 207.56 | +9.5% |
| MPC | 2026-11-11 | 8 | 394.85 | 370.3 | -6.2% |
| XEL | 2026-11-11 | 39 | 80.14 | 80.91 | +1.0% |
| FTV | 2026-11-11 | 47 | 67.72 | 67.41 | -0.5% |
| NTAP | 2026-11-11 | 17 | 183.89 | 172.51 | -6.2% |
| UDR | 2026-11-11 | 87 | 36.16 | 37.14 | +2.7% |
| VEEV | 2026-11-11 | 10 | 309.93 | 280.92 | -9.4% |
| APP | 2026-11-17 | 7 | 412.56 | 389.04 | -5.7% |

Closed trades: 1, longest losing streak 0.
