# Onderzoeksrapport 2026-12-05

Dit rapport test varianten van beide strategieën op echte koersen en kijkt wat de bots leren van hun eigen trades. **Er wordt niets automatisch aangepast.** Een aanbevolen variant gaat pas in productie als jij (of iemand die je vertrouwt) de instelling in de code aanpast; daarna draait de backtest opnieuw en loopt de nieuwe versie eerst weken mee op papier.

> Resultaten uit het verleden zijn geen garantie. De aandelenlijst is in 2026 gekozen (survivorship bias).

## Trend-agent

Periode 2016-12-05 t/m 2026-12-05. Ontwikkeldeel 2016-12-05 t/m 2023-12-05, holdout 2023-12-06 t/m 2026-12-05. 9 varianten getest tegen productie.

### Uitkomst

- **rem-pas-na-5-verliezen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.58 vs productie 0.68 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.48 vs 0.37
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -15.2% vs -14.4%
    - ✗ Dubbele kosten en slippage: Sharpe 0.33 vs 0.42
    - ✓ Genoeg trades: 1010 afgesloten trades (nodig: 30)
- **regimefilter: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.51 vs productie 0.68 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.20 vs 0.37
    - ✗ Consistent over periodes: beter in 1 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -19.5% vs -14.4%
    - ✗ Dubbele kosten en slippage: Sharpe 0.18 vs 0.42
    - ✓ Genoeg trades: 846 afgesloten trades (nodig: 30)
- **koop-bij-nieuwe-top: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.63 vs productie 0.68 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.54 vs 0.37
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -14.1% vs -14.4%
    - ✗ Dubbele kosten en slippage: Sharpe 0.23 vs 0.42
    - ✓ Genoeg trades: 852 afgesloten trades (nodig: 30)
- **verkoop-na-2-rode-trendkaarsen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe -0.43 vs productie 0.68 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe -0.44 vs 0.37
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -49.1% vs -14.4%
    - ✗ Dubbele kosten en slippage: Sharpe -3.61 vs 0.42
    - ✓ Genoeg trades: 3402 afgesloten trades (nodig: 30)
- **4-plekken: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.64 vs productie 0.68 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.15 vs 0.37
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -17.8% vs -14.4%
    - ✗ Dubbele kosten en slippage: Sharpe 0.09 vs 0.42
    - ✓ Genoeg trades: 516 afgesloten trades (nodig: 30)
- **5-plekken: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.40 vs productie 0.68 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe -0.03 vs 0.37
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -17.9% vs -14.4%
    - ✗ Dubbele kosten en slippage: Sharpe -0.02 vs 0.42
    - ✓ Genoeg trades: 634 afgesloten trades (nodig: 30)
- **meer-per-aankoop: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.76 vs productie 0.68 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.22 vs 0.37
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -14.4% vs -14.4%
    - ✗ Dubbele kosten en slippage: Sharpe 0.18 vs 0.42
    - ✓ Genoeg trades: 969 afgesloten trades (nodig: 30)
- **veel-meer-per-aankoop: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 0.72 vs productie 0.68 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.53 vs 0.37
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -21.5% vs -14.4%
    - ✗ Dubbele kosten en slippage: Sharpe 0.36 vs 0.42
    - ✓ Genoeg trades: 931 afgesloten trades (nodig: 30)
- **rest-in-wereld-etf: NIET AANBEVOLEN**
    - ✓ Holdout (ongeziene laatste 30%): Sharpe 0.94 vs productie 0.68 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 0.45 vs 0.37
    - ✓ Consistent over periodes: beter in 4 van 5 periodes (nodig: 60%)
    - ✗ Grootste daling: -27.6% vs -14.4%
    - ✓ Dubbele kosten en slippage: Sharpe 0.43 vs 0.42
    - ✓ Genoeg trades: 993 afgesloten trades (nodig: 30)

