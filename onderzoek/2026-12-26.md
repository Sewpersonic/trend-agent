# Onderzoeksrapport 2026-12-26

Dit rapport test varianten van beide strategieën op echte koersen en kijkt wat de bots leren van hun eigen trades. **Er wordt niets automatisch aangepast.** Een aanbevolen variant gaat pas in productie als jij (of iemand die je vertrouwt) de instelling in de code aanpast; daarna draait de backtest opnieuw en loopt de nieuwe versie eerst weken mee op papier.

> Resultaten uit het verleden zijn geen garantie. De aandelenlijst is in 2026 gekozen (survivorship bias).

## Trend-agent

Periode 2016-12-26 t/m 2026-12-26. Ontwikkeldeel 2016-12-26 t/m 2023-12-28, holdout 2023-12-29 t/m 2026-12-26. 9 varianten getest tegen productie.

### Uitkomst

- **rem-pas-na-5-verliezen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.56 vs productie 0.81 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.49 vs 0.34
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -14.6% vs -14.3%
    - ✗ Dubbele kosten en slippage: Sharpe 0.24 vs 0.29
    - ✓ Genoeg trades: 1015 afgesloten trades (nodig: 30)
- **regimefilter: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.73 vs productie 0.81 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.25 vs 0.34
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -19.6% vs -14.3%
    - ✗ Dubbele kosten en slippage: Sharpe 0.19 vs 0.29
    - ✓ Genoeg trades: 832 afgesloten trades (nodig: 30)
- **koop-bij-nieuwe-top: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.61 vs productie 0.81 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.46 vs 0.34
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -14.1% vs -14.3%
    - ✗ Dubbele kosten en slippage: Sharpe 0.22 vs 0.29
    - ✓ Genoeg trades: 865 afgesloten trades (nodig: 30)
- **verkoop-na-2-rode-trendkaarsen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe -0.19 vs productie 0.81 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe -0.43 vs 0.34
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -45.2% vs -14.3%
    - ✗ Dubbele kosten en slippage: Sharpe -3.58 vs 0.29
    - ✓ Genoeg trades: 3398 afgesloten trades (nodig: 30)
- **4-plekken: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.60 vs productie 0.81 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.11 vs 0.34
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -17.7% vs -14.3%
    - ✗ Dubbele kosten en slippage: Sharpe 0.16 vs 0.29
    - ✓ Genoeg trades: 521 afgesloten trades (nodig: 30)
- **5-plekken: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.57 vs productie 0.81 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe -0.02 vs 0.34
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -17.4% vs -14.3%
    - ✗ Dubbele kosten en slippage: Sharpe -0.02 vs 0.29
    - ✓ Genoeg trades: 636 afgesloten trades (nodig: 30)
- **meer-per-aankoop: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.58 vs productie 0.81 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.25 vs 0.34
    - ✗ Consistent over periodes: beter in 1 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -22.4% vs -14.3%
    - ✗ Dubbele kosten en slippage: Sharpe 0.21 vs 0.29
    - ✓ Genoeg trades: 1003 afgesloten trades (nodig: 30)
- **veel-meer-per-aankoop: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.71 vs productie 0.81 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.60 vs 0.34
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -18.4% vs -14.3%
    - ✗ Dubbele kosten en slippage: Sharpe 0.22 vs 0.29
    - ✓ Genoeg trades: 955 afgesloten trades (nodig: 30)
- **rest-in-wereld-etf: NIET AANBEVOLEN**
    - ✓ Holdout (ongeziene laatste 30%): Sharpe 0.94 vs productie 0.81 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.42 vs 0.34
    - ✓ Consistent over periodes: beter in 4 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -27.5% vs -14.3%
    - ✓ Dubbele kosten en slippage: Sharpe 0.43 vs 0.29
    - ✓ Genoeg trades: 991 afgesloten trades (nodig: 30)

Geen enkele variant is aantoonbaar beter. Productie blijft zoals hij is.

### Cijfers per variant (hele periode, na kosten)

