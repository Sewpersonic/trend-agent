# Test daytrade-bot (nepgeld)

Periode: 2026-08-18 t/m 2026-12-23 (89 beursdagen; de eerste 10 dagen daarvoor dienden alleen om 'normaal volume' te leren). Startbedrag 10.000 nepgeld. Kosten: geen commissie, wel 0,05% slippage per kant.

Belangrijk: dit zijn maar ongeveer 2 maanden. Dat is te kort om iets te bewijzen; het zegt alleen of de regels in deze periode zinnig werkten. Het echte bewijs moet uit het oefenen komen.

## Uitkomst van de regels

| Variant | Rendement | Trades | Winst-% | Gem. R | Grootste daling |
|---|---|---|---|---|---|
| basis | +1,7% | 70 | 53% | 0,041 | -2,8% |
| alleen als de daggrafiek van het aandeel stijgt | -0,2% | 43 | 44% | -0,118 | -1,0% |
| niet als de daggrafiek van de markt daalt | +1,7% | 70 | 53% | 0,041 | -2,8% |
| zonder winstdoel (alleen stop of einde dag) | +1,7% | 69 | 52% | 0,041 | -2,8% |
| zonder marktfilter | -2,3% | 105 | 44% | -0,081 | -5,0% |
| openingsrange 15 minuten | -1,7% | 100 | 42% | -0,112 | -5,7% |
| minder streng op volume (1,0x) | +3,6% | 98 | 50% | 0,033 | -1,4% |
| elke 5 minuten kijken | -0,9% | 81 | 44% | -0,042 | -4,3% |
| alleen kopen tot 11:00 | +0,7% | 52 | 52% | 0,012 | -2,4% |

## Ter vergelijking

- S&P 500 (SPY) de hele periode vasthouden: -4,5%
- SPY elke dag bij de opening kopen en om 15:45 verkopen: -17,0%

## Hoe de basisregels eindigden

- Gestopt door stop-loss: 8
- Winstdoel gehaald: 2
- Verkocht aan het einde van de dag: 60
- Dagen met minstens één trade: 41 van 89

## Indicatie per kans

Uit 145 uitbraken in de koersgeschiedenis (ook die de bot niet kocht). Toets op 17 latere dagen die de indicatie nooit zag: gunstig +0,80 R (4 uitbraken), gemiddeld −0,03 R (67 uitbraken), ongunstig –. Nog geen duidelijk verschil: gebruik de indicatie voorlopig alleen als informatie.

## Wat leert hij van de grafieken?

- Test op oude koersen: 70 trades, 53% met winst, gemiddeld +0,04 R per trade.
- Beter: opening t.o.v. gisteren lager geopend (19 trades, gemiddeld +0,34 R per trade).

Gem. R: gemiddelde winst of verlies per trade, gemeten in 'risico-eenheden' (1 R = het bedrag dat hij verliest als de stop-loss geraakt wordt). Boven 0 betekent: de winsten wogen zwaarder dan de verliezen.