Geen enkele variant is aantoonbaar beter. Productie blijft zoals hij is.

### Cijfers per variant (hele periode, na kosten)

| Variant | Totaal | Per jaar | Grootste daling | Sharpe | Sharpe holdout | Sharpe 2x kosten | Trades | Winst % | Winst/verlies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +81.1% | +6.1% | -14.4% | 0.47 | 0.68 | 0.42 | 1006 | 36% | 2.22 |
| rem-pas-na-5-verliezen | +95.3% | +6.9% | -15.2% | 0.51 | 0.58 | 0.33 | 1010 | 38% | 2.13 |
| regimefilter | +38.9% | +3.3% | -19.5% | 0.30 | 0.51 | 0.18 | 846 | 34% | 2.27 |
| koop-bij-nieuwe-top | +103.1% | +7.3% | -14.1% | 0.57 | 0.63 | 0.23 | 852 | 37% | 2.27 |
| verkoop-na-2-rode-trendkaarsen | -43.1% | -5.5% | -49.1% | -0.43 | -0.43 | -3.61 | 3402 | 35% | 1.58 |
| 4-plekken | +27.7% | +2.5% | -17.8% | 0.31 | 0.64 | 0.09 | 516 | 37% | 2.01 |
| 5-plekken | +6.4% | +0.6% | -17.9% | 0.10 | 0.40 | -0.02 | 634 | 34% | 1.99 |
| meer-per-aankoop | +58.1% | +4.7% | -14.4% | 0.39 | 0.76 | 0.18 | 969 | 37% | 2.07 |
| veel-meer-per-aankoop | +160.1% | +10.0% | -21.5% | 0.59 | 0.72 | 0.36 | 931 | 35% | 2.42 |
| rest-in-wereld-etf | +150.4% | +9.6% | -27.6% | 0.59 | 0.94 | 0.43 | 993 | 37% | 2.18 |

### Per periode (rendement)

| Variant | Dec 2016–Dec 2018 | Dec 2018–Dec 2020 | Dec 2020–Dec 2022 | Dec 2022–Dec 2024 | Dec 2024–Dec 2026 |
| --- | --- | --- | --- | --- | --- |
| productie | +9.0% | +18.3% | +0.3% | +19.4% | +16.5% |
| rem-pas-na-5-verliezen | +11.8% | +21.4% | +13.4% | +16.4% | +9.4% |
| regimefilter | +14.4% | +6.9% | -6.9% | +9.5% | +11.9% |
| koop-bij-nieuwe-top | +22.6% | +5.5% | +8.2% | +26.4% | +15.0% |
| verkoop-na-2-rode-trendkaarsen | -9.1% | +1.3% | -8.2% | -28.3% | -5.8% |
| 4-plekken | +8.3% | +16.0% | -14.8% | +9.0% | +9.6% |
| 5-plekken | +0.0% | +10.2% | -13.0% | +8.1% | +2.5% |
| meer-per-aankoop | +3.3% | +17.3% | -6.9% | +15.2% | +20.8% |
| veel-meer-per-aankoop | +48.3% | +29.7% | -5.7% | +30.7% | +9.3% |
| rest-in-wereld-etf | +15.0% | +24.3% | +7.4% | +24.2% | +30.4% |

### Zelf bijsturen op basis van het verleden?

Als de bot elke periode de variant had gekozen die tot dan toe het best was (veel-meer-per-aankoop, veel-meer-per-aankoop, veel-meer-per-aankoop, veel-meer-per-aankoop), was het resultaat over de laatste 4 periodes +74.6%, tegen +65.0% voor gewoon productie houden. Bijsturen hielp hier, maar met zo weinig periodes kan dat toeval zijn.

### Per marktregime (gemiddeld rendement op jaarbasis)