| Variant | Totaal | Per jaar | Grootste daling | Sharpe | Sharpe holdout | Sharpe 2x kosten | Trades | Winst % | Winst/verlies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +85.6% | +6.4% | -14.3% | 0.49 | 0.81 | 0.29 | 994 | 37% | 2.15 |
| rem-pas-na-5-verliezen | +95.5% | +6.9% | -14.6% | 0.51 | 0.56 | 0.24 | 1015 | 39% | 2.03 |
| regimefilter | +58.8% | +4.7% | -19.6% | 0.41 | 0.73 | 0.19 | 832 | 36% | 2.23 |
| koop-bij-nieuwe-top | +86.6% | +6.4% | -14.1% | 0.50 | 0.61 | 0.22 | 865 | 36% | 2.34 |
| verkoop-na-2-rode-trendkaarsen | -37.6% | -4.6% | -45.2% | -0.36 | -0.19 | -3.58 | 3398 | 35% | 1.62 |
| 4-plekken | +23.5% | +2.1% | -17.7% | 0.27 | 0.60 | 0.16 | 521 | 35% | 2.12 |
| 5-plekken | +12.8% | +1.2% | -17.4% | 0.17 | 0.57 | -0.02 | 636 | 35% | 2.02 |
| meer-per-aankoop | +51.0% | +4.2% | -22.4% | 0.35 | 0.58 | 0.21 | 1003 | 35% | 2.17 |
| veel-meer-per-aankoop | +182.7% | +11.0% | -18.4% | 0.63 | 0.71 | 0.22 | 955 | 36% | 2.47 |
| rest-in-wereld-etf | +134.1% | +8.9% | -27.5% | 0.56 | 0.94 | 0.43 | 991 | 37% | 2.16 |

### Per periode (rendement)

| Variant | Dec 2016–Dec 2018 | Dec 2018–Dec 2020 | Dec 2020–Dec 2022 | Dec 2022–Dec 2024 | Dec 2024–Dec 2026 |
| --- | --- | --- | --- | --- | --- |
| productie | +2.9% | +24.3% | -0.7% | +23.5% | +19.3% |
| rem-pas-na-5-verliezen | +3.2% | +28.9% | +13.0% | +20.4% | +9.6% |
| regimefilter | +12.9% | +15.9% | -9.1% | +11.7% | +20.6% |
| koop-bij-nieuwe-top | +13.0% | +10.8% | +2.1% | +28.1% | +15.3% |
| verkoop-na-2-rode-trendkaarsen | -3.1% | +1.2% | -14.3% | -23.7% | -1.5% |
| 4-plekken | +2.9% | +19.3% | -14.6% | +9.6% | +8.6% |
| 5-plekken | -2.1% | +11.4% | -9.4% | +7.6% | +6.9% |
| meer-per-aankoop | +6.3% | +18.9% | -8.1% | +16.1% | +13.1% |
| veel-meer-per-aankoop | +31.1% | +41.6% | -2.0% | +40.4% | +12.4% |
| rest-in-wereld-etf | +3.1% | +35.3% | +5.2% | +31.6% | +22.8% |

### Zelf bijsturen op basis van het verleden?

Als de bot elke periode de variant had gekozen die tot dan toe het best was (veel-meer-per-aankoop, veel-meer-per-aankoop, veel-meer-per-aankoop, veel-meer-per-aankoop), was het resultaat over de laatste 4 periodes +119.2%, tegen +81.8% voor gewoon productie houden. Bijsturen hielp hier, maar met zo weinig periodes kan dat toeval zijn.

### Per marktregime (gemiddeld rendement op jaarbasis)

| Variant | dalend-hoog | dalend-laag | dalend-normaal | onbekend-onbekend | stijgend-hoog | stijgend-laag | stijgend-normaal | zijwaarts-hoog | zijwaarts-laag | zijwaarts-normaal |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | -2% (204 d) | -3% (69 d) | +12% (163 d) | -63% (3 d) | +3% (392 d) | +2% (866 d) | +8% (1379 d) | +2% (164 d) | -4% (126 d) | +8% (274 d) |
| rem-pas-na-5-verliezen | -2% (204 d) | +10% (69 d) | +11% (163 d) | -63% (3 d) | +5% (392 d) | +2% (866 d) | +7% (1376 d) | +5% (161 d) | -4% (126 d) | +11% (274 d) |
| regimefilter | -3% (204 d) | +3% (69 d) | +3% (163 d) | -63% (3 d) | +0% (389 d) | +1% (866 d) | +8% (1371 d) | -8% (162 d) | +5% (126 d) | +8% (269 d) |
| koop-bij-nieuwe-top | -7% (199 d) | +7% (69 d) | +17% (163 d) | -63% (3 d) | +15% (392 d) | +3% (866 d) | +4% (1376 d) | +3% (164 d) | -11% (126 d) | +6% (269 d) |
| verkoop-na-2-rode-trendkaarsen | -1% (193 d) | -12% (61 d) | +2% (148 d) | -64% (3 d) | -1% (383 d) | -8% (842 d) | +1% (1340 d) | -1% (151 d) | -4% (124 d) | -9% (266 d) |
| 4-plekken | -2% (204 d) | +0% (68 d) | +7% (159 d) | -46% (3 d) | -1% (387 d) | -2% (859 d) | +5% (1378 d) | +1% (157 d) | -1% (126 d) | +2% (269 d) |
| 5-plekken | -1% (201 d) | +7% (69 d) | +8% (163 d) | -29% (3 d) | -1% (390 d) | -2% (866 d) | +3% (1376 d) | -6% (150 d) | -4% (126 d) | +5% (272 d) |
| meer-per-aankoop | -1% (204 d) | -1% (69 d) | +11% (163 d) | -63% (3 d) | +1% (392 d) | -1% (866 d) | +5% (1379 d) | +6% (164 d) | -4% (126 d) | +11% (274 d) |
| veel-meer-per-aankoop | -2% (204 d) | +14% (69 d) | +13% (163 d) | -68% (3 d) | +7% (392 d) | +4% (866 d) | +10% (1366 d) | +22% (164 d) | -1% (126 d) | +13% (274 d) |
| rest-in-wereld-etf | +24% (204 d) | -6% (69 d) | +25% (163 d) | -63% (3 d) | +6% (390 d) | +1% (866 d) | +9% (1379 d) | -4% (160 d) | -7% (126 d) | +5% (274 d) |

