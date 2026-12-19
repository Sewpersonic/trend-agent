# Onderzoeksrapport 2026-12-19

Dit rapport test varianten van beide strategieën op echte koersen en kijkt wat de bots leren van hun eigen trades. **Er wordt niets automatisch aangepast.** Een aanbevolen variant gaat pas in productie als jij (of iemand die je vertrouwt) de instelling in de code aanpast; daarna draait de backtest opnieuw en loopt de nieuwe versie eerst weken mee op papier.

> Resultaten uit het verleden zijn geen garantie. De aandelenlijst is in 2026 gekozen (survivorship bias).

## Trend-agent

Periode 2016-12-19 t/m 2026-12-19. Ontwikkeldeel 2016-12-19 t/m 2023-12-19, holdout 2023-12-20 t/m 2026-12-19. 9 varianten getest tegen productie.

### Uitkomst

- **rem-pas-na-5-verliezen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.55 vs productie 0.76 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.39 vs 0.38
    - ✗ Consistent over periodes: beter in 1 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -14.5% vs -14.2%
    - ✗ Dubbele kosten en slippage: Sharpe 0.20 vs 0.30
    - ✓ Genoeg trades: 1019 afgesloten trades (nodig: 30)
- **regimefilter: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.56 vs productie 0.76 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.33 vs 0.38
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -19.6% vs -14.2%
    - ✗ Dubbele kosten en slippage: Sharpe 0.07 vs 0.30
    - ✓ Genoeg trades: 826 afgesloten trades (nodig: 30)
- **koop-bij-nieuwe-top: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.56 vs productie 0.76 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.29 vs 0.38
    - ✗ Consistent over periodes: beter in 1 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -14.1% vs -14.2%
    - ✗ Dubbele kosten en slippage: Sharpe 0.17 vs 0.30
    - ✓ Genoeg trades: 863 afgesloten trades (nodig: 30)
- **verkoop-na-2-rode-trendkaarsen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe -0.53 vs productie 0.76 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe -0.51 vs 0.38
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -49.8% vs -14.2%
    - ✗ Dubbele kosten en slippage: Sharpe -3.50 vs 0.30
    - ✓ Genoeg trades: 3416 afgesloten trades (nodig: 30)
- **4-plekken: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.55 vs productie 0.76 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.11 vs 0.38
    - ✗ Consistent over periodes: beter in 1 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -17.5% vs -14.2%
    - ✗ Dubbele kosten en slippage: Sharpe 0.04 vs 0.30
    - ✓ Genoeg trades: 523 afgesloten trades (nodig: 30)
- **5-plekken: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.34 vs productie 0.76 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe -0.01 vs 0.38
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -17.4% vs -14.2%
    - ✗ Dubbele kosten en slippage: Sharpe 0.03 vs 0.30
    - ✓ Genoeg trades: 640 afgesloten trades (nodig: 30)
- **meer-per-aankoop: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.55 vs productie 0.76 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.26 vs 0.38
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -22.3% vs -14.2%
    - ✗ Dubbele kosten en slippage: Sharpe 0.20 vs 0.30
    - ✓ Genoeg trades: 997 afgesloten trades (nodig: 30)
- **veel-meer-per-aankoop: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.74 vs productie 0.76 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.47 vs 0.38
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -26.6% vs -14.2%
    - ✗ Dubbele kosten en slippage: Sharpe 0.18 vs 0.30
    - ✓ Genoeg trades: 951 afgesloten trades (nodig: 30)
- **rest-in-wereld-etf: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.76 vs productie 0.76 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.46 vs 0.38
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -27.6% vs -14.2%
    - ✗ Dubbele kosten en slippage: Sharpe 0.30 vs 0.30
    - ✓ Genoeg trades: 1008 afgesloten trades (nodig: 30)

Geen enkele variant is aantoonbaar beter. Productie blijft zoals hij is.

### Cijfers per variant (hele periode, na kosten)

