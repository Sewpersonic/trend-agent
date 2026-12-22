# Trend-agent rapport 2026-12-21

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** GESTOPT  
**Waarde:** €9,741.93  
**Kas:** €4,762.61  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -2.58%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 130,62, 5,2% boven het 200-daags gemiddelde (124,13); de afgelopen maand +6,5%. Trend: **stijgend**.
- **Beweeglijkheid:** 22% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 76 van de 129 instrumenten staan boven hun 200-daags gemiddelde (59%; EU 37 van 60, US 39 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 85; niet gestegen over 1 of 3 maanden: 76; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 38. Koopbare trends: **38**.

**Wat de bot eruit haalt**

- De markt stijgt, maar gedragen door een minderheid van de aandelen: kwetsbaarder dan het lijkt.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- De sterkste trends zijn vooral Europese instrumenten.
- Sterk zonder ver weggelopen te zijn: DIS, SAN.PA, IBE.MC.
- Er waren trends, maar geen enkele paste binnen de risicoregels (zie Kansen voor de reden per ticker).

## Vandaag gedaan

- SAN.PA: stop omhoog van 92.30 naar 92.57
- DIS: stop omhoog van 121.30 naar 123.02

## Waarschuwingen

- Kill switch staat aan (4 verliestrades op rij). Geen aankopen; stop-losses blijven actief.

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| BAYN.DE | 52.61 EUR | 54.34 | €24,27 (+3,3%) | 51.92 | +4,7% | -€10,67 verlies |
| SAN.PA | 97.35 EUR | 97.62 | €1,90 (+0,3%) | 92.57 | +5,5% | -€34,42 verlies |
| DSFIR.AS | 117.46 EUR | 116.65 | -€8,09 (-0,7%) | 112.65 | +3,5% | -€49,11 verlies |
| DIS | 126.30 USD | 130.73 | €40,52 (+3,5%) | 123.02 | +6,3% | -€32,57 verlies |
| WKL.AS | 94.07 EUR | 95.50 | €17,20 (+1,5%) | 90.15 | +5,9% | -€47,95 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €174,72 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -3,43% (grens -10%; top was €10.088,21)
- Vandaag: +0,18% (grens -2%)
- Verliestrades op rij: 4 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Disney (DIS): instapmoment **gunstig**

- **Waarom sterk:** Disney steeg +26,9% in 3 maanden en +9,6% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,3x het normale volume; beweegt gemiddeld 2,0% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+2,7% van het 20-daags gemiddelde, RSI 63).
- **Status:** al in bezit.
- **Plan van de bot:** koop 10 stuks rond 130.80 USD (inzet €1.223,33), stop-loss 125.66 USD (-3,9%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,06. Ter oriëntatie: 2x het risico winst ligt bij 141.07 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Wolters Kluwer (WKL.AS): instapmoment **neutraal**

- **Waarom sterk:** Wolters Kluwer steeg +41,5% in 3 maanden en +11,2% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 2,0% per dag.
- **Instapmoment:** de koers staat +3,6% van het 20-daags gemiddelde, RSI 66.
- **Status:** al in bezit.
- **Plan van de bot:** koop 12 stuks rond 95.55 EUR (inzet €1.146,57), stop-loss 91.78 EUR (-4,0%). Maximaal verlies als de stop wordt geraakt: ongeveer €47,24. Ter oriëntatie: 2x het risico winst ligt bij 103.09 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Sanofi (SAN.PA): instapmoment **gunstig**

- **Waarom sterk:** Sanofi steeg +33,5% in 3 maanden en +15,0% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 2,1% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+1,6% van het 20-daags gemiddelde, RSI 62).
- **Status:** al in bezit.
- **Plan van de bot:** koop 11 stuks rond 97.67 EUR (inzet €1.074,36), stop-loss 93.57 EUR (-4,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €47,07. Ter oriëntatie: 2x het risico winst ligt bij 105.86 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Thales (HO.PA): instapmoment **neutraal**

- **Waarom sterk:** Thales steeg +17,1% in 3 maanden en +25,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,3x het normale volume; beweegt gemiddeld 2,8% per dag.
- **Instapmoment:** de koers staat +7,7% van het 20-daags gemiddelde, RSI 74.
- **Status:** niet gekocht: de kill switch staat aan.
- **Plan van de bot:** koop 3 stuks rond 278.44 EUR (inzet €835,32), stop-loss 262.87 EUR (-5,6%). Maximaal verlies als de stop wordt geraakt: ongeveer €48,71. Ter oriëntatie: 2x het risico winst ligt bij 309.58 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Iberdrola (IBE.MC): instapmoment **gunstig**

- **Waarom sterk:** Iberdrola steeg +16,7% in 3 maanden en +3,5% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 1,6% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+1,0% van het 20-daags gemiddelde, RSI 57).
- **Status:** niet gekocht: de kill switch staat aan.
- **Plan van de bot:** koop 64 stuks rond 23.48 EUR (inzet €1.502,83), stop-loss 22.73 EUR (-3,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,27. Ter oriëntatie: 2x het risico winst ligt bij 24.99 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 20 afgesloten trades: 5 met winst (25%), gemiddeld -0,36 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€328,86.
- Het wekelijkse onderzoek (zaterdag) zoekt in deze trades naar patronen. Zie `onderzoek/LAATSTE.md`.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: een eis wordt niet gehaald. Blijven oefenen en kijken waarom.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 50 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe -1,48% |
| Grootste daling onder 5% | ✅ | grootste daling tot nu toe -4,28% |
| Genoeg afgesloten trades | ✅ | 20 trades |
| Gemiddeld winst per trade | ❌ | gemiddeld -0,36 R |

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
| BAYN.DE | 14 | 52.61 EUR | 51.92 | 2026-11-30 |
| SAN.PA | 7 | 97.35 EUR | 92.57 | 2026-12-10 |
| DSFIR.AS | 10 | 117.46 EUR | 112.65 | 2026-12-15 |
| DIS | 10 | 126.30 USD | 123.02 | 2026-12-16 |
| WKL.AS | 12 | 94.07 EUR | 90.15 | 2026-12-16 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | DIS | 0.163 | +26.9% | +9.6% |
| 2 | WKL.AS | 0.154 | +41.5% | +11.2% |
| 3 | SAN.PA | 0.153 | +33.5% | +15.0% |
| 4 | HO.PA | 0.151 | +17.1% | +25.1% |
| 5 | IBE.MC | 0.142 | +16.7% | +3.5% |
| 6 | CSCO | 0.138 | +24.0% | +38.9% |
| 7 | KPN.AS | 0.125 | +20.3% | +9.0% |
| 8 | DSFIR.AS | 0.118 | +21.8% | +11.9% |
| 9 | V | 0.106 | +19.7% | +7.6% |
| 10 | ENEL.MI | 0.104 | +12.7% | +5.6% |

## Afgesloten trades

20 trades, 5 winst (25%), totaal €-328.86 na kosten.
