# Trend-agent rapport 2026-12-09

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** OK  
**Waarde:** €10,017.64  
**Kas:** €1,621.79  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** +0.18%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 128,37, 3,9% boven het 200-daags gemiddelde (123,57); de afgelopen maand -0,3%. Trend: **stijgend**.
- **Beweeglijkheid:** 25% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 79 van de 129 instrumenten staan boven hun 200-daags gemiddelde (61%; EU 43 van 60, US 36 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 76; niet gestegen over 1 of 3 maanden: 83; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 34. Koopbare trends: **34**.

**Wat de bot eruit haalt**

- De markt stijgt breed: goede omstandigheden voor trendvolgen.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- Sterk zonder ver weggelopen te zijn: HEIA.AS, COST.
- Alle plekken zijn bezet, dus de bot koopt niets bij, hoe sterk een trend ook is.

## Vandaag gedaan

- OR.PA: stop omhoog van 445.88 naar 446.63
- PG: stop omhoog van 169.33 naar 169.42
- BRK-B: stop omhoog van 556.63 naar 556.76

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| ABBV | 290.94 USD | 291.54 | €16,65 (+0,2%) | 281.15 | +3,7% | -€3,45 verlies |
| OR.PA | 446.42 EUR | 464.45 | €36,05 (+4,0%) | 446.62 | +4,0% | -€0,60 verlies |
| PG | 167.40 USD | 176.53 | €108,80 (+5,5%) | 169.42 | +4,2% | €55,46 winst vastgezet |
| BRK-B | 574.91 USD | 571.49 | €2,11 (-0,6%) | 556.76 | +2,6% | -€25,99 verlies |
| AI.PA | 189.91 EUR | 192.96 | €24,36 (+1,6%) | 187.58 | +2,9% | -€19,65 verlies |
| PHIA.AS | 26.85 EUR | 26.94 | €3,03 (+0,3%) | 26.61 | +1,2% | -€9,49 verlies |
| KO | 95.99 USD | 96.08 | €7,75 (+0,1%) | 92.44 | +3,9% | -€43,48 verlies |
| BAYN.DE | 52.61 EUR | 54.90 | €32,11 (+4,4%) | 50.09 | +9,6% | -€36,23 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €138,89 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -0,70% (grens -10%; top was €10.088,21)
- Vandaag: -0,29% (grens -2%)
- Verliestrades op rij: 0 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Disney (DIS): instapmoment **neutraal**

- **Waarom sterk:** Disney steeg +25,8% in 3 maanden en +11,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,3x het normale volume; beweegt gemiddeld 2,1% per dag.
- **Instapmoment:** de koers staat +5,7% van het 20-daags gemiddelde, RSI 75.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 9 stuks rond 133.24 USD (inzet €1.102,84), stop-loss 127.65 USD (-4,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €48,23. Ter oriëntatie: 2x het risico winst ligt bij 144.41 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Sanofi (SAN.PA): instapmoment **neutraal**

- **Waarom sterk:** Sanofi steeg +35,0% in 3 maanden en +15,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 3,5% per dag.
- **Instapmoment:** de koers staat +4,9% van het 20-daags gemiddelde, RSI 73.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 7 stuks rond 98.94 EUR (inzet €692,58), stop-loss 92.03 EUR (-7,0%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,34. Ter oriëntatie: 2x het risico winst ligt bij 112.75 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Heineken (HEIA.AS): instapmoment **gunstig**

- **Waarom sterk:** Heineken steeg +22,7% in 3 maanden en +2,4% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,0x het normale volume; beweegt gemiddeld 1,5% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+1,6% van het 20-daags gemiddelde, RSI 62).
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 19 stuks rond 86.30 EUR (inzet €1.639,76), stop-loss 83.68 EUR (-3,0%). Maximaal verlies als de stop wordt geraakt: ongeveer €51,89. Ter oriëntatie: 2x het risico winst ligt bij 91.55 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. DSM-Firmenich (DSFIR.AS): instapmoment **opgelopen**

- **Waarom sterk:** DSM-Firmenich steeg +31,5% in 3 maanden en +10,6% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,8x het normale volume; beweegt gemiddeld 1,9% per dag.
- **Instapmoment:** de koers staat +6,2% van het 20-daags gemiddelde (3,3x de normale dagbeweging) en RSI is 74; na zo'n sprint volgt vaak eerst een terugval.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 11 stuks rond 116.96 EUR (inzet €1.286,54), stop-loss 112.60 EUR (-3,7%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,93. Ter oriëntatie: 2x het risico winst ligt bij 125.67 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Costco (COST): instapmoment **gunstig**

- **Waarom sterk:** Costco steeg +23,4% in 3 maanden en +4,3% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,0x het normale volume; beweegt gemiddeld 1,7% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+0,8% van het 20-daags gemiddelde, RSI 58).
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 1 stuk rond 1081.79 USD (inzet €994,92), stop-loss 1045.63 USD (-3,3%). Maximaal verlies als de stop wordt geraakt: ongeveer €35,25. Ter oriëntatie: 2x het risico winst ligt bij 1154.10 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 10 afgesloten trades: 3 met winst (30%), gemiddeld -0,47 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€205,21.
- Pas vanaf 20 trades trekt de bot conclusies over welke omstandigheden goed of slecht uitpakken; met minder is het vooral toeval. Het wekelijkse onderzoek (zaterdag) doet dat.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: de bot is nog bezig met bewijzen. Blijven oefenen.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 42 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe +2,97% |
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
| OR.PA | 2 | 446.42 EUR | 446.63 | 2026-11-04 |
| PG | 8 | 167.40 USD | 169.42 | 2026-11-04 |
| BRK-B | 2 | 574.91 USD | 556.76 | 2026-11-18 |
| AI.PA | 8 | 189.91 EUR | 187.58 | 2026-11-18 |
| PHIA.AS | 35 | 26.85 EUR | 26.61 | 2026-11-19 |
| KO | 15 | 95.99 USD | 92.44 | 2026-11-30 |
| BAYN.DE | 14 | 52.61 EUR | 50.09 | 2026-11-30 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | DIS | 0.160 | +25.8% | +11.8% |
| 2 | SAN.PA | 0.155 | +35.0% | +15.1% |
| 3 | HEIA.AS | 0.145 | +22.7% | +2.4% |
| 4 | DSFIR.AS | 0.141 | +31.5% | +10.6% |
| 5 | COST | 0.135 | +23.4% | +4.3% |
| 6 | WKL.AS | 0.133 | +42.4% | +7.9% |
| 7 | PG | 0.129 | +24.3% | +4.9% |
| 8 | AI.PA | 0.117 | +15.9% | +1.4% |
| 9 | PANW | 0.114 | +34.7% | +37.8% |
| 10 | OR.PA | 0.113 | +22.3% | +4.6% |

## Afgesloten trades

10 trades, 3 winst (30%), totaal €-205.21 na kosten.
