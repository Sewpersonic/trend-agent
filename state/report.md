# Trend-agent rapport 2026-12-16

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** OK  
**Waarde:** €9,756.82  
**Kas:** €947.93  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -2.43%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 123,96, 0,1% boven het 200-daags gemiddelde (123,87); de afgelopen maand -2,5%. Trend: **stijgend**.
- **Beweeglijkheid:** 25% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 62 van de 129 instrumenten staan boven hun 200-daags gemiddelde (48%; EU 31 van 60, US 31 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 99; niet gestegen over 1 of 3 maanden: 104; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 17. Koopbare trends: **17**.

**Wat de bot eruit haalt**

- De markt stijgt, maar gedragen door een minderheid van de aandelen: kwetsbaarder dan het lijkt.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- De sterkste trends zijn vooral Europese instrumenten.
- Sterk zonder ver weggelopen te zijn: SAN.PA, DIS, WKL.AS, HEIA.AS.
- Gekocht vandaag: DIS, WKL.AS.

## Vandaag gedaan

- SELL 8 x PG @ 170.17 (stop-loss geraakt, resultaat €+82.23)
- BAYN.DE: stop omhoog van 51.70 naar 51.92
- SAN.PA: stop omhoog van 90.79 naar 90.95
- SELL 10 x DIS @ 126.60 (stop-loss geraakt, resultaat €-47.49)
- BUY 10 x DIS @ 126.30 (trend OK: 3m +20.8%, 1m +7.2%, volume x1.31)
- BUY 12 x WKL.AS @ 94.07 (trend OK: 3m +37.9%, 1m +6.6%, volume x0.85)

## Waarom

- **SELL PG**: stop-loss geraakt. Omstandigheden: RSI 56, MACD-histogram -0.49%, ATR 1.4% per dag, +15.3% boven SMA200, markt stijgend-hoog, R = +1.65 na 42 dagen
- **SELL DIS**: stop-loss geraakt. Omstandigheden: RSI 54, MACD-histogram -0.53%, ATR 2.0% per dag, +20.3% boven SMA200, markt stijgend-hoog, R = -1.02 na 2 dagen
- **BUY DIS**: trend OK: 3m +20.8%, 1m +7.2%, volume x1.31. Omstandigheden: RSI 54, MACD-histogram -0.53%, ATR 2.0% per dag, +20.3% boven SMA200, markt stijgend-hoog
- **BUY WKL.AS**: trend OK: 3m +37.9%, 1m +6.6%, volume x0.85. Omstandigheden: RSI 63, MACD-histogram +0.27%, ATR 2.1% per dag, +35.1% boven SMA200, markt stijgend-hoog

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| OR.PA | 446.42 EUR | 453.90 | €14,95 (+1,7%) | 446.62 | +1,6% | -€0,60 verlies |
| BAYN.DE | 52.61 EUR | 55.20 | €36,31 (+4,9%) | 51.92 | +6,3% | -€10,67 verlies |
| SAN.PA | 97.35 EUR | 97.58 | €1,62 (+0,2%) | 90.95 | +7,3% | -€45,78 verlies |
| HEIA.AS | 85.78 EUR | 84.44 | -€24,17 (-1,6%) | 83.13 | +1,6% | -€48,83 verlies |
| UNA.AS | 61.60 EUR | 60.54 | -€25,46 (-1,7%) | 59.59 | +1,6% | -€49,34 verlies |
| DSFIR.AS | 117.46 EUR | 116.25 | -€12,09 (-1,0%) | 112.65 | +3,2% | -€49,11 verlies |
| DIS | 126.30 USD | 126.24 | -€0,59 (-0,1%) | 121.30 | +4,1% | -€47,85 verlies |
| WKL.AS | 94.07 EUR | 94.02 | -€0,56 (-0,1%) | 90.15 | +4,3% | -€47,95 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €300,13 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -3,28% (grens -10%; top was €10.088,21)
- Vandaag: -1,15% (grens -2%)
- Verliestrades op rij: 1 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Sanofi (SAN.PA): instapmoment **gunstig**

- **Waarom sterk:** Sanofi steeg +31,8% in 3 maanden en +12,7% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 2,6% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+1,9% van het 20-daags gemiddelde, RSI 63).
- **Status:** al in bezit.
- **Plan van de bot:** koop 9 stuks rond 97.63 EUR (inzet €878,66), stop-loss 92.45 EUR (-5,3%). Maximaal verlies als de stop wordt geraakt: ongeveer €48,61. Ter oriëntatie: 2x het risico winst ligt bij 107.99 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Disney (DIS): instapmoment **gunstig**

