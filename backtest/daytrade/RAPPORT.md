# Test daytrade-bot (nepgeld)

Periode: 2026-08-18 t/m 2026-12-04 (76 beursdagen; de eerste 10 dagen daarvoor dienden alleen om 'normaal volume' te leren). Startbedrag 10.000 nepgeld. Kosten: geen commissie, wel 0,05% slippage per kant.

Belangrijk: dit zijn maar ongeveer 2 maanden. Dat is te kort om iets te bewijzen; het zegt alleen of de regels in deze periode zinnig werkten. Het echte bewijs moet uit het oefenen komen.

## Uitkomst van de regels

| Variant | Rendement | Trades | Winst-% | Gem. R | Grootste daling |
|---|---|---|---|---|---|
| basis | +1,3% | 60 | 53% | 0,023 | -2,8% |
| alleen als de daggrafiek van het aandeel stijgt | -0,3% | 40 | 45% | -0,129 | -1,0% |
| niet als de daggrafiek van de markt daalt | +1,3% | 60 | 53% | 0,023 | -2,8% |
| zonder winstdoel (alleen stop of einde dag) | +1,2% | 59 | 52% | 0,022 | -2,8% |
| zonder marktfilter | -2,5% | 92 | 44% | -0,105 | -5,0% |
| openingsrange 15 minuten | -2,6% | 90 | 40% | -0,167 | -5,7% |
| minder streng op volume (1,0x) | +2,8% | 88 | 51% | 0,019 | -1,5% |
| elke 5 minuten kijken | -0,8% | 69 | 46% | -0,06 | -4,2% |
| alleen kopen tot 11:00 | +0,4% | 44 | 52% | -0,007 | -2,3% |

## Ter vergelijking

- S&P 500 (SPY) de hele periode vasthouden: -5,3%
- SPY elke dag bij de opening kopen en om 15:45 verkopen: -16,0%

## Hoe de basisregels eindigden

- Gestopt door stop-loss: 7
- Winstdoel gehaald: 2
- Verkocht aan het einde van de dag: 51
- Dagen met minstens één trade: 36 van 76

## Indicatie per kans

Uit 113 uitbraken in de koersgeschiedenis (ook die de bot niet kocht). Toets op 15 latere dagen die de indicatie nooit zag: gunstig +0,40 R (8 uitbraken), gemiddeld −0,34 R (37 uitbraken), ongunstig –. Nog geen duidelijk verschil: gebruik de indicatie voorlopig alleen als informatie.

## Wat leert hij van de grafieken?

- Test op oude koersen: 60 trades, 53% met winst, gemiddeld +0,02 R per trade.
- Beter: opening t.o.v. gisteren lager geopend (17 trades, gemiddeld +0,41 R per trade).

Gem. R: gemiddelde winst of verlies per trade, gemeten in 'risico-eenheden' (1 R = het bedrag dat hij verliest als de stop-loss geraakt wordt). Boven 0 betekent: de winsten wogen zwaarder dan de verliezen.
