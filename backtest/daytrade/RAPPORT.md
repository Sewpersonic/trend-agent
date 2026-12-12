# Test daytrade-bot (nepgeld)

Periode: 2026-08-18 t/m 2026-12-11 (81 beursdagen; de eerste 10 dagen daarvoor dienden alleen om 'normaal volume' te leren). Startbedrag 10.000 nepgeld. Kosten: geen commissie, wel 0,05% slippage per kant.

Belangrijk: dit zijn maar ongeveer 2 maanden. Dat is te kort om iets te bewijzen; het zegt alleen of de regels in deze periode zinnig werkten. Het echte bewijs moet uit het oefenen komen.

## Uitkomst van de regels

| Variant | Rendement | Trades | Winst-% | Gem. R | Grootste daling |
|---|---|---|---|---|---|
| basis | +1,5% | 62 | 53% | 0,027 | -2,8% |
| alleen als de daggrafiek van het aandeel stijgt | -0,3% | 40 | 45% | -0,129 | -1,0% |
| niet als de daggrafiek van de markt daalt | +1,5% | 62 | 53% | 0,027 | -2,8% |
| zonder winstdoel (alleen stop of einde dag) | +1,4% | 61 | 52% | 0,026 | -2,8% |
| zonder marktfilter | -2,5% | 95 | 43% | -0,103 | -5,0% |
| openingsrange 15 minuten | -2,4% | 92 | 40% | -0,161 | -5,7% |
| minder streng op volume (1,0x) | +2,9% | 91 | 50% | 0,021 | -1,5% |
| elke 5 minuten kijken | -1,1% | 73 | 45% | -0,073 | -4,2% |
| alleen kopen tot 11:00 | +0,5% | 46 | 52% | -0,001 | -2,3% |

## Ter vergelijking

- S&P 500 (SPY) de hele periode vasthouden: -8,2%
- SPY elke dag bij de opening kopen en om 15:45 verkopen: -17,9%

## Hoe de basisregels eindigden

- Gestopt door stop-loss: 7
- Winstdoel gehaald: 2
- Verkocht aan het einde van de dag: 53
- Dagen met minstens één trade: 37 van 81

## Indicatie per kans

Uit 118 uitbraken in de koersgeschiedenis (ook die de bot niet kocht). Toets op 15 latere dagen die de indicatie nooit zag: gunstig +0,40 R (8 uitbraken), gemiddeld −0,28 R (41 uitbraken), ongunstig –. Nog geen duidelijk verschil: gebruik de indicatie voorlopig alleen als informatie.

## Wat leert hij van de grafieken?

- Test op oude koersen: 62 trades, 53% met winst, gemiddeld +0,03 R per trade.
- Beter: opening t.o.v. gisteren lager geopend (18 trades, gemiddeld +0,36 R per trade).

Gem. R: gemiddelde winst of verlies per trade, gemeten in 'risico-eenheden' (1 R = het bedrag dat hij verliest als de stop-loss geraakt wordt). Boven 0 betekent: de winsten wogen zwaarder dan de verliezen.
