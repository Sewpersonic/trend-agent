# Trend-agent rapport 2026-12-11

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** OK  
**Waarde:** €9,905.26  
**Kas:** €1,816.76  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -0.95%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 126,68, 2,4% boven het 200-daags gemiddelde (123,70); de afgelopen maand -3,7%. Trend: **stijgend**.
- **Beweeglijkheid:** 25% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 68 van de 129 instrumenten staan boven hun 200-daags gemiddelde (53%; EU 35 van 60, US 33 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 90; niet gestegen over 1 of 3 maanden: 100; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 18. Koopbare trends: **18**.

**Wat de bot eruit haalt**

- De markt stijgt, maar gedragen door een minderheid van de aandelen: kwetsbaarder dan het lijkt.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- De sterkste trends zijn vooral Europese instrumenten.
- Sterk zonder ver weggelopen te zijn: HEIA.AS.
- Alle plekken zijn bezet, dus de bot koopt niets bij, hoe sterk een trend ook is.

## Vandaag gedaan

- ABBV: stop omhoog van 281.15 naar 281.55
- PG: stop omhoog van 169.50 naar 169.81
- BRK-B: stop omhoog van 556.76 naar 557.41
- BAYN.DE: stop omhoog van 50.21 naar 50.70

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| ABBV | 290.94 USD | 290.78 | €20,77 (-0,1%) | 281.55 | +3,3% | €2,63 winst vastgezet |
| OR.PA | 446.42 EUR | 461.25 | €29,65 (+3,3%) | 446.62 | +3,3% | -€0,60 verlies |
| PG | 167.40 USD | 173.06 | €96,42 (+3,4%) | 169.81 | +1,9% | €71,27 winst vastgezet |
| BRK-B | 574.91 USD | 560.72 | -€7,05 (-2,5%) | 557.41 | +0,6% | -€14,21 verlies |
| KO | 95.99 USD | 94.18 | -€5,04 (-1,9%) | 92.44 | +1,9% | -€30,30 verlies |
| BAYN.DE | 52.61 EUR | 53.36 | €10,55 (+1,4%) | 50.70 | +5,2% | -€27,65 verlies |
| SAN.PA | 97.35 EUR | 98.33 | €6,87 (+1,0%) | 90.47 | +8,7% | -€49,14 verlies |
| HEIA.AS | 85.78 EUR | 86.06 | €4,99 (+0,3%) | 83.13 | +3,5% | -€48,83 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €170,73 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -1,81% (grens -10%; top was €10.088,21)
- Vandaag: +0,11% (grens -2%)
- Verliestrades op rij: 2 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Sanofi (SAN.PA): instapmoment **neutraal**

- **Waarom sterk:** Sanofi steeg +32,5% in 3 maanden en +11,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 3,5% per dag.
- **Instapmoment:** de koers staat +3,6% van het 20-daags gemiddelde, RSI 68.
- **Status:** al in bezit.
- **Plan van de bot:** koop 7 stuks rond 98.38 EUR (inzet €688,65), stop-loss 91.40 EUR (-7,1%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,85. Ter oriëntatie: 2x het risico winst ligt bij 112.34 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Disney (DIS): instapmoment **neutraal**

- **Waarom sterk:** Disney steeg +21,3% in 3 maanden en +10,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,3x het normale volume; beweegt gemiddeld 1,9% per dag.
- **Instapmoment:** de koers staat +3,6% van het 20-daags gemiddelde, RSI 69.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 10 stuks rond 131.77 USD (inzet €1.224,37), stop-loss 126.63 USD (-3,9%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,69. Ter oriëntatie: 2x het risico winst ligt bij 142.03 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Heineken (HEIA.AS): instapmoment **gunstig**

- **Waarom sterk:** Heineken steeg +19,7% in 3 maanden en +2,6% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,1x het normale volume; beweegt gemiddeld 1,5% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+1,1% van het 20-daags gemiddelde, RSI 60).
- **Status:** al in bezit.
- **Plan van de bot:** koop 18 stuks rond 86.10 EUR (inzet €1.549,85), stop-loss 83.47 EUR (-3,1%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,42. Ter oriëntatie: 2x het risico winst ligt bij 91.37 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. DSM-Firmenich (DSFIR.AS): instapmoment **neutraal**

- **Waarom sterk:** DSM-Firmenich steeg +28,3% in 3 maanden en +11,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 2,1% per dag.
- **Instapmoment:** de koers staat +5,6% van het 20-daags gemiddelde, RSI 74.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 10 stuks rond 117.61 EUR (inzet €1.176,09), stop-loss 112.77 EUR (-4,1%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,39. Ter oriëntatie: 2x het risico winst ligt bij 127.29 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Wolters Kluwer (WKL.AS): instapmoment **neutraal**

- **Waarom sterk:** Wolters Kluwer steeg +36,7% in 3 maanden en +4,9% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,8x het normale volume; beweegt gemiddeld 2,1% per dag.
- **Instapmoment:** de koers staat +4,2% van het 20-daags gemiddelde, RSI 66.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 12 stuks rond 93.93 EUR (inzet €1.127,12), stop-loss 89.94 EUR (-4,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,88. Ter oriëntatie: 2x het risico winst ligt bij 101.91 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 12 afgesloten trades: 3 met winst (25%), gemiddeld -0,46 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€243,89.
- Pas vanaf 20 trades trekt de bot conclusies over welke omstandigheden goed of slecht uitpakken; met minder is het vooral toeval. Het wekelijkse onderzoek (zaterdag) doet dat.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: de bot is nog bezig met bewijzen. Blijven oefenen.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 44 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe +3,13% |
| Grootste daling onder 5% | ✅ | grootste daling tot nu toe -2,97% |
| Genoeg afgesloten trades | ⏳ | 12 van 20 |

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
| ABBV | 2 | 290.94 USD | 281.55 | 2026-10-29 |
| OR.PA | 2 | 446.42 EUR | 446.63 | 2026-11-04 |
| PG | 8 | 167.40 USD | 169.81 | 2026-11-04 |
| BRK-B | 2 | 574.91 USD | 557.41 | 2026-11-18 |
| KO | 15 | 95.99 USD | 92.44 | 2026-11-30 |
| BAYN.DE | 14 | 52.61 EUR | 50.70 | 2026-11-30 |
| SAN.PA | 7 | 97.35 EUR | 90.47 | 2026-12-10 |
| HEIA.AS | 18 | 85.78 EUR | 83.13 | 2026-12-10 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | SAN.PA | 0.143 | +32.5% | +11.8% |
| 2 | DIS | 0.142 | +21.3% | +10.1% |
| 3 | HEIA.AS | 0.138 | +19.7% | +2.6% |
| 4 | DSFIR.AS | 0.133 | +28.3% | +11.8% |
| 5 | WKL.AS | 0.122 | +36.7% | +4.9% |
| 6 | OR.PA | 0.102 | +21.0% | +3.2% |
| 7 | PG | 0.099 | +19.2% | +3.2% |
| 8 | PANW | 0.091 | +17.6% | +31.5% |
| 9 | AKZA.AS | 0.089 | +18.3% | +5.9% |
| 10 | UNA.AS | 0.086 | +13.6% | +3.4% |

## Afgesloten trades

12 trades, 3 winst (25%), totaal €-243.89 na kosten.