| Variant | dalend-hoog | dalend-laag | dalend-normaal | onbekend-onbekend | stijgend-hoog | stijgend-laag | stijgend-normaal | zijwaarts-hoog | zijwaarts-laag | zijwaarts-normaal |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | -1% (204 d) | -4% (69 d) | +11% (163 d) | +162% (3 d) | +4% (371 d) | +0% (873 d) | +8% (1393 d) | +1% (161 d) | -4% (126 d) | +7% (274 d) |
| rem-pas-na-5-verliezen | -3% (204 d) | +6% (69 d) | +10% (163 d) | +162% (3 d) | +6% (371 d) | +5% (873 d) | +6% (1390 d) | +4% (158 d) | -7% (126 d) | +9% (274 d) |
| regimefilter | -3% (204 d) | +3% (69 d) | +2% (163 d) | +162% (3 d) | -1% (366 d) | -0% (873 d) | +6% (1385 d) | -8% (159 d) | +5% (126 d) | +7% (269 d) |
| koop-bij-nieuwe-top | -6% (199 d) | +8% (69 d) | +18% (163 d) | +232% (3 d) | +16% (371 d) | +2% (873 d) | +5% (1390 d) | +4% (161 d) | -8% (126 d) | +8% (269 d) |
| verkoop-na-2-rode-trendkaarsen | +2% (199 d) | -15% (61 d) | +3% (152 d) | +81% (3 d) | -4% (364 d) | -8% (847 d) | +0% (1346 d) | -2% (151 d) | -11% (124 d) | -12% (266 d) |
| 4-plekken | -3% (204 d) | +0% (68 d) | +5% (159 d) | +16% (3 d) | +0% (366 d) | -1% (870 d) | +5% (1392 d) | +1% (154 d) | -5% (126 d) | +5% (273 d) |
| 5-plekken | +0% (204 d) | +6% (69 d) | +5% (163 d) | +12% (3 d) | -2% (368 d) | -2% (873 d) | +2% (1388 d) | -3% (156 d) | -2% (126 d) | +3% (272 d) |
| meer-per-aankoop | -2% (204 d) | -2% (69 d) | +10% (163 d) | +80% (3 d) | +2% (371 d) | +1% (873 d) | +4% (1393 d) | +10% (161 d) | -2% (126 d) | +10% (274 d) |
| veel-meer-per-aankoop | -1% (204 d) | +13% (69 d) | +14% (163 d) | +148% (3 d) | +9% (371 d) | +6% (873 d) | +9% (1388 d) | +8% (161 d) | -3% (126 d) | +9% (272 d) |
| rest-in-wereld-etf | +24% (204 d) | -6% (69 d) | +24% (163 d) | +182% (3 d) | +8% (369 d) | +2% (873 d) | +8% (1393 d) | -1% (161 d) | +6% (126 d) | +5% (274 d) |

## Trend-agent: lessen uit 10 jaar backtest (productie)

1006 afgesloten trades, 36% winst, gemiddeld +0.08 R per trade (mediaan -0.40 R), totaal €7,391, gemiddeld 26 dagen vastgehouden.

### Bevindingen

- Zwakte: Marktbeweeglijkheid bij instap = laag: gemiddeld -0.18 R over 278 trades (-0.36 R t.o.v. de rest, t = -3.2). Te testen via instelling `regime_filter`.
- Sterkte: Marktbeweeglijkheid bij instap = normaal: gemiddeld +0.19 R over 501 trades (+0.23 R t.o.v. de rest, t = 2.2). Te testen via instelling `regime_filter`.

_Dit zijn hypotheses. Een regel verandert pas na een test op ongeziene data (zie het onderzoeksrapport)._

### Markttrend bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stijgend | 711 | 35% | +0.06 | 4,518 |
| zijwaarts | 181 | 36% | +0.02 | 1,213 |
| dalend | 106 | 40% | +0.18 | 1,160 |
| onbekend (te weinig) | 8 | 75% | +1.24 | 501 |