## Trend-agent: lessen uit 10 jaar backtest (productie)

994 afgesloten trades, 37% winst, gemiddeld +0.11 R per trade (mediaan -0.38 R), totaal €7,970, gemiddeld 26 dagen vastgehouden.

### Bevindingen

- Zwakte: RSI bij instap = 70-80: gemiddeld -0.37 R over 47 trades (-0.51 R t.o.v. de rest, t = -3.3). Te testen via instelling `max_rsi_entry`.
- Sterkte: Marktbeweeglijkheid bij instap = normaal: gemiddeld +0.25 R over 489 trades (+0.28 R t.o.v. de rest, t = 2.7). Te testen via instelling `regime_filter`.
- Zwakte: Marktbeweeglijkheid bij instap = laag: gemiddeld -0.10 R over 268 trades (-0.29 R t.o.v. de rest, t = -2.6). Te testen via instelling `regime_filter`.

_Dit zijn hypotheses. Een regel verandert pas na een test op ongeziene data (zie het onderzoeksrapport)._

### Markttrend bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stijgend | 707 | 37% | +0.12 | 5,947 |
| zijwaarts | 175 | 37% | +0.08 | 911 |
| dalend | 105 | 39% | +0.13 | 974 |
| onbekend (te weinig) | 7 | 29% | +0.19 | 139 |

### Marktbeweeglijkheid bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal | 489 | 39% | +0.25 | 7,204 |
| laag | 268 | 32% | -0.10 | 274 |
| hoog | 230 | 41% | +0.05 | 354 |
| onbekend (te weinig) | 7 | 29% | +0.19 | 139 |

### RSI bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 50-60 | 462 | 39% | +0.15 | 4,658 |
| 60-70 | 362 | 37% | +0.11 | 3,077 |
| onder 50 | 123 | 34% | +0.15 | 1,103 |
| 70-80 | 47 | 30% | -0.37 | -868 |

### MACD-histogram bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| negatief | 708 | 35% | +0.12 | 5,713 |
| positief | 286 | 42% | +0.10 | 2,257 |

### Volume t.o.v. normaal

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| hoger (>1,1) | 413 | 41% | +0.17 | 4,109 |
| normaal | 396 | 35% | +0.12 | 3,570 |
| lager (<0,9) | 185 | 34% | -0.02 | 291 |

### Afstand tot SMA200

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 10-25% | 548 | 35% | +0.03 | 1,596 |
| meer dan 25% | 280 | 39% | +0.21 | 4,167 |
| tot 10% | 166 | 40% | +0.21 | 2,208 |

### Beweeglijkheid aandeel (ATR%)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal | 575 | 36% | +0.07 | 2,635 |
| wild (>3%) | 234 | 44% | +0.29 | 4,521 |
| rustig (<1,5%) | 185 | 32% | +0.03 | 815 |

### Uitstapreden (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stop-loss geraakt | 830 | 42% | +0.19 | 10,704 |
| trend gebroken (slot onder 50-daags gemiddelde) | 164 | 15% | -0.30 | -2,734 |

### Houdduur (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| middel | 353 | 26% | -0.35 | -7,050 |
| lang (>30 d) | 349 | 80% | +1.45 | 31,191 |
| kort (<10 d) | 292 | 0% | -0.93 | -16,170 |

### Strategieversie (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| trend-1.1-eaf4f8 | 994 | 37% | +0.11 | 7,970 |