| Variant | Totaal | Per jaar | Grootste daling | Sharpe | Sharpe holdout | Sharpe 2x kosten | Trades | Winst % | Winst/verlies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +88.2% | +6.5% | -14.2% | 0.49 | 0.76 | 0.30 | 992 | 37% | 2.18 |
| rem-pas-na-5-verliezen | +73.3% | +5.7% | -14.5% | 0.43 | 0.55 | 0.20 | 1019 | 38% | 2.06 |
| regimefilter | +57.2% | +4.6% | -19.6% | 0.40 | 0.56 | 0.07 | 826 | 36% | 2.20 |
| koop-bij-nieuwe-top | +54.5% | +4.4% | -14.1% | 0.37 | 0.56 | 0.17 | 863 | 37% | 2.12 |
| verkoop-na-2-rode-trendkaarsen | -48.9% | -6.5% | -49.8% | -0.52 | -0.53 | -3.50 | 3416 | 34% | 1.58 |
| 4-plekken | +20.9% | +1.9% | -17.5% | 0.24 | 0.55 | 0.04 | 523 | 37% | 2.00 |
| 5-plekken | +5.8% | +0.6% | -17.4% | 0.10 | 0.34 | 0.03 | 640 | 34% | 2.00 |
| meer-per-aankoop | +49.2% | +4.1% | -22.3% | 0.34 | 0.55 | 0.20 | 997 | 36% | 2.11 |
| veel-meer-per-aankoop | +145.5% | +9.4% | -26.6% | 0.55 | 0.74 | 0.18 | 951 | 34% | 2.59 |
| rest-in-wereld-etf | +127.1% | +8.5% | -27.6% | 0.54 | 0.76 | 0.30 | 1008 | 37% | 2.17 |

### Per periode (rendement)

| Variant | Dec 2016–Dec 2018 | Dec 2018–Dec 2020 | Dec 2020–Dec 2022 | Dec 2022–Dec 2024 | Dec 2024–Dec 2026 |
| --- | --- | --- | --- | --- | --- |
| productie | +9.1% | +22.6% | -2.0% | +28.6% | +14.0% |
| rem-pas-na-5-verliezen | +5.5% | +18.8% | +11.8% | +17.7% | +8.2% |
| regimefilter | +18.9% | +14.8% | -9.0% | +10.3% | +17.1% |
| koop-bij-nieuwe-top | +1.5% | +8.8% | +0.2% | +27.5% | +11.7% |
| verkoop-na-2-rode-trendkaarsen | -12.2% | +0.4% | -14.0% | -23.3% | -9.9% |
| 4-plekken | +4.1% | +17.6% | -14.9% | +10.3% | +7.4% |
| 5-plekken | -0.3% | +10.7% | -10.0% | +9.3% | -0.2% |
| meer-per-aankoop | +7.4% | +15.6% | -6.3% | +18.5% | +11.7% |
| veel-meer-per-aankoop | +31.6% | +24.3% | -7.5% | +47.0% | +14.7% |
| rest-in-wereld-etf | +12.2% | +29.0% | +4.8% | +29.0% | +18.8% |

### Zelf bijsturen op basis van het verleden?

Als de bot elke periode de variant had gekozen die tot dan toe het best was (veel-meer-per-aankoop, veel-meer-per-aankoop, rest-in-wereld-etf, veel-meer-per-aankoop), was het resultaat over de laatste 4 periodes +70.1%, tegen +76.1% voor gewoon productie houden. Automatisch bijsturen voegde hier dus niets toe.

### Per marktregime (gemiddeld rendement op jaarbasis)

