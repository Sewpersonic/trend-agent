# Trend-agent rapport 2026-12-04

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** OK  
**Waarde:** €10,088.21  
**Kas:** €1,621.79  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** +0.88%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 129,75, 5,2% boven het 200-daags gemiddelde (123,36); de afgelopen maand +1,8%. Trend: **stijgend**.
- **Beweeglijkheid:** 26% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 78 van de 129 instrumenten staan boven hun 200-daags gemiddelde (60%; EU 40 van 60, US 38 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 81; niet gestegen over 1 of 3 maanden: 91; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 26. Koopbare trends: **26**.

**Wat de bot eruit haalt**

- De markt stijgt breed: goede omstandigheden voor trendvolgen.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- Alle plekken zijn bezet, dus de bot koopt niets bij, hoe sterk een trend ook is.

## Vandaag gedaan

- OR.PA: stop omhoog van 437.18 naar 441.75
- PG: stop omhoog van 166.93 naar 167.76
- BRK-B: stop omhoog van 556.59 naar 556.63
- AI.PA: stop omhoog van 187.34 naar 187.44
- PHIA.AS: stop omhoog van 26.25 naar 26.43
- BAYN.DE: stop omhoog van 49.45 naar 49.91

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| ABBV | 290.94 USD | 289.55 | €15,94 (-0,5%) | 281.15 | +3,0% | -€0,59 verlies |
| OR.PA | 446.42 EUR | 462.95 | €33,05 (+3,7%) | 441.75 | +4,8% | -€10,35 verlies |
| PG | 167.40 USD | 175.88 | €111,19 (+5,1%) | 167.76 | +4,8% | €50,09 winst vastgezet |
| BRK-B | 574.91 USD | 581.95 | €27,28 (+1,2%) | 556.63 | +4,5% | -€20,54 verlies |
| AI.PA | 189.91 EUR | 194.76 | €38,76 (+2,5%) | 187.44 | +3,9% | -€20,78 verlies |
| PHIA.AS | 26.85 EUR | 27.74 | €31,03 (+3,3%) | 26.43 | +5,0% | -€15,72 verlies |
| KO | 95.99 USD | 95.72 | €10,10 (-0,3%) | 92.44 | +3,5% | -€36,40 verlies |
| BAYN.DE | 52.61 EUR | 55.04 | €34,07 (+4,6%) | 49.91 | +10,3% | -€38,69 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €143,07 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: +0,00% (grens -10%; top was €10.088,21)
- Vandaag: +0,67% (grens -2%)
- Verliestrades op rij: 0 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Sanofi (SAN.PA): instapmoment **opgelopen**

- **Waarom sterk:** Sanofi steeg +33,5% in 3 maanden en +18,0% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,2x het normale volume; beweegt gemiddeld 3,3% per dag.
- **Instapmoment:** de koers staat +7,7% van het 20-daags gemiddelde (2,3x de normale dagbeweging) en RSI is 76; na zo'n sprint volgt vaak eerst een terugval.
- **Status:** niet gekocht: RSI 76 boven de grens 75.
- **Plan van de bot:** koop 7 stuks rond 99.79 EUR (inzet €698,53), stop-loss 93.12 EUR (-6,7%). Maximaal verlies als de stop wordt geraakt: ongeveer €48,70. Ter oriëntatie: 2x het risico winst ligt bij 113.13 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Costco (COST): instapmoment **neutraal**

- **Waarom sterk:** Costco steeg +24,2% in 3 maanden en +8,6% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,1x het normale volume; beweegt gemiddeld 1,6% per dag.
- **Instapmoment:** de koers staat +3,6% van het 20-daags gemiddelde, RSI 70.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 1 stuk rond 1105.59 USD (inzet €1.022,45), stop-loss 1070.12 USD (-3,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €34,80. Ter oriëntatie: 2x het risico winst ligt bij 1176.53 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Iberdrola (IBE.MC): instapmoment **neutraal**

- **Waarom sterk:** Iberdrola steeg +19,9% in 3 maanden en +4,7% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 1,3% per dag.
- **Instapmoment:** de koers staat +3,3% van het 20-daags gemiddelde, RSI 71.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 81 stuks rond 23.85 EUR (inzet €1.932,01), stop-loss 23.23 EUR (-2,6%). Maximaal verlies als de stop wordt geraakt: ongeveer €52,10. Ter oriëntatie: 2x het risico winst ligt bij 25.09 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Disney (DIS): instapmoment **neutraal**

- **Waarom sterk:** Disney steeg +23,5% in 3 maanden en +9,3% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,2x het normale volume; beweegt gemiddeld 2,6% per dag.
- **Instapmoment:** de koers staat +5,3% van het 20-daags gemiddelde, RSI 71.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 7 stuks rond 130.09 USD (inzet €842,18), stop-loss 123.25 USD (-5,3%). Maximaal verlies als de stop wordt geraakt: ongeveer €46,33. Ter oriëntatie: 2x het risico winst ligt bij 143.79 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Heineken (HEIA.AS): instapmoment **neutraal**

- **Waarom sterk:** Heineken steeg +19,5% in 3 maanden en +4,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,0x het normale volume; beweegt gemiddeld 1,5% per dag.
- **Instapmoment:** de koers staat +3,9% van het 20-daags gemiddelde, RSI 74.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 19 stuks rond 87.54 EUR (inzet €1.663,33), stop-loss 84.91 EUR (-3,0%). Maximaal verlies als de stop wordt geraakt: ongeveer €52,05. Ter oriëntatie: 2x het risico winst ligt bij 92.81 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 10 afgesloten trades: 3 met winst (30%), gemiddeld -0,47 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€205,21.
- Pas vanaf 20 trades trekt de bot conclusies over welke omstandigheden goed of slecht uitpakken; met minder is het vooral toeval. Het wekelijkse onderzoek (zaterdag) doet dat.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: de bot is nog bezig met bewijzen. Blijven oefenen.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 39 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe +2,63% |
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
| OR.PA | 2 | 446.42 EUR | 441.75 | 2026-11-04 |
| PG | 8 | 167.40 USD | 167.76 | 2026-11-04 |
| BRK-B | 2 | 574.91 USD | 556.63 | 2026-11-18 |
| AI.PA | 8 | 189.91 EUR | 187.44 | 2026-11-18 |
| PHIA.AS | 35 | 26.85 EUR | 26.43 | 2026-11-19 |
| KO | 15 | 95.99 USD | 92.44 | 2026-11-30 |
| BAYN.DE | 14 | 52.61 EUR | 49.91 | 2026-11-30 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | SAN.PA | 0.157 | +33.5% | +18.0% |
| 2 | COST | 0.157 | +24.2% | +8.6% |
| 3 | IBE.MC | 0.148 | +19.9% | +4.7% |
| 4 | DIS | 0.142 | +23.5% | +9.3% |
| 5 | HEIA.AS | 0.123 | +19.5% | +4.1% |
| 6 | PHIA.AS | 0.116 | +26.9% | +0.8% |
| 7 | PANW | 0.113 | +40.0% | +34.1% |
| 8 | PG | 0.111 | +20.9% | +5.1% |
| 9 | BRK-B | 0.097 | +15.0% | +0.5% |
| 10 | AI.PA | 0.092 | +12.5% | +2.7% |

## Afgesloten trades

10 trades, 3 winst (30%), totaal €-205.21 na kosten.
