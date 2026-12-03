# Trend-agent rapport 2026-12-03

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** OK  
**Waarde:** €10,011.92  
**Kas:** €1,621.79  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** +0.12%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 130,93, 6,2% boven het 200-daags gemiddelde (123,27); de afgelopen maand +0,3%. Trend: **stijgend**.
- **Beweeglijkheid:** 25% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 80 van de 129 instrumenten staan boven hun 200-daags gemiddelde (62%; EU 40 van 60, US 40 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 79; niet gestegen over 1 of 3 maanden: 82; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 31. Koopbare trends: **31**.

**Wat de bot eruit haalt**

- De markt stijgt breed: goede omstandigheden voor trendvolgen.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- Alle plekken zijn bezet, dus de bot koopt niets bij, hoe sterk een trend ook is.

## Vandaag gedaan

- OR.PA: stop omhoog van 434.17 naar 437.18
- PG: stop omhoog van 164.91 naar 166.93
- BRK-B: stop omhoog van 556.27 naar 556.59
- AI.PA: stop omhoog van 185.17 naar 187.34
- PHIA.AS: stop omhoog van 26.18 naar 26.25
- BAYN.DE: stop omhoog van 49.22 naar 49.45

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| ABBV | 290.94 USD | 285.60 | €8,24 (-1,8%) | 281.15 | +1,6% | -€0,98 verlies |
| OR.PA | 446.42 EUR | 457.20 | €21,55 (+2,4%) | 437.18 | +4,6% | -€19,50 verlies |
| PG | 167.40 USD | 175.15 | €104,81 (+4,6%) | 166.93 | +4,9% | €43,06 winst vastgezet |
| BRK-B | 574.91 USD | 574.46 | €12,63 (-0,1%) | 556.59 | +3,2% | -€21,40 verlies |
| AI.PA | 189.91 EUR | 194.66 | €37,96 (+2,5%) | 187.34 | +3,9% | -€21,62 verlies |
| PHIA.AS | 26.85 EUR | 27.29 | €15,28 (+1,6%) | 26.25 | +4,0% | -€22,14 verlies |
| KO | 95.99 USD | 94.85 | -€2,96 (-1,2%) | 92.44 | +2,6% | -€37,37 verlies |
| BAYN.DE | 52.61 EUR | 54.58 | €27,63 (+3,8%) | 49.45 | +10,4% | -€45,13 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €168,14 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: +0,00% (grens -10%; top was €10.011,92)
- Vandaag: +0,89% (grens -2%)
- Verliestrades op rij: 0 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Sanofi (SAN.PA): instapmoment **opgelopen**

- **Waarom sterk:** Sanofi steeg +32,7% in 3 maanden en +19,4% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,2x het normale volume; beweegt gemiddeld 3,2% per dag.
- **Instapmoment:** de koers staat +9,3% van het 20-daags gemiddelde (2,9x de normale dagbeweging) en RSI is 79; na zo'n sprint volgt vaak eerst een terugval.
- **Status:** niet gekocht: RSI 79 boven de grens 75.
- **Plan van de bot:** koop 7 stuks rond 100.49 EUR (inzet €703,43), stop-loss 93.97 EUR (-6,5%). Maximaal verlies als de stop wordt geraakt: ongeveer €47,65. Ter oriëntatie: 2x het risico winst ligt bij 113.53 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Costco (COST): instapmoment **neutraal**

- **Waarom sterk:** Costco steeg +21,9% in 3 maanden en +10,5% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,1x het normale volume; beweegt gemiddeld 1,6% per dag.
- **Instapmoment:** de koers staat +3,0% van het 20-daags gemiddelde, RSI 67.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 1 stuk rond 1095.81 USD (inzet €1.012,64), stop-loss 1061.25 USD (-3,1%). Maximaal verlies als de stop wordt geraakt: ongeveer €33,94. Ter oriëntatie: 2x het risico winst ligt bij 1164.93 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Iberdrola (IBE.MC): instapmoment **neutraal**

- **Waarom sterk:** Iberdrola steeg +19,6% in 3 maanden en +4,9% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 1,4% per dag.
- **Instapmoment:** de koers staat +3,1% van het 20-daags gemiddelde, RSI 69.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 76 stuks rond 23.72 EUR (inzet €1.802,86), stop-loss 23.07 EUR (-2,8%). Maximaal verlies als de stop wordt geraakt: ongeveer €51,51. Ter oriëntatie: 2x het risico winst ligt bij 25.02 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Disney (DIS): instapmoment **neutraal**

- **Waarom sterk:** Disney steeg +21,3% in 3 maanden en +13,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,2x het normale volume; beweegt gemiddeld 2,6% per dag.
- **Instapmoment:** de koers staat +5,8% van het 20-daags gemiddelde, RSI 71.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 8 stuks rond 130.01 USD (inzet €961,17), stop-loss 123.25 USD (-5,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €52,05. Ter oriëntatie: 2x het risico winst ligt bij 143.55 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Heineken (HEIA.AS): instapmoment **neutraal**

- **Waarom sterk:** Heineken steeg +19,8% in 3 maanden en +4,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,0x het normale volume; beweegt gemiddeld 1,4% per dag.
- **Instapmoment:** de koers staat +3,2% van het 20-daags gemiddelde, RSI 71.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 19 stuks rond 86.60 EUR (inzet €1.645,46), stop-loss 84.09 EUR (-2,9%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,72. Ter oriëntatie: 2x het risico winst ligt bij 91.63 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 10 afgesloten trades: 3 met winst (30%), gemiddeld -0,47 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€205,21.
- Pas vanaf 20 trades trekt de bot conclusies over welke omstandigheden goed of slecht uitpakken; met minder is het vooral toeval. Het wekelijkse onderzoek (zaterdag) doet dat.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: de bot is nog bezig met bewijzen. Blijven oefenen.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 38 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe +0,98% |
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
| OR.PA | 2 | 446.42 EUR | 437.18 | 2026-11-04 |
| PG | 8 | 167.40 USD | 166.93 | 2026-11-04 |
| BRK-B | 2 | 574.91 USD | 556.59 | 2026-11-18 |
| AI.PA | 8 | 189.91 EUR | 187.34 | 2026-11-18 |
| PHIA.AS | 35 | 26.85 EUR | 26.25 | 2026-11-19 |
| KO | 15 | 95.99 USD | 92.44 | 2026-11-30 |
| BAYN.DE | 14 | 52.61 EUR | 49.45 | 2026-11-30 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | SAN.PA | 0.160 | +32.7% | +19.4% |
| 2 | COST | 0.155 | +21.9% | +10.5% |
| 3 | IBE.MC | 0.147 | +19.6% | +4.9% |
| 4 | DIS | 0.144 | +21.3% | +13.8% |
| 5 | HEIA.AS | 0.125 | +19.8% | +4.1% |
| 6 | PG | 0.116 | +20.0% | +8.1% |
| 7 | PANW | 0.114 | +39.2% | +31.9% |
| 8 | AI.PA | 0.112 | +14.0% | +3.9% |
| 9 | BRK-B | 0.102 | +13.1% | +3.1% |
| 10 | OR.PA | 0.089 | +18.9% | +2.8% |

## Afgesloten trades

10 trades, 3 winst (30%), totaal €-205.21 na kosten.
