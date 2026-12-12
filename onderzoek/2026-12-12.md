# Onderzoeksrapport 2026-12-12

Dit rapport test varianten van beide strategieën op echte koersen en kijkt wat de bots leren van hun eigen trades. **Er wordt niets automatisch aangepast.** Een aanbevolen variant gaat pas in productie als jij (of iemand die je vertrouwt) de instelling in de code aanpast; daarna draait de backtest opnieuw en loopt de nieuwe versie eerst weken mee op papier.

> Resultaten uit het verleden zijn geen garantie. De aandelenlijst is in 2026 gekozen (survivorship bias).

## Trend-agent

Periode 2016-12-12 t/m 2026-12-12. Ontwikkeldeel 2016-12-12 t/m 2023-12-12, holdout 2023-12-13 t/m 2026-12-12. 9 varianten getest tegen productie.

### Uitkomst

- **rem-pas-na-5-verliezen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.51 vs productie 0.54 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.51 vs 0.49
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -13.7% vs -13.7%
    - ✗ Dubbele kosten en slippage: Sharpe 0.24 vs 0.38
    - ✓ Genoeg trades: 1018 afgesloten trades (nodig: 30)
- **regimefilter: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.50 vs productie 0.54 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.36 vs 0.49
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -19.6% vs -13.7%
    - ✗ Dubbele kosten en slippage: Sharpe 0.18 vs 0.38
    - ✓ Genoeg trades: 828 afgesloten trades (nodig: 30)
- **koop-bij-nieuwe-top: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.52 vs productie 0.54 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.45 vs 0.49
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -14.1% vs -13.7%
    - ✗ Dubbele kosten en slippage: Sharpe 0.21 vs 0.38
    - ✓ Genoeg trades: 854 afgesloten trades (nodig: 30)
- **verkoop-na-2-rode-trendkaarsen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe -0.56 vs productie 0.54 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe -0.54 vs 0.49
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -52.4% vs -13.7%
    - ✗ Dubbele kosten en slippage: Sharpe -3.63 vs 0.38
    - ✓ Genoeg trades: 3418 afgesloten trades (nodig: 30)
- **4-plekken: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.57 vs productie 0.54 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.19 vs 0.49
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -17.8% vs -13.7%
    - ✗ Dubbele kosten en slippage: Sharpe 0.19 vs 0.38
    - ✓ Genoeg trades: 514 afgesloten trades (nodig: 30)
- **5-plekken: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.51 vs productie 0.54 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe -0.01 vs 0.49
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -17.2% vs -13.7%
    - ✗ Dubbele kosten en slippage: Sharpe -0.01 vs 0.38
    - ✓ Genoeg trades: 622 afgesloten trades (nodig: 30)
- **meer-per-aankoop: NIET AANBEVOLEN**
    - ✓ Holdout (ongeziene laatste 30%): Sharpe 0.74 vs productie 0.54 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.29 vs 0.49
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -17.0% vs -13.7%
    - ✗ Dubbele kosten en slippage: Sharpe 0.17 vs 0.38
    - ✓ Genoeg trades: 978 afgesloten trades (nodig: 30)
- **veel-meer-per-aankoop: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.59 vs productie 0.54 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.48 vs 0.49
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -20.5% vs -13.7%
    - ✗ Dubbele kosten en slippage: Sharpe 0.18 vs 0.38
    - ✓ Genoeg trades: 967 afgesloten trades (nodig: 30)
- **rest-in-wereld-etf: NIET AANBEVOLEN**
    - ✓ Holdout (ongeziene laatste 30%): Sharpe 0.68 vs productie 0.54 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.47 vs 0.49
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -27.6% vs -13.7%
    - ✗ Dubbele kosten en slippage: Sharpe 0.37 vs 0.38
    - ✓ Genoeg trades: 998 afgesloten trades (nodig: 30)

Geen enkele variant is aantoonbaar beter. Productie blijft zoals hij is.

### Cijfers per variant (hele periode, na kosten)

