# Trend-agent rapport 2026-12-14

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** OK  
**Waarde:** €9,916.37  
**Kas:** €939.77  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -0.84%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 126,28, 2,0% boven het 200-daags gemiddelde (123,76); de afgelopen maand -3,2%. Trend: **stijgend**.
- **Beweeglijkheid:** 25% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 67 van de 129 instrumenten staan boven hun 200-daags gemiddelde (52%; EU 36 van 60, US 31 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 92; niet gestegen over 1 of 3 maanden: 104; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 16. Koopbare trends: **16**.

**Wat de bot eruit haalt**

- De markt stijgt, maar gedragen door een minderheid van de aandelen: kwetsbaarder dan het lijkt.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- De sterkste trends zijn vooral Europese instrumenten.
- Sterk zonder ver weggelopen te zijn: HEIA.AS.
- Gekocht vandaag: DIS, UNA.AS.

## Vandaag gedaan

- SELL 2 x ABBV @ 286.44 (trend gebroken (slot onder 50-daags gemiddelde), resultaat €+11.28)
- PG: stop omhoog van 169.81 naar 169.96
- BRK-B: stop omhoog van 557.41 naar 558.15
- SELL 15 x KO @ 93.38 (trend gebroken (slot onder 50-daags gemiddelde), resultaat €-16.75)
- BUY 10 x DIS @ 132.28 (trend OK: 3m +24.2%, 1m +11.8%, volume x1.34)
- DSFIR.AS: overgeslagen (patroonfilter: geen terugval in de laatste week)
- WKL.AS: overgeslagen (patroonfilter: geen terugval in de laatste week)
- PANW: overgeslagen (één aandeel past niet binnen het risicobudget)
- BUY 24 x UNA.AS @ 61.60 (trend OK: 3m +14.6%, 1m +2.8%, volume x1.08)

## Waarom

- **SELL ABBV**: trend gebroken (slot onder 50-daags gemiddelde). Omstandigheden: RSI 47, MACD-histogram -0.18%, ATR 2.1% per dag, +16.9% boven SMA200, markt stijgend-hoog, R = +0.45 na 46 dagen
- **SELL KO**: trend gebroken (slot onder 50-daags gemiddelde). Omstandigheden: RSI 42, MACD-histogram -0.46%, ATR 1.7% per dag, +11.1% boven SMA200, markt stijgend-hoog, R = -0.34 na 14 dagen
- **BUY DIS**: trend OK: 3m +24.2%, 1m +11.8%, volume x1.34. Omstandigheden: RSI 70, MACD-histogram -0.01%, ATR 1.9% per dag, +25.3% boven SMA200, markt stijgend-hoog
- **BUY UNA.AS**: trend OK: 3m +14.6%, 1m +2.8%, volume x1.08. Omstandigheden: RSI 61, MACD-histogram -0.01%, ATR 1.6% per dag, +15.3% boven SMA200, markt stijgend-hoog

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| OR.PA | 446.42 EUR | 463.70 | €34,55 (+3,9%) | 446.62 | +3,8% | -€0,60 verlies |
| PG | 167.40 USD | 172.72 | €95,27 (+3,2%) | 169.96 | +1,6% | €73,70 winst vastgezet |
| BRK-B | 574.91 USD | 561.38 | -€4,70 (-2,4%) | 558.15 | +0,6% | -€11,71 verlies |
| BAYN.DE | 52.61 EUR | 55.94 | €46,67 (+6,3%) | 50.70 | +10,3% | -€27,65 verlies |
| SAN.PA | 97.35 EUR | 98.24 | €6,24 (+0,9%) | 90.47 | +8,6% | -€49,14 verlies |
| HEIA.AS | 85.78 EUR | 85.62 | -€2,93 (-0,2%) | 83.13 | +3,0% | -€48,83 verlies |
| DIS | 132.28 USD | 132.21 | -€0,61 (-0,1%) | 127.37 | +3,8% | -€46,61 verlies |
| UNA.AS | 61.60 EUR | 61.57 | -€0,74 (-0,1%) | 59.59 | +3,3% | -€49,34 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €233,88 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -1,70% (grens -10%; top was €10.088,21)
- Vandaag: +0,11% (grens -2%)
- Verliestrades op rij: 1 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Disney (DIS): instapmoment **neutraal**

- **Waarom sterk:** Disney steeg +24,2% in 3 maanden en +11,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,3x het normale volume; beweegt gemiddeld 1,9% per dag.
- **Instapmoment:** de koers staat +3,6% van het 20-daags gemiddelde, RSI 70.
- **Status:** vandaag gekocht door de bot.
- **Plan van de bot:** koop 10 stuks rond 132.28 USD (inzet €1.230,43), stop-loss 127.37 USD (-3,7%). Maximaal verlies als de stop wordt geraakt: ongeveer €47,61. Ter oriëntatie: 2x het risico winst ligt bij 142.08 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Sanofi (SAN.PA): instapmoment **neutraal**

- **Waarom sterk:** Sanofi steeg +32,1% in 3 maanden en +12,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 3,0% per dag.
- **Instapmoment:** de koers staat +3,2% van het 20-daags gemiddelde, RSI 68.
- **Status:** al in bezit.
- **Plan van de bot:** koop 8 stuks rond 98.29 EUR (inzet €786,31), stop-loss 92.43 EUR (-6,0%). Maximaal verlies als de stop wordt geraakt: ongeveer €48,83. Ter oriëntatie: 2x het risico winst ligt bij 110.00 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. DSM-Firmenich (DSFIR.AS): instapmoment **neutraal**

- **Waarom sterk:** DSM-Firmenich steeg +28,2% in 3 maanden en +11,4% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 2,1% per dag.
- **Instapmoment:** de koers staat +5,1% van het 20-daags gemiddelde, RSI 74.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 10 stuks rond 117.71 EUR (inzet €1.177,09), stop-loss 112.83 EUR (-4,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,82. Ter oriëntatie: 2x het risico winst ligt bij 127.47 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Heineken (HEIA.AS): instapmoment **gunstig**

- **Waarom sterk:** Heineken steeg +19,4% in 3 maanden en +1,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,1x het normale volume; beweegt gemiddeld 1,5% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+0,6% van het 20-daags gemiddelde, RSI 58).
- **Status:** al in bezit.
- **Plan van de bot:** koop 19 stuks rond 85.66 EUR (inzet €1.627,59), stop-loss 83.09 EUR (-3,0%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,97. Ter oriëntatie: 2x het risico winst ligt bij 90.82 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Wolters Kluwer (WKL.AS): instapmoment **neutraal**

- **Waarom sterk:** Wolters Kluwer steeg +37,7% in 3 maanden en +4,4% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 2,0% per dag.
- **Instapmoment:** de koers staat +4,8% van het 20-daags gemiddelde, RSI 68.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 12 stuks rond 94.87 EUR (inzet €1.138,41), stop-loss 90.98 EUR (-4,1%). Maximaal verlies als de stop wordt geraakt: ongeveer €48,68. Ter oriëntatie: 2x het risico winst ligt bij 102.65 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 14 afgesloten trades: 4 met winst (29%), gemiddeld -0,38 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€249,36.
- Pas vanaf 20 trades trekt de bot conclusies over welke omstandigheden goed of slecht uitpakken; met minder is het vooral toeval. Het wekelijkse onderzoek (zaterdag) doet dat.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: de bot is nog bezig met bewijzen. Blijven oefenen.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 45 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe +3,54% |
| Grootste daling onder 5% | ✅ | grootste daling tot nu toe -2,97% |
| Genoeg afgesloten trades | ⏳ | 14 van 20 |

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
| PG | 8 | 167.40 USD | 169.96 | 2026-11-04 |
| BRK-B | 2 | 574.91 USD | 558.15 | 2026-11-18 |
| BAYN.DE | 14 | 52.61 EUR | 50.70 | 2026-11-30 |
| SAN.PA | 7 | 97.35 EUR | 90.47 | 2026-12-10 |
| HEIA.AS | 18 | 85.78 EUR | 83.13 | 2026-12-10 |
| DIS | 10 | 132.28 USD | 127.37 | 2026-12-14 |
| UNA.AS | 24 | 61.60 EUR | 59.59 | 2026-12-14 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | DIS | 0.165 | +24.2% | +11.8% |
| 2 | SAN.PA | 0.143 | +32.1% | +12.1% |
| 3 | DSFIR.AS | 0.132 | +28.2% | +11.4% |
| 4 | HEIA.AS | 0.132 | +19.4% | +1.1% |
| 5 | WKL.AS | 0.124 | +37.7% | +4.4% |
| 6 | OR.PA | 0.103 | +21.4% | +2.8% |
| 7 | PG | 0.094 | +18.5% | +2.8% |
| 8 | PANW | 0.091 | +14.7% | +33.3% |
| 9 | UNA.AS | 0.089 | +14.6% | +2.8% |
| 10 | AKZA.AS | 0.085 | +17.1% | +6.3% |

## Afgesloten trades

14 trades, 4 winst (29%), totaal €-249.36 na kosten.