### Marktbeweeglijkheid bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal | 501 | 37% | +0.19 | 6,733 |
| laag | 278 | 28% | -0.18 | -873 |
| hoog | 219 | 43% | +0.10 | 1,030 |
| onbekend (te weinig) | 8 | 75% | +1.24 | 501 |

### RSI bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 50-60 | 464 | 38% | +0.11 | 4,727 |
| 60-70 | 373 | 36% | +0.05 | 2,029 |
| onder 50 | 128 | 29% | +0.13 | 1,136 |
| 70-80 | 41 | 32% | -0.21 | -501 |

### MACD-histogram bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| negatief | 722 | 34% | +0.10 | 6,562 |
| positief | 284 | 42% | +0.03 | 829 |

### Volume t.o.v. normaal

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal | 413 | 34% | +0.02 | 2,194 |
| hoger (>1,1) | 404 | 41% | +0.18 | 4,668 |
| lager (<0,9) | 189 | 32% | -0.01 | 529 |

### Afstand tot SMA200

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 10-25% | 546 | 35% | +0.02 | 2,162 |
| meer dan 25% | 286 | 37% | +0.16 | 3,277 |
| tot 10% | 174 | 38% | +0.13 | 1,952 |

### Beweeglijkheid aandeel (ATR%)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal | 583 | 36% | +0.07 | 3,248 |
| wild (>3%) | 229 | 42% | +0.22 | 3,312 |
| rustig (<1,5%) | 194 | 31% | -0.06 | 831 |

### Uitstapreden (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stop-loss geraakt | 831 | 41% | +0.17 | 10,458 |
| trend gebroken (slot onder 50-daags gemiddelde) | 175 | 14% | -0.35 | -3,067 |

### Houdduur (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| middel | 356 | 26% | -0.35 | -7,044 |
| lang (>30 d) | 342 | 80% | +1.44 | 30,771 |
| kort (<10 d) | 308 | 0% | -0.93 | -16,337 |

### Strategieversie (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| trend-1.1-eaf4f8 | 1006 | 36% | +0.08 | 7,391 |

## Trend-agent: lessen uit het oefenen (nepgeld, live)

Live van 2026-10-13 t/m 2026-12-04 (38 handelsdagen): bot +0.74%, wereld-ETF -1.90%, verschil +2.63%.

Live pas 10 afgesloten trades (gemiddeld -0.47 R); vanaf 20 trades is een vergelijking met de backtest (+0.08 R) zinvol.

10 afgesloten trades, 30% winst, gemiddeld -0.47 R per trade (mediaan -0.52 R), totaal €-205, gemiddeld 18 dagen vastgehouden.

### Bevindingen

- Geen overtuigende verschillen (minimaal 20 trades per groep, verschil ≥ 0.15 R en t ≥ 2.0).

### Markttrend bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stijgend (te weinig) | 7 | 14% | -0.69 | -208 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |

### Marktbeweeglijkheid bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal (te weinig) | 6 | 17% | -0.72 | -201 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| laag (te weinig) | 1 | 0% | -0.49 | -7 |

### RSI bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| 70-80 (te weinig) | 3 | 0% | -0.80 | -91 |
| 60-70 (te weinig) | 3 | 33% | -0.46 | -69 |
| 50-60 (te weinig) | 1 | 0% | -1.04 | -47 |

### MACD-histogram bij instap

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| positief (te weinig) | 6 | 17% | -0.63 | -161 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| negatief (te weinig) | 1 | 0% | -1.04 | -47 |

### Volume t.o.v. normaal

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal (te weinig) | 4 | 25% | -0.71 | -119 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| lager (<0,9) (te weinig) | 2 | 0% | -0.95 | -85 |
| hoger (>1,1) (te weinig) | 1 | 0% | -0.09 | -4 |

### Afstand tot SMA200

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| 10-25% (te weinig) | 6 | 17% | -0.71 | -182 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| meer dan 25% (te weinig) | 1 | 0% | -0.54 | -26 |

