# Trend-agent rapport 2026-12-07

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** OK  
**Waarde:** €10,083.17  
**Kas:** €1,621.79  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** +0.83%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 127,74, 3,5% boven het 200-daags gemiddelde (123,43); de afgelopen maand +0,3%. Trend: **stijgend**.
- **Beweeglijkheid:** 26% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 77 van de 129 instrumenten staan boven hun 200-daags gemiddelde (60%; EU 40 van 60, US 37 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 83; niet gestegen over 1 of 3 maanden: 77; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 37. Koopbare trends: **37**.

**Wat de bot eruit haalt**

- De markt stijgt, maar gedragen door een minderheid van de aandelen: kwetsbaarder dan het lijkt.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- Alle plekken zijn bezet, dus de bot koopt niets bij, hoe sterk een trend ook is.

## Vandaag gedaan

- OR.PA: stop omhoog van 441.75 naar 444.03
- PG: stop omhoog van 167.76 naar 169.03
- PHIA.AS: stop omhoog van 26.43 naar 26.61
- BAYN.DE: stop omhoog van 49.91 naar 50.09

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| ABBV | 290.94 USD | 289.37 | €12,83 (-0,5%) | 281.15 | +2,9% | -€3,29 verlies |
| OR.PA | 446.42 EUR | 465.45 | €38,05 (+4,3%) | 444.03 | +4,8% | -€5,78 verlies |
| PG | 167.40 USD | 176.77 | €110,99 (+5,6%) | 169.03 | +4,6% | €52,99 winst vastgezet |
| BRK-B | 574.91 USD | 576.28 | €11,26 (+0,2%) | 556.63 | +3,5% | -€25,88 verlies |
| AI.PA | 189.91 EUR | 194.82 | €39,24 (+2,6%) | 187.44 | +3,9% | -€20,78 verlies |
| PHIA.AS | 26.85 EUR | 27.92 | €37,33 (+4,0%) | 26.61 | +4,9% | -€9,49 verlies |
| KO | 95.99 USD | 96.34 | €11,77 (+0,4%) | 92.44 | +4,2% | -€43,06 verlies |
| BAYN.DE | 52.61 EUR | 55.10 | €34,91 (+4,7%) | 50.09 | +10,0% | -€36,23 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €144,51 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -0,05% (grens -10%; top was €10.088,21)
- Vandaag: -0,05% (grens -2%)
- Verliestrades op rij: 0 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Disney (DIS): instapmoment **neutraal**

- **Waarom sterk:** Disney steeg +26,5% in 3 maanden en +13,4% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,2x het normale volume; beweegt gemiddeld 2,6% per dag.
- **Instapmoment:** de koers staat +6,9% van het 20-daags gemiddelde, RSI 75.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 7 stuks rond 133.01 USD (inzet €856,56), stop-loss 125.98 USD (-5,3%). Maximaal verlies als de stop wordt geraakt: ongeveer €47,23. Ter oriëntatie: 2x het risico winst ligt bij 147.05 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Heineken (HEIA.AS): instapmoment **opgelopen**

- **Waarom sterk:** Heineken steeg +23,3% in 3 maanden en +5,3% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,0x het normale volume; beweegt gemiddeld 1,5% per dag.
- **Instapmoment:** de koers staat +4,1% van het 20-daags gemiddelde (2,8x de normale dagbeweging) en RSI is 75; na zo'n sprint volgt vaak eerst een terugval.
- **Status:** niet gekocht: RSI 75 boven de grens 75.
- **Plan van de bot:** koop 19 stuks rond 88.08 EUR (inzet €1.673,60), stop-loss 85.45 EUR (-3,0%). Maximaal verlies als de stop wordt geraakt: ongeveer €52,11. Ter oriëntatie: 2x het risico winst ligt bij 93.36 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Sanofi (SAN.PA): instapmoment **neutraal**

- **Waarom sterk:** Sanofi steeg +33,4% in 3 maanden en +18,2% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,2x het normale volume; beweegt gemiddeld 3,3% per dag.
- **Instapmoment:** de koers staat +6,2% van het 20-daags gemiddelde, RSI 73.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 7 stuks rond 99.07 EUR (inzet €693,49), stop-loss 92.55 EUR (-6,6%). Maximaal verlies als de stop wordt geraakt: ongeveer €47,63. Ter oriëntatie: 2x het risico winst ligt bij 112.11 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Iberdrola (IBE.MC): instapmoment **neutraal**

- **Waarom sterk:** Iberdrola steeg +20,2% in 3 maanden en +5,7% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 1,3% per dag.
- **Instapmoment:** de koers staat +3,4% van het 20-daags gemiddelde, RSI 72.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 82 stuks rond 23.95 EUR (inzet €1.964,06), stop-loss 23.34 EUR (-2,6%). Maximaal verlies als de stop wordt geraakt: ongeveer €52,37. Ter oriëntatie: 2x het risico winst ligt bij 25.18 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Costco (COST): instapmoment **neutraal**

- **Waarom sterk:** Costco steeg +24,1% in 3 maanden en +5,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,0x het normale volume; beweegt gemiddeld 1,7% per dag.
- **Instapmoment:** de koers staat +2,5% van het 20-daags gemiddelde, RSI 66.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 1 stuk rond 1097.28 USD (inzet €1.009,50), stop-loss 1060.16 USD (-3,4%). Maximaal verlies als de stop wordt geraakt: ongeveer €36,15. Ter oriëntatie: 2x het risico winst ligt bij 1171.52 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 10 afgesloten trades: 3 met winst (30%), gemiddeld -0,47 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€205,21.
- Pas vanaf 20 trades trekt de bot conclusies over welke omstandigheden goed of slecht uitpakken; met minder is het vooral toeval. Het wekelijkse onderzoek (zaterdag) doet dat.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: de bot is nog bezig met bewijzen. Blijven oefenen.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 40 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe +4,10% |
| Grootste daling onder 5% | ✅ | grootste daling tot nu toe -2,97% |
| Genoeg afgesloten trades | ⏳ | 10 van 20 |

<details><summary>Zo analyseert de trend-agent (klik om te openen)</summary>

1. **Data controleren.** Koersen van Yahoo, gecontroleerd bij een tweede bron en de wisselkoers bij de ECB.
   Bevroren koersen, rare sprongen of achterlopende markten: dat instrument wordt die dag niet gekocht.
2. **De markt als geheel.** Aan de hand van de wereld-ETF (IWDA) of de S&P 500: staat de koers boven het
   200-daags gemiddelde (stijgend), eronder (dalend) of ertussenin (zijwaarts)? En beweegt de markt meer of
   minder dan normaal vergeleken met het afgelopen jaar? Plus: hoeveel aandelen staan boven hun 200-daags gemiddelde (de breedte).
3. **Elk instrument door de zeef.** Een trend telt alleen als ALLES klopt: koers boven het 50-daags gemiddelde en
   dat boven het 200-daags, plus over 1 en 3 maanden gestegen, genoeg handel en geen verdachte sprong.
4. **Rangschikken.** Score = stijging (60% 3 maanden, 40% 1 maand) gedeeld door de beweeglijkheid. Een rustige,
   stevige stijger wint van een wilde.
5. **Risico bepalen.** Stop-loss op 2x de gemiddelde dagbeweging (ATR) onder de instap. Het aantal stuks wordt zo
   gekozen dat de stop hooguit 0,25% van het vermogen kost.
6. **Beheren.** De stop schuift mee omhoog (3x ATR onder de hoogste slotkoers). Verkopen bij stop of als de koers
   onder het 50-daags gemiddelde sluit.

</details>

## Open posities

| Ticker | Aantal | Instap | Stop | Sinds |
| --- | --- | --- | --- | --- |
| ABBV | 2 | 290.94 USD | 281.15 | 2026-10-29 |
| OR.PA | 2 | 446.42 EUR | 444.03 | 2026-11-04 |
| PG | 8 | 167.40 USD | 169.03 | 2026-11-04 |
| BRK-B | 2 | 574.91 USD | 556.63 | 2026-11-18 |
| AI.PA | 8 | 189.91 EUR | 187.44 | 2026-11-18 |
| PHIA.AS | 35 | 26.85 EUR | 26.61 | 2026-11-19 |
| KO | 15 | 95.99 USD | 92.44 | 2026-11-30 |
| BAYN.DE | 14 | 52.61 EUR | 50.09 | 2026-11-30 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | DIS | 0.164 | +26.5% | +13.4% |
| 2 | HEIA.AS | 0.157 | +23.3% | +5.3% |
| 3 | SAN.PA | 0.156 | +33.4% | +18.2% |
| 4 | IBE.MC | 0.154 | +20.2% | +5.7% |
| 5 | COST | 0.145 | +24.1% | +5.8% |
| 6 | PHIA.AS | 0.128 | +28.9% | +2.2% |
| 7 | AI.PA | 0.126 | +15.7% | +3.7% |
| 8 | PG | 0.119 | +22.2% | +5.8% |
| 9 | PANW | 0.116 | +35.1% | +44.6% |
| 10 | WKL.AS | 0.112 | +38.5% | +2.7% |

## Afgesloten trades

10 trades, 3 winst (30%), totaal €-205.21 na kosten.