## Trend-agent: lessen uit het oefenen (nepgeld, live)

Live van 2026-10-13 t/m 2026-12-25 (53 handelsdagen): bot -1.26%, wereld-ETF -0.15%, verschil -1.11%.

LET OP: live gemiddeld -0.36 R over 20 trades, duidelijk slechter dan de backtest (+0.11 R). Mogelijk zijn de marktomstandigheden veranderd; overweeg de agent te pauzeren.

20 afgesloten trades, 25% winst, gemiddeld -0.36 R per trade (mediaan -0.40 R), totaal €-329, gemiddeld 20 dagen vastgehouden.

### Bevindingen

- Geen overtuigende verschillen (minimaal 20 trades per groep, verschil ≥ 0.15 R en t ≥ 2.0).

### Markttrend bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stijgend (te weinig) | 17 | 18% | -0.43 | -331 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |

### Marktbeweeglijkheid bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal (te weinig) | 8 | 25% | -0.34 | -121 |
| hoog (te weinig) | 7 | 0% | -0.64 | -215 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| laag (te weinig) | 2 | 50% | -0.02 | 4 |

### RSI bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 60-70 (te weinig) | 8 | 25% | -0.23 | -87 |
| 70-80 (te weinig) | 6 | 17% | -0.50 | -130 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| 50-60 (te weinig) | 3 | 0% | -0.81 | -114 |

### MACD-histogram bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| positief (te weinig) | 10 | 30% | -0.22 | -91 |
| negatief (te weinig) | 7 | 0% | -0.72 | -241 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |

### Volume t.o.v. normaal

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| hoger (>1,1) (te weinig) | 9 | 22% | -0.05 | -26 |
| normaal (te weinig) | 6 | 17% | -0.82 | -221 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| lager (<0,9) (te weinig) | 2 | 0% | -0.95 | -85 |

### Afstand tot SMA200

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 10-25% (te weinig) | 15 | 20% | -0.38 | -258 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| meer dan 25% (te weinig) | 2 | 0% | -0.78 | -73 |

### Beweeglijkheid aandeel (ATR%)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal (te weinig) | 17 | 18% | -0.43 | -331 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |

### Uitstapreden (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stop-loss geraakt (te weinig) | 18 | 22% | -0.40 | -323 |
| trend gebroken (slot onder 50-daags gemiddelde) (te weinig) | 2 | 50% | +0.05 | -5 |

### Houdduur (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| middel (te weinig) | 10 | 20% | -0.30 | -112 |
| kort (<10 d) (te weinig) | 6 | 0% | -1.15 | -323 |
| lang (>30 d) (te weinig) | 4 | 75% | +0.68 | 107 |

### Strategieversie (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| trend-1.1-081d85 (te weinig) | 8 | 25% | -0.34 | -121 |
| trend-1.1-eaf4f8 (te weinig) | 7 | 0% | -0.64 | -215 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| trend-1.1-a0ddd5 (te weinig) | 2 | 50% | -0.02 | 4 |

## Investeerder

Periode 2016-12-26 t/m 2026-12-25. Ontwikkeldeel 2016-12-26 t/m 2023-12-25, holdout 2023-12-26 t/m 2026-12-25. 6 varianten getest tegen productie.

### Uitkomst

- **regimefilter: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.45 vs productie 1.51 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.90 vs 1.07
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -36.7% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.05 vs 1.19
- **satelliet-3-aandelen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.51 vs productie 1.51 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 1.07 vs 1.07
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -38.1% vs -36.7%
    - ✓ Dubbele kosten en slippage: Sharpe 1.19 vs 1.19
- **zonder-crypto: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.57 vs productie 1.51 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.82 vs 1.07
    - ✗ Consistent over periodes: beter in 1 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -34.8% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.04 vs 1.19
- **minder-satelliet: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.47 vs productie 1.51 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 1.04 vs 1.07
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -35.3% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.15 vs 1.19
- **hooguit-1-per-sector: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.38 vs productie 1.51 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 1.08 vs 1.07
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -35.7% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.14 vs 1.19
- **voorzichtig: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.50 vs productie 1.51 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.94 vs 1.07
    - ✗ Consistent over periodes: beter in 1 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -33.9% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.08 vs 1.19

Geen enkele variant is aantoonbaar beter. Productie blijft zoals hij is.

### Cijfers per variant (hele periode, na kosten)