### Beweeglijkheid aandeel (ATR%)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| normaal (te weinig) | 7 | 14% | -0.69 | -208 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |

### Uitstapreden (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| stop-loss geraakt (te weinig) | 10 | 30% | -0.47 | -205 |

### Houdduur (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| middel (te weinig) | 6 | 33% | -0.27 | -46 |
| kort (<10 d) (te weinig) | 3 | 0% | -1.26 | -174 |
| lang (>30 d) (te weinig) | 1 | 100% | +0.69 | 15 |

### Strategieversie (uitkomst, ter informatie)

| Groep | Trades | Winst | Gem. R | Totaal € |
| --- | --- | --- | --- | --- |
| trend-1.1-081d85 (te weinig) | 6 | 17% | -0.72 | -201 |
| onbekend (te weinig) | 3 | 67% | +0.04 | 2 |
| trend-1.1-a0ddd5 (te weinig) | 1 | 0% | -0.49 | -7 |

## Investeerder

Periode 2016-12-05 t/m 2026-12-04. Ontwikkeldeel 2016-12-05 t/m 2023-12-04, holdout 2023-12-05 t/m 2026-12-04. 6 varianten getest tegen productie.

### Uitkomst

- **regimefilter: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.45 vs productie 1.51 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.92 vs 1.09
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -36.7% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.07 vs 1.21
- **satelliet-3-aandelen: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.50 vs productie 1.51 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 1.08 vs 1.09
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -38.1% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.20 vs 1.21
- **zonder-crypto: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.59 vs productie 1.51 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.83 vs 1.09
    - ✗ Consistent over periodes: beter in 1 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -34.8% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.05 vs 1.21
- **minder-satelliet: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.48 vs productie 1.51 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 1.06 vs 1.09
    - ✗ Consistent over periodes: beter in 2 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -35.3% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.17 vs 1.21
- **hooguit-1-per-sector: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.38 vs productie 1.51 (nodig: +0.10)
    - ✓ Ontwikkeldeel (eerste 70%): Sharpe 1.10 vs 1.09
    - ✓ Consistent over periodes: beter in 3 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -35.7% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.17 vs 1.21
- **voorzichtig: NIET AANBEVOLEN**
    - ✗ Holdout (ongeziene laatste 30%): Sharpe 1.52 vs productie 1.51 (nodig: +0.10)
    - ✗ Ontwikkeldeel (eerste 70%): Sharpe 0.96 vs 1.09
    - ✗ Consistent over periodes: beter in 0 van 5 periodes (nodig: 60%)
    - ✓ Grootste daling: -33.9% vs -36.7%
    - ✗ Dubbele kosten en slippage: Sharpe 1.10 vs 1.21

Geen enkele variant is aantoonbaar beter. Productie blijft zoals hij is.

### Cijfers per variant (hele periode, na kosten)

| Variant | Totaal | Per jaar | Grootste daling | Sharpe | Sharpe holdout | Sharpe 2x kosten | Trades | Winst % | Winst/verlies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +756.7% | +24.0% | -36.7% | 1.23 | 1.51 | 1.21 | 297 | 72% | 1.43 |
| regimefilter | +522.8% | +20.1% | -36.7% | 1.10 | 1.45 | 1.07 | 293 | 71% | 1.31 |
| satelliet-3-aandelen | +879.8% | +25.6% | -38.1% | 1.22 | 1.50 | 1.20 | 246 | 73% | 1.35 |
| zonder-crypto | +516.7% | +20.0% | -34.8% | 1.07 | 1.59 | 1.05 | 246 | 72% | 1.51 |
| minder-satelliet | +530.0% | +20.2% | -35.3% | 1.19 | 1.48 | 1.17 | 274 | 69% | 1.82 |
| hooguit-1-per-sector | +582.5% | +21.2% | -35.7% | 1.19 | 1.38 | 1.17 | 338 | 70% | 1.19 |
| voorzichtig | +466.3% | +18.9% | -33.9% | 1.13 | 1.52 | 1.10 | 295 | 68% | 1.64 |

