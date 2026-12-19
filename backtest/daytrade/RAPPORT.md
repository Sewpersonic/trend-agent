# Test daytrade-bot (nepgeld)

Periode: 2026-08-18 t/m 2026-12-18 (86 beursdagen; de eerste 10 dagen daarvoor dienden alleen om 'normaal volume' te leren). Startbedrag 10.000 nepgeld. Kosten: geen commissie, wel 0,05% slippage per kant.

Belangrijk: dit zijn maar ongeveer 2 maanden. Dat is te kort om iets te bewijzen; het zegt alleen of de regels in deze periode zinnig werkten. Het echte bewijs moet uit het oefenen komen.

## Uitkomst van de regels

| Variant | Rendement | Trades | Winst-% | Gem. R | Grootste daling |
|---|---|---|---|---|---|
| basis | +2,1% | 68 | 54% | 0,059 | -2,8% |
| alleen als de daggrafiek van het aandeel stijgt | -0,2% | 43 | 44% | -0,118 | -1,0% |
| niet als de daggrafiek van de markt daalt | +2,1% | 68 | 54% | 0,059 | -2,8% |
| zonder winstdoel (alleen stop of einde dag) | +2,0% | 67 | 54% | 0,059 | -2,8% |
| zonder marktfilter | -1,9% | 102 | 45% | -0,07 | -5,0% |
| openingsrange 15 minuten | -1,3% | 98 | 43% | -0,103 | -5,7% |
| minder streng op volume (1,0x) | +3,9% | 96 | 51% | 0,046 | -1,4% |
| elke 5 minuten kijken | -0,5% | 79 | 46% | -0,029 | -4,3% |
| alleen kopen tot 11:00 | +1,0% | 50 | 54% | 0,035 | -2,4% |

## Ter vergelijking

- S&P 500 (SPY) de hele periode vasthouden: -5,4%
- SPY elke dag bij de opening kopen en om 15:45 verkopen: -17,2%

## Hoe de basisregels eindigden

- Gestopt door stop-loss: 7
- Winstdoel gehaald: 2
- Verkocht aan het einde van de dag: 59
- Dagen met minstens één trade: 40 van 86

## Indicatie per kans

Uit 143 uitbraken in de koersgeschiedenis (ook die de bot niet kocht). Toets op 16 latere dagen die de indicatie nooit zag: gunstig +0,76 R (5 uitbraken), gemiddeld −0,03 R (64 uitbraken), ongunstig –. Nog geen duidelijk verschil: gebruik de indicatie voorlopig alleen als informatie.

## Wat leert hij van de grafieken?

- Test op oude koersen: 68 trades, 54% met winst, gemiddeld +0,06 R per trade.
- Beter: opening t.o.v. gisteren lager geopend (19 trades, gemiddeld +0,34 R per trade).

Gem. R: gemiddelde winst of verlies per trade, gemeten in 'risico-eenheden' (1 R = het bedrag dat hij verliest als de stop-loss geraakt wordt). Boven 0 betekent: de winsten wogen zwaarder dan de verliezen.