| Variant | Totaal | Per jaar | Grootste daling | Sharpe | Sharpe holdout | Sharpe 2x kosten | Trades | Winst % | Winst/verlies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +92.0% | +6.7% | -13.7% | 0.51 | 0.54 | 0.38 | 989 | 38% | 2.15 |
| rem-pas-na-5-verliezen | +95.1% | +6.9% | -13.7% | 0.51 | 0.51 | 0.24 | 1018 | 38% | 2.09 |
| regimefilter | +58.3% | +4.7% | -19.6% | 0.41 | 0.50 | 0.18 | 828 | 36% | 2.19 |
| koop-bij-nieuwe-top | +78.8% | +6.0% | -14.1% | 0.48 | 0.52 | 0.21 | 854 | 37% | 2.18 |
| verkoop-na-2-rode-trendkaarsen | -49.7% | -6.6% | -52.4% | -0.54 | -0.56 | -3.63 | 3418 | 34% | 1.59 |
| 4-plekken | +27.9% | +2.5% | -17.8% | 0.31 | 0.57 | 0.19 | 514 | 37% | 2.06 |
| 5-plekken | +11.2% | +1.1% | -17.2% | 0.16 | 0.51 | -0.01 | 622 | 36% | 1.92 |
| meer-per-aankoop | +68.5% | +5.4% | -17.0% | 0.43 | 0.74 | 0.17 | 978 | 37% | 2.14 |
| veel-meer-per-aankoop | +129.9% | +8.7% | -20.5% | 0.52 | 0.59 | 0.18 | 967 | 34% | 2.53 |
| rest-in-wereld-etf | +122.3% | +8.3% | -27.6% | 0.53 | 0.68 | 0.37 | 998 | 37% | 2.12 |

### Per periode (rendement)

| Variant | Dec 2016–Dec 2018 | Dec 2018–Dec 2020 | Dec 2020–Dec 2022 | Dec 2022–Dec 2024 | Dec 2024–Dec 2026 |
| --- | --- | --- | --- | --- | --- |
| productie | +17.0% | +18.9% | +1.4% | +17.1% | +15.6% |
| rem-pas-na-5-verliezen | +6.0% | +22.0% | +12.8% | +21.7% | +9.4% |
| regimefilter | +20.4% | +12.6% | -9.9% | +11.4% | +14.7% |
| koop-bij-nieuwe-top | +9.9% | +7.6% | +4.3% | +27.0% | +13.9% |
| verkoop-na-2-rode-trendkaarsen | -12.1% | -0.3% | -14.7% | -26.9% | -7.3% |
| 4-plekken | +12.1% | +12.7% | -15.1% | +9.3% | +8.9% |
| 5-plekken | -1.3% | +10.7% | -12.5% | +7.1% | +9.0% |
| meer-per-aankoop | +7.6% | +13.2% | -4.1% | +22.8% | +17.5% |
| veel-meer-per-aankoop | +25.0% | +20.6% | -2.8% | +43.6% | +9.5% |
| rest-in-wereld-etf | +13.0% | +24.9% | +6.7% | +24.1% | +18.2% |

### Zelf bijsturen op basis van het verleden?

Als de bot elke periode de variant had gekozen die tot dan toe het best was (regimefilter, 4-plekken, rem-pas-na-5-verliezen, veel-meer-per-aankoop), was het resultaat over de laatste 4 periodes +27.3%, tegen +63.3% voor gewoon productie houden. Automatisch bijsturen voegde hier dus niets toe.

### Per marktregime (gemiddeld rendement op jaarbasis)

| Variant | dalend-hoog | dalend-laag | dalend-normaal | onbekend-onbekend | stijgend-hoog | stijgend-laag | stijgend-normaal | zijwaarts-hoog | zijwaarts-laag | zijwaarts-normaal |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | -2% (204 d) | -2% (69 d) | +11% (163 d) | +181% (3 d) | +3% (378 d) | +1% (866 d) | +7% (1393 d) | +4% (161 d) | +6% (126 d) | +10% (274 d) |
| rem-pas-na-5-verliezen | -3% (204 d) | +10% (69 d) | +11% (163 d) | +181% (3 d) | +5% (378 d) | +2% (866 d) | +7% (1390 d) | +5% (158 d) | -5% (126 d) | +11% (274 d) |
| regimefilter | -3% (204 d) | +3% (69 d) | +4% (163 d) | +181% (3 d) | -1% (370 d) | +3% (866 d) | +6% (1381 d) | -8% (159 d) | +5% (126 d) | +9% (269 d) |
| koop-bij-nieuwe-top | -7% (199 d) | +7% (69 d) | +17% (163 d) | +103% (3 d) | +15% (378 d) | +3% (866 d) | +4% (1390 d) | +3% (161 d) | -12% (126 d) | +6% (269 d) |
| verkoop-na-2-rode-trendkaarsen | +0% (199 d) | -10% (61 d) | +3% (155 d) | +141% (3 d) | -6% (371 d) | -10% (841 d) | -0% (1351 d) | -0% (152 d) | -11% (120 d) | -13% (264 d) |
| 4-plekken | -2% (204 d) | +0% (68 d) | +6% (159 d) | +114% (3 d) | -1% (372 d) | -1% (863 d) | +5% (1392 d) | +1% (150 d) | -6% (126 d) | +4% (273 d) |
| 5-plekken | +1% (204 d) | +6% (69 d) | +10% (163 d) | +91% (3 d) | -2% (375 d) | -3% (866 d) | +3% (1385 d) | -2% (154 d) | -3% (126 d) | +4% (271 d) |
| meer-per-aankoop | -4% (204 d) | +4% (69 d) | +9% (163 d) | +142% (3 d) | +1% (378 d) | +2% (866 d) | +6% (1390 d) | +4% (161 d) | -3% (126 d) | +10% (274 d) |
| veel-meer-per-aankoop | -4% (204 d) | +11% (69 d) | +18% (163 d) | +269% (3 d) | +5% (378 d) | +6% (866 d) | +8% (1393 d) | +9% (161 d) | -3% (126 d) | +6% (274 d) |
| rest-in-wereld-etf | +24% (204 d) | -5% (69 d) | +25% (163 d) | +202% (3 d) | +4% (378 d) | +1% (866 d) | +8% (1393 d) | -5% (161 d) | -6% (126 d) | +5% (274 d) |