| Variant | dalend-hoog | dalend-laag | dalend-normaal | onbekend-onbekend | stijgend-hoog | stijgend-laag | stijgend-normaal | zijwaarts-hoog | zijwaarts-laag | zijwaarts-normaal |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | -2% (204 d) | -4% (69 d) | +12% (163 d) | +46% (3 d) | +4% (385 d) | +0% (866 d) | +8% (1386 d) | +2% (162 d) | +8% (126 d) | +9% (274 d) |
| rem-pas-na-5-verliezen | -4% (204 d) | +7% (69 d) | +11% (163 d) | +46% (3 d) | +3% (384 d) | +3% (866 d) | +5% (1383 d) | +3% (158 d) | -3% (126 d) | +10% (274 d) |
| regimefilter | -2% (204 d) | +3% (69 d) | +4% (163 d) | +46% (3 d) | -0% (376 d) | +2% (866 d) | +7% (1381 d) | -8% (159 d) | +2% (126 d) | +8% (269 d) |
| koop-bij-nieuwe-top | -7% (199 d) | +8% (69 d) | +16% (163 d) | +3% (3 d) | +15% (384 d) | +1% (866 d) | +3% (1386 d) | +3% (161 d) | -12% (126 d) | +4% (269 d) |
| verkoop-na-2-rode-trendkaarsen | -1% (199 d) | -17% (61 d) | +10% (154 d) | +25% (3 d) | -8% (378 d) | -9% (845 d) | +0% (1344 d) | +3% (153 d) | -11% (125 d) | -15% (264 d) |
| 4-plekken | -3% (204 d) | +0% (68 d) | +5% (159 d) | +25% (3 d) | -2% (380 d) | -2% (863 d) | +5% (1385 d) | +1% (155 d) | -5% (126 d) | +5% (273 d) |
| 5-plekken | -0% (201 d) | +8% (69 d) | +5% (163 d) | +10% (3 d) | -2% (385 d) | -2% (866 d) | +3% (1383 d) | -6% (154 d) | -1% (126 d) | +3% (272 d) |
| meer-per-aankoop | -3% (204 d) | -0% (69 d) | +13% (163 d) | +26% (3 d) | -1% (384 d) | -1% (866 d) | +6% (1383 d) | +7% (161 d) | -1% (126 d) | +11% (274 d) |
| veel-meer-per-aankoop | +0% (204 d) | +14% (69 d) | +10% (163 d) | +46% (3 d) | +4% (382 d) | +2% (866 d) | +11% (1381 d) | +14% (160 d) | -3% (126 d) | +9% (272 d) |
| rest-in-wereld-etf | +24% (204 d) | -6% (69 d) | +28% (163 d) | +46% (3 d) | +3% (384 d) | +1% (866 d) | +8% (1386 d) | -1% (161 d) | -2% (126 d) | +6% (274 d) |

## Trend-agent: lessen uit 10 jaar backtest (productie)

992 afgesloten trades, 37% winst, gemiddeld +0.13 R per trade (mediaan -0.36 R), totaal €8,566, gemiddeld 26 dagen vastgehouden.

### Bevindingen

- Sterkte: Marktbeweeglijkheid bij instap = normaal: gemiddeld +0.27 R over 505 trades (+0.28 R t.o.v. de rest, t = 2.7). Te testen via instelling `regime_filter`.
- Zwakte: RSI bij instap = 70-80: gemiddeld -0.27 R over 45 trades (-0.42 R t.o.v. de rest, t = -2.4). Te testen via instelling `max_rsi_entry`.
- Zwakte: Marktbeweeglijkheid bij instap = laag: gemiddeld -0.08 R over 247 trades (-0.28 R t.o.v. de rest, t = -2.3). Te testen via instelling `regime_filter`.

_Dit zijn hypotheses. Een regel verandert pas na een test op ongeziene data (zie het onderzoeksrapport)._

### Markttrend bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stijgend | 709 | 36% | +0.11 | 5,476 |
| zijwaarts | 165 | 40% | +0.17 | 1,738 |
| dalend | 110 | 41% | +0.20 | 1,365 |
| onbekend (te weinig) | 8 | 38% | -0.04 | -13 |

### Marktbeweeglijkheid bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal | 505 | 39% | +0.27 | 7,966 |
| laag | 247 | 30% | -0.08 | 161 |
| hoog | 232 | 42% | +0.06 | 452 |
| onbekend (te weinig) | 8 | 38% | -0.04 | -13 |

### RSI bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 50-60 | 456 | 40% | +0.19 | 5,236 |
| 60-70 | 362 | 38% | +0.13 | 3,376 |
| onder 50 | 129 | 29% | +0.06 | 711 |
| 70-80 | 45 | 29% | -0.27 | -757 |