### Per periode (rendement)

| Variant | Dec 2016–Dec 2018 | Dec 2018–Dec 2020 | Dec 2020–Dec 2022 | Dec 2022–Dec 2024 | Dec 2024–Dec 2026 |
| --- | --- | --- | --- | --- | --- |
| productie | +40.6% | +67.3% | +35.2% | +84.2% | +49.6% |
| regimefilter | +40.6% | +28.1% | +38.6% | +78.5% | +43.1% |
| satelliet-3-aandelen | +48.7% | +67.6% | +33.2% | +92.6% | +55.3% |
| zonder-crypto | +23.3% | +54.5% | +17.1% | +76.3% | +59.7% |
| minder-satelliet | +36.8% | +50.9% | +38.4% | +68.8% | +34.4% |
| hooguit-1-per-sector | +38.7% | +55.0% | +38.3% | +87.9% | +24.3% |
| voorzichtig | +29.6% | +48.0% | +29.7% | +66.9% | +39.8% |

### Zelf bijsturen op basis van het verleden?

Als de bot elke periode de variant had gekozen die tot dan toe het best was (satelliet-3-aandelen, satelliet-3-aandelen, productie, hooguit-1-per-sector), was het resultaat over de laatste 4 periodes +410.9%, tegen +523.2% voor gewoon productie houden. Automatisch bijsturen voegde hier dus niets toe.

### Per marktregime (gemiddeld rendement op jaarbasis)

| Variant | dalend-hoog | dalend-laag | dalend-normaal | onbekend-onbekend | stijgend-hoog | stijgend-laag | stijgend-normaal | zijwaarts-hoog | zijwaarts-laag | zijwaarts-normaal |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| productie | +59% (147 d) | +18% (51 d) | +65% (117 d) | +236% (3 d) | +21% (271 d) | +20% (617 d) | +18% (1000 d) | +2% (119 d) | -5% (90 d) | +30% (194 d) |
| regimefilter | +42% (147 d) | +11% (51 d) | +41% (117 d) | +236% (3 d) | +21% (271 d) | +20% (617 d) | +17% (1000 d) | -1% (119 d) | -6% (90 d) | +14% (194 d) |
| satelliet-3-aandelen | +60% (147 d) | +20% (51 d) | +69% (117 d) | +225% (3 d) | +29% (271 d) | +21% (617 d) | +16% (1000 d) | +10% (119 d) | +0% (90 d) | +32% (194 d) |
| zonder-crypto | +63% (147 d) | +18% (51 d) | +71% (117 d) | +261% (3 d) | +20% (271 d) | +14% (617 d) | +14% (1000 d) | +9% (119 d) | -11% (90 d) | +16% (194 d) |
| minder-satelliet | +58% (147 d) | +20% (51 d) | +57% (117 d) | +226% (3 d) | +12% (271 d) | +18% (617 d) | +15% (1000 d) | +2% (119 d) | -9% (90 d) | +22% (194 d) |
| hooguit-1-per-sector | +59% (147 d) | +17% (51 d) | +55% (117 d) | +233% (3 d) | +17% (271 d) | +17% (617 d) | +15% (1000 d) | -2% (119 d) | -4% (90 d) | +28% (194 d) |
| voorzichtig | +59% (147 d) | +18% (51 d) | +61% (117 d) | +241% (3 d) | +15% (271 d) | +14% (617 d) | +13% (1000 d) | +8% (119 d) | -9% (90 d) | +16% (194 d) |

## Investeerder live (nepgeld)

Van 2026-10-13 t/m 2026-12-04: investeerder -7.23%, wereld-ETF -1.90%, verschil -5.33%.