## Trend-agent: lessen uit 10 jaar backtest (productie)

989 afgesloten trades, 38% winst, gemiddeld +0.12 R per trade (mediaan -0.36 R), totaal €8,913, gemiddeld 26 dagen vastgehouden.

### Bevindingen

- Zwakte: Marktbeweeglijkheid bij instap = laag: gemiddeld -0.10 R over 263 trades (-0.29 R t.o.v. de rest, t = -2.6). Te testen via instelling `regime_filter`.
- Zwakte: RSI bij instap = 70-80: gemiddeld -0.30 R over 41 trades (-0.43 R t.o.v. de rest, t = -2.4). Te testen via instelling `max_rsi_entry`.
- Sterkte: Marktbeweeglijkheid bij instap = normaal: gemiddeld +0.24 R over 496 trades (+0.24 R t.o.v. de rest, t = 2.3). Te testen via instelling `regime_filter`.

_Dit zijn hypotheses. Een regel verandert pas na een test op ongeziene data (zie het onderzoeksrapport)._

### Markttrend bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stijgend | 699 | 36% | +0.09 | 5,366 |
| zijwaarts | 171 | 39% | +0.11 | 1,658 |
| dalend | 110 | 42% | +0.21 | 1,420 |
| onbekend (te weinig) | 9 | 56% | +1.03 | 469 |

### Marktbeweeglijkheid bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal | 496 | 38% | +0.24 | 7,425 |
| laag | 263 | 33% | -0.10 | 308 |
| hoog | 221 | 42% | +0.06 | 712 |
| onbekend (te weinig) | 9 | 56% | +1.03 | 469 |

### RSI bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 50-60 | 461 | 41% | +0.20 | 6,707 |
| 60-70 | 370 | 38% | +0.08 | 2,297 |
| onder 50 | 117 | 27% | +0.04 | 563 |
| 70-80 | 41 | 32% | -0.30 | -653 |

### MACD-histogram bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| negatief | 694 | 35% | +0.12 | 6,651 |
| positief | 295 | 43% | +0.10 | 2,262 |

### Volume t.o.v. normaal

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal | 406 | 35% | +0.09 | 2,819 |
| hoger (>1,1) | 402 | 41% | +0.18 | 5,546 |
| lager (<0,9) | 181 | 34% | +0.04 | 548 |

### Afstand tot SMA200

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 10-25% | 536 | 37% | +0.06 | 2,502 |
| meer dan 25% | 285 | 40% | +0.17 | 3,784 |
| tot 10% | 168 | 38% | +0.20 | 2,627 |

### Beweeglijkheid aandeel (ATR%)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal | 583 | 37% | +0.08 | 3,418 |
| wild (>3%) | 232 | 44% | +0.26 | 4,417 |
| rustig (<1,5%) | 174 | 33% | +0.07 | 1,079 |

### Uitstapreden (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stop-loss geraakt | 826 | 43% | +0.21 | 12,442 |
| trend gebroken (slot onder 50-daags gemiddelde) | 163 | 12% | -0.35 | -3,529 |

### Houdduur (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| lang (>30 d) | 349 | 81% | +1.44 | 33,445 |
| middel | 344 | 26% | -0.33 | -7,094 |
| kort (<10 d) | 296 | 0% | -0.92 | -17,438 |