- **Waarom sterk:** Disney steeg +20,8% in 3 maanden en +7,2% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,3x het normale volume; beweegt gemiddeld 2,0% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (-0,4% van het 20-daags gemiddelde, RSI 54).
- **Status:** vandaag gekocht door de bot.
- **Plan van de bot:** koop 10 stuks rond 126.30 USD (inzet €1.182,20), stop-loss 121.30 USD (-4,0%). Maximaal verlies als de stop wordt geraakt: ongeveer €48,85. Ter oriëntatie: 2x het risico winst ligt bij 136.31 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Wolters Kluwer (WKL.AS): instapmoment **gunstig**

- **Waarom sterk:** Wolters Kluwer steeg +37,9% in 3 maanden en +6,6% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 2,1% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+3,0% van het 20-daags gemiddelde, RSI 63).
- **Status:** vandaag gekocht door de bot.
- **Plan van de bot:** koop 12 stuks rond 94.07 EUR (inzet €1.128,80), stop-loss 90.15 EUR (-4,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €48,95. Ter oriëntatie: 2x het risico winst ligt bij 101.89 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Heineken (HEIA.AS): instapmoment **gunstig**

- **Waarom sterk:** Heineken steeg +19,4% in 3 maanden en +0,2% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,1x het normale volume; beweegt gemiddeld 1,4% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (-0,8% van het 20-daags gemiddelde, RSI 50).
- **Status:** al in bezit.
- **Plan van de bot:** koop 20 stuks rond 84.48 EUR (inzet €1.689,64), stop-loss 82.05 EUR (-2,9%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,63. Ter oriëntatie: 2x het risico winst ligt bij 89.35 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. DSM-Firmenich (DSFIR.AS): instapmoment **neutraal**

- **Waarom sterk:** DSM-Firmenich steeg +26,1% in 3 maanden en +12,2% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 2,1% per dag.
- **Instapmoment:** de koers staat +3,0% van het 20-daags gemiddelde, RSI 68.
- **Status:** al in bezit.
- **Plan van de bot:** koop 9 stuks rond 116.31 EUR (inzet €1.046,77), stop-loss 111.32 EUR (-4,3%). Maximaal verlies als de stop wordt geraakt: ongeveer €46,90. Ter oriëntatie: 2x het risico winst ligt bij 126.29 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 17 afgesloten trades: 5 met winst (29%), gemiddeld -0,29 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€225,18.
- Pas vanaf 20 trades trekt de bot conclusies over welke omstandigheden goed of slecht uitpakken; met minder is het vooral toeval. Het wekelijkse onderzoek (zaterdag) doet dat.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: de bot is nog bezig met bewijzen. Blijven oefenen.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 47 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe +3,70% |
| Grootste daling onder 5% | ✅ | grootste daling tot nu toe -3,28% |
| Genoeg afgesloten trades | ⏳ | 17 van 20 |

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
| BAYN.DE | 14 | 52.61 EUR | 51.92 | 2026-11-30 |
| SAN.PA | 7 | 97.35 EUR | 90.95 | 2026-12-10 |
| HEIA.AS | 18 | 85.78 EUR | 83.13 | 2026-12-10 |
| UNA.AS | 24 | 61.60 EUR | 59.59 | 2026-12-14 |
| DSFIR.AS | 10 | 117.46 EUR | 112.65 | 2026-12-15 |
| DIS | 10 | 126.30 USD | 121.30 | 2026-12-16 |
| WKL.AS | 12 | 94.07 EUR | 90.15 | 2026-12-16 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | SAN.PA | 0.143 | +31.8% | +12.7% |
| 2 | DIS | 0.133 | +20.8% | +7.2% |
| 3 | WKL.AS | 0.132 | +37.9% | +6.6% |
| 4 | HEIA.AS | 0.129 | +19.4% | +0.2% |
| 5 | DSFIR.AS | 0.125 | +26.1% | +12.2% |
| 6 | PANW | 0.111 | +21.4% | +44.0% |
| 7 | IBE.MC | 0.100 | +13.6% | +0.7% |
| 8 | OR.PA | 0.096 | +20.7% | +1.7% |
| 9 | KPN.AS | 0.085 | +15.8% | +4.1% |
| 10 | AKZA.AS | 0.085 | +17.9% | +4.8% |

## Afgesloten trades

17 trades, 5 winst (29%), totaal €-225.18 na kosten.
