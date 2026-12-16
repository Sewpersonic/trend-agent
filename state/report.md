# Trend-agent rapport 2026-12-15

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** OK  
**Waarde:** €9,870.52  
**Kas:** €803.72  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -1.29%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 124,32, 0,4% boven het 200-daags gemiddelde (123,82); de afgelopen maand -4,4%. Trend: **stijgend**.
- **Beweeglijkheid:** 25% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 62 van de 129 instrumenten staan boven hun 200-daags gemiddelde (48%; EU 33 van 60, US 29 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 97; niet gestegen over 1 of 3 maanden: 105; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 15. Koopbare trends: **15**.

**Wat de bot eruit haalt**

- De markt stijgt, maar gedragen door een minderheid van de aandelen: kwetsbaarder dan het lijkt.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- De sterkste trends zijn vooral Europese instrumenten.
- Sterk zonder ver weggelopen te zijn: DIS, HEIA.AS.
- Gekocht vandaag: DSFIR.AS.

## Vandaag gedaan

- PG: stop omhoog van 169.96 naar 170.40
- SELL 2 x BRK-B @ 557.87 (stop-loss geraakt, resultaat €-10.56)
- BAYN.DE: stop omhoog van 50.70 naar 51.70
- SAN.PA: stop omhoog van 90.47 naar 90.79
- BUY 10 x DSFIR.AS @ 117.46 (trend OK: 3m +27.1%, 1m +12.7%, volume x0.90)

## Waarom

- **SELL BRK-B**: stop-loss geraakt. Omstandigheden: RSI 38, MACD-histogram -0.72%, ATR 1.4% per dag, +9.0% boven SMA200, markt stijgend-hoog, R = -0.24 na 27 dagen
- **BUY DSFIR.AS**: trend OK: 3m +27.1%, 1m +12.7%, volume x0.90. Omstandigheden: RSI 73, MACD-histogram +0.59%, ATR 2.0% per dag, +38.4% boven SMA200, markt stijgend-hoog

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| OR.PA | 446.42 EUR | 461.15 | €29,45 (+3,3%) | 446.62 | +3,2% | -€0,60 verlies |
| PG | 167.40 USD | 171.86 | €92,17 (+2,7%) | 170.40 | +0,9% | €80,28 winst vastgezet |
| BAYN.DE | 52.61 EUR | 56.48 | €54,23 (+7,4%) | 51.70 | +9,2% | -€13,73 verlies |
| SAN.PA | 97.35 EUR | 98.72 | €9,60 (+1,4%) | 90.79 | +8,7% | -€46,92 verlies |
| HEIA.AS | 85.78 EUR | 85.22 | -€10,13 (-0,7%) | 83.13 | +2,5% | -€48,83 verlies |
| DIS | 132.28 USD | 129.72 | -€20,66 (-1,9%) | 127.37 | +1,8% | -€43,55 verlies |
| UNA.AS | 61.60 EUR | 60.95 | -€15,62 (-1,1%) | 59.59 | +2,3% | -€49,34 verlies |
| DSFIR.AS | 117.46 EUR | 117.40 | -€0,59 (-0,1%) | 112.65 | +4,2% | -€49,11 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €252,08 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -2,16% (grens -10%; top was €10.088,21)
- Vandaag: -0,46% (grens -2%)
- Verliestrades op rij: 2 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Disney (DIS): instapmoment **gunstig**

- **Waarom sterk:** Disney steeg +21,2% in 3 maanden en +9,0% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,3x het normale volume; beweegt gemiddeld 1,9% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+1,5% van het 20-daags gemiddelde, RSI 61).
- **Status:** al in bezit.
- **Plan van de bot:** koop 10 stuks rond 129.78 USD (inzet €1.210,37), stop-loss 124.72 USD (-3,9%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,23. Ter oriëntatie: 2x het risico winst ligt bij 139.91 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Sanofi (SAN.PA): instapmoment **neutraal**

- **Waarom sterk:** Sanofi steeg +31,2% in 3 maanden en +11,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 2,7% per dag.
- **Instapmoment:** de koers staat +3,3% van het 20-daags gemiddelde, RSI 69.
- **Status:** al in bezit.
- **Plan van de bot:** koop 9 stuks rond 98.77 EUR (inzet €888,92), stop-loss 93.48 EUR (-5,3%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,58. Ter oriëntatie: 2x het risico winst ligt bij 109.34 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. DSM-Firmenich (DSFIR.AS): instapmoment **neutraal**

- **Waarom sterk:** DSM-Firmenich steeg +27,1% in 3 maanden en +12,7% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 2,0% per dag.
- **Instapmoment:** de koers staat +4,4% van het 20-daags gemiddelde, RSI 73.
- **Status:** vandaag gekocht door de bot.
- **Plan van de bot:** koop 10 stuks rond 117.46 EUR (inzet €1.174,59), stop-loss 112.65 EUR (-4,1%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,11. Ter oriëntatie: 2x het risico winst ligt bij 127.08 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Heineken (HEIA.AS): instapmoment **gunstig**

- **Waarom sterk:** Heineken steeg +19,4% in 3 maanden en +0,2% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,1x het normale volume; beweegt gemiddeld 1,5% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+0,1% van het 20-daags gemiddelde, RSI 55).
- **Status:** al in bezit.
- **Plan van de bot:** koop 19 stuks rond 85.26 EUR (inzet €1.619,99), stop-loss 82.75 EUR (-2,9%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,66. Ter oriëntatie: 2x het risico winst ligt bij 90.28 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Wolters Kluwer (WKL.AS): instapmoment **neutraal**

- **Waarom sterk:** Wolters Kluwer steeg +35,8% in 3 maanden en +4,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 2,1% per dag.
- **Instapmoment:** de koers staat +4,6% van het 20-daags gemiddelde, RSI 68.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 12 stuks rond 95.23 EUR (inzet €1.142,73), stop-loss 91.25 EUR (-4,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,71. Ter oriëntatie: 2x het risico winst ligt bij 103.18 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 15 afgesloten trades: 4 met winst (27%), gemiddeld -0,37 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€259,92.
- Pas vanaf 20 trades trekt de bot conclusies over welke omstandigheden goed of slecht uitpakken; met minder is het vooral toeval. Het wekelijkse onderzoek (zaterdag) doet dat.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: de bot is nog bezig met bewijzen. Blijven oefenen.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 46 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe +4,57% |
| Grootste daling onder 5% | ✅ | grootste daling tot nu toe -2,97% |
| Genoeg afgesloten trades | ⏳ | 15 van 20 |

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
| OR.PA | 2 | 446.42 EUR | 446.63 | 2026-11-04 |
| PG | 8 | 167.40 USD | 170.40 | 2026-11-04 |
| BAYN.DE | 14 | 52.61 EUR | 51.70 | 2026-11-30 |
| SAN.PA | 7 | 97.35 EUR | 90.79 | 2026-12-10 |
| HEIA.AS | 18 | 85.78 EUR | 83.13 | 2026-12-10 |
| DIS | 10 | 132.28 USD | 127.37 | 2026-12-14 |
| UNA.AS | 24 | 61.60 EUR | 59.59 | 2026-12-14 |
| DSFIR.AS | 10 | 117.46 EUR | 112.65 | 2026-12-15 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | DIS | 0.142 | +21.2% | +9.0% |
| 2 | SAN.PA | 0.140 | +31.2% | +11.8% |
| 3 | DSFIR.AS | 0.131 | +27.1% | +12.7% |
| 4 | HEIA.AS | 0.131 | +19.4% | +0.2% |
| 5 | WKL.AS | 0.119 | +35.8% | +4.8% |
| 6 | OR.PA | 0.101 | +21.3% | +2.4% |
| 7 | IBE.MC | 0.101 | +13.8% | +1.0% |
| 8 | PANW | 0.097 | +17.0% | +36.4% |
| 9 | AKZA.AS | 0.092 | +18.7% | +6.1% |
| 10 | PG | 0.085 | +17.7% | +1.2% |

## Afgesloten trades

15 trades, 4 winst (27%), totaal €-259.92 na kosten.