### Strategieversie (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| trend-1.1-eaf4f8 | 989 | 38% | +0.12 | 8,913 |

## Trend-agent: lessen uit het oefenen (nepgeld, live)

Live van 2026-10-13 t/m 2026-12-11 (43 handelsdagen): bot -1.09%, wereld-ETF -4.22%, verschil +3.13%.

Live pas 12 afgesloten trades (gemiddeld -0.46 R); vanaf 20 trades is een vergelijking met de backtest (+0.12 R) zinvol.

12 afgesloten trades, 25% winst, gemiddeld -0.46 R per trade (mediaan -0.47 R), totaal €-244, gemiddeld 18 dagen vastgehouden.

### Bevindingen

- Geen overtuigende verschillen (minimaal 20 trades per groep, verschil ≥ 0.15 R en t ≥ 2.0).

### Markttrend bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stijgend (te weinig) | 9 | 11% | -0.62 | -246 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |

### Marktbeweeglijkheid bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal (te weinig) | 6 | 17% | -0.72 | -201 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| hoog (te weinig) | 2 | 0% | -0.40 | -39 |
| laag (te weinig) | 1 | 0% | -0.49 | -7 |

### RSI bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 60-70 (te weinig) | 5 | 20% | -0.44 | -108 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| 70-80 (te weinig) | 3 | 0% | -0.80 | -91 |
| 50-60 (te weinig) | 1 | 0% | -1.04 | -47 |

### MACD-histogram bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| positief (te weinig) | 7 | 14% | -0.60 | -182 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| negatief (te weinig) | 2 | 0% | -0.70 | -64 |

### Volume t.o.v. normaal

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal (te weinig) | 4 | 25% | -0.71 | -119 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| hoger (>1,1) (te weinig) | 3 | 0% | -0.29 | -43 |
| lager (<0,9) (te weinig) | 2 | 0% | -0.95 | -85 |

### Afstand tot SMA200

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 10-25% (te weinig) | 8 | 12% | -0.63 | -220 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| meer dan 25% (te weinig) | 1 | 0% | -0.54 | -26 |

### Beweeglijkheid aandeel (ATR%)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal (te weinig) | 9 | 11% | -0.62 | -246 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |

### Uitstapreden (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stop-loss geraakt (te weinig) | 12 | 25% | -0.46 | -244 |

### Houdduur (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| middel (te weinig) | 8 | 25% | -0.30 | -85 |
| kort (<10 d) (te weinig) | 3 | 0% | -1.26 | -174 |
| lang (>30 d) (te weinig) | 1 | 100% | +0.69 | 15 |

### Strategieversie (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| trend-1.1-081d85 (te weinig) | 6 | 17% | -0.72 | -201 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| trend-1.1-eaf4f8 (te weinig) | 2 | 0% | -0.40 | -39 |
| trend-1.1-a0ddd5 (te weinig) | 1 | 0% | -0.49 | -7 |

## Investeerder

Periode 2016-12-12 t/m 2026-12-11. Ontwikkeldeel 2016-12-12 t/m 2023-12-11, holdout 2023-12-12 t/m 2026-12-11. 6 varianten getest tegen productie.

### Uitkomst

- **regimefilter: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.37 vs productie 1.43 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.91 vs 1.08
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -36.7% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.04 vs 1.17
- **satelliet-3-aandelen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.43 vs productie 1.43 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 1.08 vs 1.08
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -38.1% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.17 vs 1.17
- **zonder-crypto: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.49 vs productie 1.43 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.83 vs 1.08
    - ✗ Consistent over periodes: beter in 1 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -34.7% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.02 vs 1.17
- **minder-satelliet: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.40 vs productie 1.43 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 1.05 vs 1.08
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -35.2% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.13 vs 1.17
- **hooguit-1-per-sector: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.30 vs productie 1.43 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 1.09 vs 1.08
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -35.7% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.13 vs 1.17
- **voorzichtig: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.43 vs productie 1.43 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.94 vs 1.08
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -33.9% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.06 vs 1.17

Geen enkele variant is aantoonbaar beter. Productie blijft zoals hij is.

### Cijfers per variant (hele periode, na kosten)