| Variant | Totaal | Per jaar | Grootste daling | Sharpe | Sharpe holdout | Sharpe 2x kosten | Trades | Winst % | Winst/verlies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +733.3% | +23.6% | -36.7% | 1.21 | 1.51 | 1.19 | 291 | 72% | 1.47 |
| regimefilter | +505.9% | +19.7% | -36.7% | 1.08 | 1.45 | 1.05 | 287 | 69% | 1.41 |
| satelliet-3-aandelen | +859.1% | +25.4% | -38.1% | 1.21 | 1.51 | 1.19 | 244 | 73% | 1.34 |
| zonder-crypto | +505.9% | +19.7% | -34.8% | 1.06 | 1.57 | 1.04 | 242 | 72% | 1.53 |
| minder-satelliet | +510.7% | +19.8% | -35.3% | 1.17 | 1.47 | 1.15 | 270 | 69% | 1.88 |
| hooguit-1-per-sector | +557.4% | +20.7% | -35.7% | 1.17 | 1.38 | 1.14 | 335 | 69% | 1.28 |
| voorzichtig | +449.7% | +18.6% | -33.9% | 1.11 | 1.50 | 1.08 | 290 | 68% | 1.64 |

### Per periode (rendement)

| Variant | Dec 2016–Dec 2018 | Dec 2018–Dec 2020 | Dec 2020–Dec 2022 | Dec 2022–Dec 2024 | Dec 2024–Dec 2026 |
| --- | --- | --- | --- | --- | --- |
| productie | +17.6% | +94.1% | +23.9% | +91.2% | +50.1% |
| regimefilter | +17.5% | +48.9% | +26.7% | +85.4% | +43.5% |
| satelliet-3-aandelen | +24.1% | +96.2% | +21.4% | +98.4% | +59.7% |
| zonder-crypto | +2.1% | +80.2% | +8.7% | +84.5% | +59.8% |
| minder-satelliet | +15.4% | +71.7% | +28.1% | +73.8% | +36.8% |
| hooguit-1-per-sector | +16.5% | +79.3% | +25.6% | +92.9% | +27.7% |
| voorzichtig | +8.2% | +70.0% | +20.2% | +73.6% | +41.3% |

### Zelf bijsturen op basis van het verleden?

Als de bot elke periode de variant had gekozen die tot dan toe het best was (satelliet-3-aandelen, satelliet-3-aandelen, productie, hooguit-1-per-sector), was het resultaat over de laatste 4 periodes +481.8%, tegen +590.1% voor gewoon productie houden. Automatisch bijsturen voegde hier dus niets toe.

### Per marktregime (gemiddeld rendement op jaarbasis)

| Variant | dalend-hoog | dalend-laag | dalend-normaal | onbekend-onbekend | stijgend-hoog | stijgend-laag | stijgend-normaal | zijwaarts-hoog | zijwaarts-laag | zijwaarts-normaal |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +59% (147 d) | +18% (51 d) | +65% (117 d) | -74% (3 d) | +22% (286 d) | +19% (612 d) | +18% (990 d) | +2% (119 d) | -5% (90 d) | +30% (194 d) |
| regimefilter | +42% (147 d) | +11% (51 d) | +41% (117 d) | -74% (3 d) | +22% (286 d) | +20% (612 d) | +18% (990 d) | -1% (119 d) | -6% (90 d) | +14% (194 d) |
| satelliet-3-aandelen | +60% (147 d) | +20% (51 d) | +69% (117 d) | -101% (3 d) | +31% (286 d) | +20% (612 d) | +16% (990 d) | +9% (119 d) | +0% (90 d) | +32% (194 d) |
| zonder-crypto | +63% (147 d) | +18% (51 d) | +70% (117 d) | -100% (3 d) | +21% (286 d) | +13% (612 d) | +15% (990 d) | +10% (119 d) | -11% (90 d) | +16% (194 d) |
| minder-satelliet | +58% (147 d) | +20% (51 d) | +57% (117 d) | -63% (3 d) | +14% (286 d) | +18% (612 d) | +15% (990 d) | +3% (119 d) | -9% (90 d) | +22% (194 d) |
| hooguit-1-per-sector | +59% (147 d) | +17% (51 d) | +56% (117 d) | -56% (3 d) | +18% (286 d) | +17% (612 d) | +15% (990 d) | -2% (119 d) | -4% (90 d) | +28% (194 d) |
| voorzichtig | +59% (147 d) | +19% (51 d) | +61% (117 d) | -78% (3 d) | +16% (286 d) | +14% (612 d) | +14% (990 d) | +8% (119 d) | -8% (90 d) | +16% (194 d) |

## Investeerder live (nepgeld)

Van 2026-10-13 t/m 2026-12-25: investeerder -5.13%, wereld-ETF -0.15%, verschil -4.98%.