### MACD-histogram bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| negatief | 711 | 36% | +0.16 | 7,538 |
| positief | 281 | 40% | +0.06 | 1,027 |

### Volume t.o.v. normaal

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| hoger (>1,1) | 405 | 40% | +0.19 | 4,619 |
| normaal | 397 | 35% | +0.08 | 2,211 |
| lager (<0,9) | 190 | 36% | +0.09 | 1,735 |

### Afstand tot SMA200

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 10-25% | 544 | 36% | +0.10 | 3,191 |
| meer dan 25% | 285 | 37% | +0.14 | 3,155 |
| tot 10% | 163 | 40% | +0.21 | 2,219 |

### Beweeglijkheid aandeel (ATR%)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal | 590 | 35% | +0.09 | 3,353 |
| wild (>3%) | 218 | 43% | +0.22 | 3,395 |
| rustig (<1,5%) | 184 | 38% | +0.16 | 1,818 |

### Uitstapreden (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stop-loss geraakt | 825 | 42% | +0.22 | 11,404 |
| trend gebroken (slot onder 50-daags gemiddelde) | 167 | 15% | -0.32 | -2,838 |

### Houdduur (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| middel | 347 | 27% | -0.30 | -6,562 |
| lang (>30 d) | 346 | 79% | +1.47 | 31,917 |
| kort (<10 d) | 299 | 0% | -0.92 | -16,789 |

### Strategieversie (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| trend-1.1-eaf4f8 | 992 | 37% | +0.13 | 8,566 |

## Trend-agent: lessen uit het oefenen (nepgeld, live)

Live van 2026-10-13 t/m 2026-12-18 (48 handelsdagen): bot -2.90%, wereld-ETF -1.65%, verschil -1.25%.

LET OP: live gemiddeld -0.36 R over 20 trades, duidelijk slechter dan de backtest (+0.13 R). Mogelijk zijn de marktomstandigheden veranderd; overweeg de agent te pauzeren.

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

Periode 2016-12-19 t/m 2026-12-18. Ontwikkeldeel 2016-12-19 t/m 2023-12-18, holdout 2023-12-19 t/m 2026-12-18. 6 varianten getest tegen productie.

### Uitkomst

- **regimefilter: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.41 vs productie 1.48 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.92 vs 1.08
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -36.7% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.05 vs 1.19
- **satelliet-3-aandelen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.47 vs productie 1.48 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 1.09 vs 1.08
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -38.1% vs -36.7%
    - ✓ Dubbele kosten en slippage: Sharpe 1.19 vs 1.19
- **zonder-crypto: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.53 vs productie 1.48 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.83 vs 1.08
    - ✗ Consistent over periodes: beter in 1 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -34.8% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.03 vs 1.19
- **minder-satelliet: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.42 vs productie 1.48 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 1.05 vs 1.08
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -35.3% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.14 vs 1.19
- **hooguit-1-per-sector: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.33 vs productie 1.48 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 1.09 vs 1.08
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -35.7% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.14 vs 1.19
- **voorzichtig: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.45 vs productie 1.48 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.95 vs 1.08
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -33.9% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.07 vs 1.19

Geen enkele variant is aantoonbaar beter. Productie blijft zoals hij is.

### Cijfers per variant (hele periode, na kosten)

| Variant | Totaal | Per jaar | Grootste daling | Sharpe | Sharpe holdout | Sharpe 2x kosten | Trades | Winst % | Winst/verlies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +728.5% | +23.6% | -36.7% | 1.21 | 1.48 | 1.19 | 294 | 72% | 1.45 |
| regimefilter | +502.4% | +19.7% | -36.7% | 1.08 | 1.41 | 1.05 | 292 | 70% | 1.36 |
| satelliet-3-aandelen | +860.7% | +25.4% | -38.1% | 1.21 | 1.47 | 1.19 | 246 | 74% | 1.32 |
| zonder-crypto | +496.6% | +19.6% | -34.8% | 1.05 | 1.53 | 1.03 | 244 | 73% | 1.49 |
| minder-satelliet | +503.6% | +19.7% | -35.3% | 1.16 | 1.42 | 1.14 | 273 | 69% | 1.84 |
| hooguit-1-per-sector | +553.5% | +20.7% | -35.7% | 1.16 | 1.33 | 1.14 | 339 | 69% | 1.25 |
| voorzichtig | +441.6% | +18.4% | -33.9% | 1.10 | 1.45 | 1.07 | 292 | 68% | 1.62 |