| Variant | Totaal | Per jaar | Grootste daling | Sharpe | Sharpe holdout | Sharpe 2x kosten | Trades | Winst % | Winst/verlies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +702.4% | +23.2% | -36.7% | 1.19 | 1.43 | 1.17 | 296 | 73% | 1.41 |
| regimefilter | +483.9% | +19.3% | -36.7% | 1.06 | 1.37 | 1.04 | 292 | 71% | 1.32 |
| satelliet-3-aandelen | +817.3% | +24.8% | -38.1% | 1.19 | 1.43 | 1.17 | 244 | 74% | 1.31 |
| zonder-crypto | +478.3% | +19.2% | -34.7% | 1.04 | 1.49 | 1.02 | 246 | 72% | 1.53 |
| minder-satelliet | +495.0% | +19.5% | -35.2% | 1.15 | 1.40 | 1.13 | 273 | 70% | 1.81 |
| hooguit-1-per-sector | +543.8% | +20.5% | -35.7% | 1.16 | 1.30 | 1.13 | 338 | 70% | 1.22 |
| voorzichtig | +428.6% | +18.1% | -33.9% | 1.09 | 1.43 | 1.06 | 291 | 68% | 1.61 |

### Per periode (rendement)

| Variant | Dec 2016–Dec 2018 | Dec 2018–Dec 2020 | Dec 2020–Dec 2022 | Dec 2022–Dec 2024 | Dec 2024–Dec 2026 |
| --- | --- | --- | --- | --- | --- |
| productie | +32.7% | +69.5% | +33.9% | +82.8% | +44.7% |
| regimefilter | +32.7% | +30.5% | +36.5% | +77.2% | +38.5% |
| satelliet-3-aandelen | +40.5% | +70.3% | +33.3% | +91.7% | +49.9% |
| zonder-crypto | +15.7% | +58.5% | +15.5% | +75.0% | +54.5% |
| minder-satelliet | +28.4% | +52.6% | +37.5% | +67.8% | +30.5% |
| hooguit-1-per-sector | +30.8% | +57.3% | +36.6% | +87.5% | +21.0% |
| voorzichtig | +21.5% | +50.2% | +27.4% | +66.1% | +35.6% |

### Zelf bijsturen op basis van het verleden?

Als de bot elke periode de variant had gekozen die tot dan toe het best was (satelliet-3-aandelen, satelliet-3-aandelen, productie, hooguit-1-per-sector), was het resultaat over de laatste 4 periodes +402.3%, tegen +500.5% voor gewoon productie houden. Automatisch bijsturen voegde hier dus niets toe.

### Per marktregime (gemiddeld rendement op jaarbasis)

| Variant | dalend-hoog | dalend-laag | dalend-normaal | onbekend-onbekend | stijgend-hoog | stijgend-laag | stijgend-normaal | zijwaarts-hoog | zijwaarts-laag | zijwaarts-normaal |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +59% (147 d) | +18% (51 d) | +65% (117 d) | +89% (3 d) | +17% (276 d) | +19% (612 d) | +17% (1000 d) | +2% (119 d) | -5% (90 d) | +30% (194 d) |
| regimefilter | +42% (147 d) | +11% (51 d) | +41% (117 d) | +89% (3 d) | +17% (276 d) | +20% (612 d) | +18% (1000 d) | -1% (119 d) | -6% (90 d) | +14% (194 d) |
| satelliet-3-aandelen | +60% (147 d) | +20% (51 d) | +69% (117 d) | +77% (3 d) | +25% (276 d) | +20% (612 d) | +16% (1000 d) | +9% (119 d) | +0% (90 d) | +32% (194 d) |
| zonder-crypto | +63% (147 d) | +17% (51 d) | +70% (117 d) | +104% (3 d) | +16% (276 d) | +13% (612 d) | +14% (1000 d) | +9% (119 d) | -11% (90 d) | +16% (194 d) |
| minder-satelliet | +58% (147 d) | +20% (51 d) | +57% (117 d) | +115% (3 d) | +10% (276 d) | +18% (612 d) | +14% (1000 d) | +3% (119 d) | -9% (90 d) | +22% (194 d) |
| hooguit-1-per-sector | +59% (147 d) | +17% (51 d) | +55% (117 d) | +104% (3 d) | +14% (276 d) | +17% (612 d) | +15% (1000 d) | -2% (119 d) | -4% (90 d) | +29% (194 d) |
| voorzichtig | +59% (147 d) | +18% (51 d) | +61% (117 d) | +117% (3 d) | +12% (276 d) | +14% (612 d) | +13% (1000 d) | +8% (119 d) | -9% (90 d) | +16% (194 d) |

## Investeerder live (nepgeld)

Van 2026-10-13 t/m 2026-12-11: investeerder -10.39%, wereld-ETF -4.22%, verschil -6.17%.
