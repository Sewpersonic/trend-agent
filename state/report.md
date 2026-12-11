# Trend-agent rapport 2026-12-10

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** OK  
**Waarde:** €9,893.94  
**Kas:** €1,816.76  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -1.06%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 127,03, 2,8% boven het 200-daags gemiddelde (123,63); de afgelopen maand -3,0%. Trend: **stijgend**.
- **Beweeglijkheid:** 25% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 76 van de 129 instrumenten staan boven hun 200-daags gemiddelde (59%; EU 41 van 60, US 35 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 90; niet gestegen over 1 of 3 maanden: 97; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 20. Koopbare trends: **20**.

**Wat de bot eruit haalt**

- De markt stijgt, maar gedragen door een minderheid van de aandelen: kwetsbaarder dan het lijkt.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- Sterk zonder ver weggelopen te zijn: HEIA.AS, COST.
- Gekocht vandaag: SAN.PA, HEIA.AS.

## Vandaag gedaan

- PG: stop omhoog van 169.42 naar 169.50
- SELL 8 x AI.PA @ 187.49 (stop-loss geraakt, resultaat €-21.40)
- SELL 35 x PHIA.AS @ 26.42 (stop-loss geraakt, resultaat €-17.28)
- BAYN.DE: stop omhoog van 50.09 naar 50.21
- DIS: overgeslagen (patroonfilter: geen terugval in de laatste week)
- BUY 7 x SAN.PA @ 97.35 (trend OK: 3m +29.0%, 1m +12.3%, volume x1.17)
- BUY 18 x HEIA.AS @ 85.78 (trend OK: 3m +19.0%, 1m +2.9%, volume x1.05)

## Waarom

- **SELL AI.PA**: stop-loss geraakt. Omstandigheden: RSI 43, MACD-histogram -0.43%, ATR 1.4% per dag, +9.8% boven SMA200, markt stijgend-hoog, R = -0.45 na 22 dagen
- **SELL PHIA.AS**: stop-loss geraakt. Omstandigheden: RSI 43, MACD-histogram -0.84%, ATR 1.9% per dag, +10.6% boven SMA200, markt stijgend-hoog, R = -0.35 na 21 dagen
- **BUY SAN.PA**: trend OK: 3m +29.0%, 1m +12.3%, volume x1.17. Omstandigheden: RSI 66, MACD-histogram -0.36%, ATR 3.5% per dag, +25.7% boven SMA200, markt stijgend-hoog
- **BUY HEIA.AS**: trend OK: 3m +19.0%, 1m +2.9%, volume x1.05. Omstandigheden: RSI 59, MACD-histogram -0.23%, ATR 1.6% per dag, +17.6% boven SMA200, markt stijgend-hoog

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| ABBV | 290.94 USD | 293.04 | €21,52 (+0,7%) | 281.15 | +4,2% | -€1,43 verlies |
| OR.PA | 446.42 EUR | 457.75 | €22,65 (+2,5%) | 446.62 | +2,5% | -€0,60 verlies |
| PG | 167.40 USD | 173.73 | €93,20 (+3,8%) | 169.50 | +2,5% | €60,93 winst vastgezet |
| BRK-B | 574.91 USD | 563.55 | -€8,44 (-2,0%) | 556.76 | +1,2% | -€21,98 verlies |
| KO | 95.99 USD | 95.18 | €0,47 (-0,8%) | 92.44 | +3,0% | -€38,48 verlies |
| BAYN.DE | 52.61 EUR | 53.86 | €17,55 (+2,4%) | 50.21 | +7,3% | -€34,55 verlies |
| SAN.PA | 97.35 EUR | 97.30 | -€0,34 (-0,1%) | 90.47 | +7,5% | -€49,14 verlies |
| HEIA.AS | 85.78 EUR | 85.74 | -€0,77 (-0,1%) | 83.13 | +3,1% | -€48,83 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €195,01 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -1,93% (grens -10%; top was €10.088,21)
- Vandaag: -1,23% (grens -2%)
- Verliestrades op rij: 2 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Disney (DIS): instapmoment **neutraal**

- **Waarom sterk:** Disney steeg +24,3% in 3 maanden en +11,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,3x het normale volume; beweegt gemiddeld 2,1% per dag.
- **Instapmoment:** de koers staat +4,6% van het 20-daags gemiddelde, RSI 72.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 9 stuks rond 132.48 USD (inzet €1.100,84), stop-loss 127.02 USD (-4,1%). Maximaal verlies als de stop wordt geraakt: ongeveer €47,32. Ter oriëntatie: 2x het risico winst ligt bij 143.38 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Sanofi (SAN.PA): instapmoment **neutraal**

- **Waarom sterk:** Sanofi steeg +29,0% in 3 maanden en +12,3% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 3,5% per dag.
- **Instapmoment:** de koers staat +2,9% van het 20-daags gemiddelde, RSI 66.
- **Status:** vandaag gekocht door de bot.
- **Plan van de bot:** koop 7 stuks rond 97.35 EUR (inzet €681,44), stop-loss 90.47 EUR (-7,1%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,14. Ter oriëntatie: 2x het risico winst ligt bij 111.10 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Heineken (HEIA.AS): instapmoment **gunstig**

- **Waarom sterk:** Heineken steeg +19,0% in 3 maanden en +2,9% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,0x het normale volume; beweegt gemiddeld 1,6% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+0,9% van het 20-daags gemiddelde, RSI 59).
- **Status:** vandaag gekocht door de bot.
- **Plan van de bot:** koop 18 stuks rond 85.78 EUR (inzet €1.544,09), stop-loss 83.13 EUR (-3,1%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,83. Ter oriëntatie: 2x het risico winst ligt bij 91.10 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. DSM-Firmenich (DSFIR.AS): instapmoment **neutraal**

- **Waarom sterk:** DSM-Firmenich steeg +28,3% in 3 maanden en +9,9% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,8x het normale volume; beweegt gemiddeld 1,9% per dag.
- **Instapmoment:** de koers staat +5,3% van het 20-daags gemiddelde, RSI 73.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 11 stuks rond 116.66 EUR (inzet €1.283,24), stop-loss 112.18 EUR (-3,8%). Maximaal verlies als de stop wordt geraakt: ongeveer €51,26. Ter oriëntatie: 2x het risico winst ligt bij 125.62 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Costco (COST): instapmoment **gunstig**

- **Waarom sterk:** Costco steeg +21,3% in 3 maanden en +2,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,0x het normale volume; beweegt gemiddeld 1,8% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (-0,5% van het 20-daags gemiddelde, RSI 52).
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 1 stuk rond 1066.85 USD (inzet €985,03), stop-loss 1029.57 USD (-3,5%). Maximaal verlies als de stop wordt geraakt: ongeveer €36,42. Ter oriëntatie: 2x het risico winst ligt bij 1141.42 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 12 afgesloten trades: 3 met winst (25%), gemiddeld -0,46 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€243,89.
- Pas vanaf 20 trades trekt de bot conclusies over welke omstandigheden goed of slecht uitpakken; met minder is het vooral toeval. Het wekelijkse onderzoek (zaterdag) doet dat.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: de bot is nog bezig met bewijzen. Blijven oefenen.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 43 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe +2,75% |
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
| ABBV | 2 | 290.94 USD | 281.15 | 2026-10-29 |
| OR.PA | 2 | 446.42 EUR | 446.63 | 2026-11-04 |
| PG | 8 | 167.40 USD | 169.50 | 2026-11-04 |
| BRK-B | 2 | 574.91 USD | 556.76 | 2026-11-18 |
| KO | 15 | 95.99 USD | 92.44 | 2026-11-30 |
| BAYN.DE | 14 | 52.61 EUR | 50.21 | 2026-11-30 |
| SAN.PA | 7 | 97.35 EUR | 90.47 | 2026-12-10 |
| HEIA.AS | 18 | 85.78 EUR | 83.13 | 2026-12-10 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | DIS | 0.155 | +24.3% | +11.1% |
| 2 | SAN.PA | 0.130 | +29.0% | +12.3% |
| 3 | HEIA.AS | 0.130 | +19.0% | +2.9% |
| 4 | DSFIR.AS | 0.129 | +28.3% | +9.9% |
| 5 | COST | 0.119 | +21.3% | +2.8% |
| 6 | PANW | 0.109 | +32.8% | +34.6% |
| 7 | WKL.AS | 0.109 | +32.4% | +5.9% |
| 8 | PG | 0.104 | +20.4% | +3.0% |
| 9 | OR.PA | 0.092 | +19.1% | +2.5% |
| 10 | MUV2.DE | 0.086 | +15.0% | +3.1% |

## Afgesloten trades

12 trades, 3 winst (25%), totaal €-243.89 na kosten.