### Per periode (rendement)

| Variant | Dec 2016–Dec 2018 | Dec 2018–Dec 2020 | Dec 2020–Dec 2022 | Dec 2022–Dec 2024 | Dec 2024–Dec 2026 |
| --- | --- | --- | --- | --- | --- |
| productie | +27.4% | +84.9% | +23.7% | +90.2% | +50.7% |
| regimefilter | +27.3% | +41.9% | +26.6% | +84.2% | +44.1% |
| satelliet-3-aandelen | +35.8% | +84.8% | +22.2% | +96.8% | +60.0% |
| zonder-crypto | +11.2% | +69.6% | +8.5% | +83.3% | +60.5% |
| minder-satelliet | +23.4% | +63.6% | +28.0% | +75.1% | +35.3% |
| hooguit-1-per-sector | +26.2% | +70.2% | +25.9% | +92.7% | +26.9% |
| voorzichtig | +16.7% | +61.1% | +19.8% | +73.4% | +40.4% |

### Zelf bijsturen op basis van het verleden?

Als de bot elke periode de variant had gekozen die tot dan toe het best was (satelliet-3-aandelen, satelliet-3-aandelen, satelliet-3-aandelen, hooguit-1-per-sector), was het resultaat over de laatste 4 periodes +464.0%, tegen +555.5% voor gewoon productie houden. Automatisch bijsturen voegde hier dus niets toe.

### Per marktregime (gemiddeld rendement op jaarbasis)

| Variant | dalend-hoog | dalend-laag | dalend-normaal | onbekend-onbekend | stijgend-hoog | stijgend-laag | stijgend-normaal | zijwaarts-hoog | zijwaarts-laag | zijwaarts-normaal |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +58% (147 d) | +18% (51 d) | +65% (117 d) | +29% (3 d) | +20% (281 d) | +19% (612 d) | +18% (995 d) | +2% (119 d) | -5% (90 d) | +30% (194 d) |
| regimefilter | +42% (147 d) | +11% (51 d) | +41% (117 d) | +29% (3 d) | +20% (281 d) | +20% (612 d) | +18% (995 d) | -1% (119 d) | -6% (90 d) | +14% (194 d) |
| satelliet-3-aandelen | +60% (147 d) | +20% (51 d) | +69% (117 d) | +36% (3 d) | +29% (281 d) | +20% (612 d) | +16% (995 d) | +9% (119 d) | +0% (90 d) | +32% (194 d) |
| zonder-crypto | +63% (147 d) | +18% (51 d) | +70% (117 d) | -12% (3 d) | +19% (281 d) | +13% (612 d) | +14% (995 d) | +10% (119 d) | -11% (90 d) | +16% (194 d) |
| minder-satelliet | +58% (147 d) | +20% (51 d) | +57% (117 d) | +26% (3 d) | +11% (281 d) | +18% (612 d) | +15% (995 d) | +3% (119 d) | -9% (90 d) | +22% (194 d) |
| hooguit-1-per-sector | +59% (147 d) | +17% (51 d) | +55% (117 d) | +40% (3 d) | +16% (281 d) | +17% (612 d) | +15% (995 d) | -2% (119 d) | -4% (90 d) | +28% (194 d) |
| voorzichtig | +59% (147 d) | +18% (51 d) | +61% (117 d) | +6% (3 d) | +14% (281 d) | +14% (612 d) | +14% (995 d) | +8% (119 d) | -9% (90 d) | +16% (194 d) |

## Investeerder live (nepgeld)

Van 2026-10-13 t/m 2026-12-18: investeerder -6.16%, wereld-ETF -1.65%, verschil -4.51%.
