# Paper trading — v0, v0m, v7 (forward, out-of-sample)

Start 2026-11-10 with $32,000 each; rules frozen; next-open fills; 10 bps/side. Day 29 of paper trading (data to 2026-12-21).

| Account | Days | Value | Return | Max DD | Trades |
|---|---|---|---|---|---|
| v0 | 29 | $30,967 | -3.23% | -7.5% | 4 |
| v0m | 29 | $31,041 | -3.00% | -7.3% | 4 |
| v7 | 29 | $32,601 | +1.88% | -7.1% | 2 |
| BENCH SPY | 29 | $31,296 | -2.10% | -9.2% | 0 |
| BENCH RSP | 29 | $31,205 | -2.39% | -6.8% | 0 |

## v0 — Production Growth Momentum Rider (ROC126 > 25% & close > SMA200; exit close < SMA200), restricted to point-in-time S&P 500 members; 20 positions, 1% risk.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MRNA | 2026-11-11 | 3 | 252.78 | 245.66 | -2.8% |
| CRL | 2026-11-11 | 4 | 347.38 | 350.07 | +0.8% |
| BBY | 2026-11-11 | 19 | 102.07 | 91.88 | -10.0% |
| CDW | 2026-11-11 | 10 | 171.15 | 183.93 | +7.5% |
| CRWD | 2026-11-11 | 5 | 235.35 | 256.12 | +8.8% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1683.13 | -4.5% |
| RVTY | 2026-11-11 | 10 | 161.07 | 158.39 | -1.7% |
| DLTR | 2026-11-11 | 13 | 139.88 | 145.5 | +4.0% |
| A | 2026-11-11 | 14 | 178.99 | 186.86 | +4.4% |
| IQV | 2026-11-11 | 8 | 276.89 | 272.0 | -1.8% |
| TMO | 2026-11-11 | 3 | 719.19 | 721.57 | +0.3% |
| MPC | 2026-11-11 | 3 | 394.85 | 362.5 | -8.2% |
| CAH | 2026-11-11 | 9 | 275.45 | 270.18 | -1.9% |
| FDS | 2026-11-11 | 6 | 323.8 | 302.8 | -6.5% |
| SWK | 2026-11-17 | 1 | 109.95 | 99.77 | -9.3% |
| VEEV | 2026-11-20 | 7 | 259.25 | 268.92 | +3.7% |
| BDX | 2026-11-20 | 1 | 212.19 | 207.25 | -2.3% |
| REGN | 2026-11-24 | 1 | 950.0 | 1029.86 | +8.4% |
| PTC | 2026-12-17 | 9 | 196.67 | 196.57 | -0.1% |
| ACN | 2026-12-18 | 6 | 219.0 | 218.71 | -0.1% |

Closed trades: 4, longest losing streak 4.

## v0m — v0 that skips buys after an extreme run-up (6-month momentum above +200%). Owner's idea (2026-11-10, MRNA at +425%): in development 6.5% vs 5.6% CAGR and validation 6.8% vs 5.6%, same max DD; a cap on distance above the 200-MA instead LOST return. Paper-traded only.

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| CRL | 2026-11-11 | 4 | 347.38 | 350.07 | +0.8% |
| BBY | 2026-11-11 | 19 | 102.07 | 91.88 | -10.0% |
| CDW | 2026-11-11 | 10 | 171.15 | 183.93 | +7.5% |
| CRWD | 2026-11-11 | 5 | 235.35 | 256.12 | +8.8% |
| MTD | 2026-11-11 | 1 | 1761.8 | 1683.13 | -4.5% |
| RVTY | 2026-11-11 | 10 | 161.07 | 158.39 | -1.7% |
| DLTR | 2026-11-11 | 13 | 139.88 | 145.5 | +4.0% |
| A | 2026-11-11 | 14 | 178.99 | 186.86 | +4.4% |
| IQV | 2026-11-11 | 8 | 276.89 | 272.0 | -1.8% |
| TMO | 2026-11-11 | 3 | 719.19 | 721.57 | +0.3% |
| MPC | 2026-11-11 | 3 | 394.85 | 362.5 | -8.2% |
| CAH | 2026-11-11 | 9 | 275.45 | 270.18 | -1.9% |
| FDS | 2026-11-11 | 6 | 323.8 | 302.8 | -6.5% |
| NTAP | 2026-11-11 | 4 | 183.89 | 198.4 | +7.9% |
| SWK | 2026-11-11 | 1 | 115.17 | 99.77 | -13.4% |
| VEEV | 2026-11-20 | 7 | 259.25 | 268.92 | +3.7% |
| BDX | 2026-11-20 | 1 | 212.19 | 207.25 | -2.3% |
| REGN | 2026-11-24 | 1 | 950.0 | 1029.86 | +8.4% |
| PTC | 2026-12-17 | 9 | 196.67 | 196.57 | -0.1% |
| ACN | 2026-12-18 | 6 | 219.0 | 218.71 | -0.1% |

Closed trades: 4, longest losing streak 4.

## v7 — Earnings-led, concentrated: beat streak + SUE + revenue acceleration; buy only stocks in an uptrend that beat last quarter; top 10, checked weekly; sell when a holding drops out of the top 30. Chosen from a 767-config search as the centre of a robust plateau (24 neighbours: dev 7.6-10.0% CAGR, -20% to -26% max DD).

**Orders for the next open:** none

| Holding | Entry | Shares | Entry price | Last | P&L |
|---|---|---|---|---|---|
| MET | 2026-11-11 | 31 | 102.44 | 90.48 | -11.7% |
| NTAP | 2026-11-11 | 17 | 183.89 | 198.4 | +7.9% |
| REGN | 2026-11-11 | 3 | 904.07 | 1029.86 | +13.9% |
| EXPD | 2026-11-11 | 16 | 189.48 | 199.27 | +5.2% |
| MPC | 2026-11-11 | 8 | 394.85 | 362.5 | -8.2% |
| XEL | 2026-11-11 | 39 | 80.14 | 78.22 | -2.4% |
| FTV | 2026-11-11 | 46 | 67.72 | 64.38 | -4.9% |
| UDR | 2026-11-11 | 88 | 36.01 | 37.19 | +3.3% |
| APP | 2026-11-17 | 7 | 412.56 | 496.16 | +20.3% |
| CSCO | 2026-12-14 | 26 | 119.07 | 131.5 | +10.4% |

Closed trades: 2, longest losing streak 1.
