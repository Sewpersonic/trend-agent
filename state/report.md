# Trend-agent rapport 2026-12-18

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** GESTOPT  
**Waarde:** €9,724.03  
**Kas:** €4,762.61  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -2.76%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 130,08, 4,9% boven het 200-daags gemiddelde (124,04); de afgelopen maand +2,6%. Trend: **stijgend**.
- **Beweeglijkheid:** 25% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 73 van de 129 instrumenten staan boven hun 200-daags gemiddelde (57%; EU 35 van 60, US 38 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 85; niet gestegen over 1 of 3 maanden: 83; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 34. Koopbare trends: **34**.

**Wat de bot eruit haalt**

- De markt stijgt, maar gedragen door een minderheid van de aandelen: kwetsbaarder dan het lijkt.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- De sterkste trends zijn vooral Europese instrumenten.
- Sterk zonder ver weggelopen te zijn: DIS, SAN.PA, IBE.MC.
- Er waren trends, maar geen enkele paste binnen de risicoregels (zie Kansen voor de reden per ticker).

## Vandaag gedaan

- SAN.PA: stop omhoog van 92.00 naar 92.30

## Waarschuwingen

- Kill switch staat aan (4 verliestrades op rij). Geen aankopen; stop-losses blijven actief.

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| BAYN.DE | 52.61 EUR | 54.38 | €24,83 (+3,4%) | 51.92 | +4,8% | -€10,67 verlies |
| SAN.PA | 97.35 EUR | 97.31 | -€0,27 (-0,0%) | 92.30 | +5,4% | -€36,34 verlies |
| DSFIR.AS | 117.46 EUR | 116.85 | -€6,09 (-0,5%) | 112.65 | +3,7% | -€49,11 verlies |
| DIS | 126.30 USD | 129.14 | €21,27 (+2,2%) | 121.30 | +6,5% | -€52,81 verlies |
| WKL.AS | 94.07 EUR | 95.58 | €18,16 (+1,6%) | 90.15 | +6,0% | -€47,95 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €196,88 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -3,61% (grens -10%; top was €10.088,21)
- Vandaag: +0,70% (grens -2%)
- Verliestrades op rij: 4 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Wolters Kluwer (WKL.AS): instapmoment **neutraal**

- **Waarom sterk:** Wolters Kluwer steeg +43,0% in 3 maanden en +10,7% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 2,0% per dag.
- **Instapmoment:** de koers staat +4,0% van het 20-daags gemiddelde, RSI 66.
- **Status:** al in bezit.
- **Plan van de bot:** koop 12 stuks rond 95.63 EUR (inzet €1.147,53), stop-loss 91.85 EUR (-4,0%). Maximaal verlies als de stop wordt geraakt: ongeveer €47,31. Ter oriëntatie: 2x het risico winst ligt bij 103.18 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Disney (DIS): instapmoment **gunstig**

- **Waarom sterk:** Disney steeg +24,9% in 3 maanden en +6,4% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 2,0% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+1,8% van het 20-daags gemiddelde, RSI 60).
- **Status:** al in bezit.
- **Plan van de bot:** koop 9 stuks rond 129.20 USD (inzet €1.083,66), stop-loss 123.90 USD (-4,1%). Maximaal verlies als de stop wordt geraakt: ongeveer €46,46. Ter oriëntatie: 2x het risico winst ligt bij 139.81 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Sanofi (SAN.PA): instapmoment **gunstig**

- **Waarom sterk:** Sanofi steeg +30,8% in 3 maanden en +16,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 2,2% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+1,4% van het 20-daags gemiddelde, RSI 61).
- **Status:** al in bezit.
- **Plan van de bot:** koop 11 stuks rond 97.36 EUR (inzet €1.070,95), stop-loss 93.08 EUR (-4,4%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,08. Ter oriëntatie: 2x het risico winst ligt bij 105.92 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Iberdrola (IBE.MC): instapmoment **gunstig**

- **Waarom sterk:** Iberdrola steeg +15,7% in 3 maanden en +4,3% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,1x het normale volume; beweegt gemiddeld 1,6% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+1,4% van het 20-daags gemiddelde, RSI 59).
- **Status:** niet gekocht: de kill switch staat aan.
- **Plan van de bot:** koop 63 stuks rond 23.57 EUR (inzet €1.485,02), stop-loss 22.81 EUR (-3,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,24. Ter oriëntatie: 2x het risico winst ligt bij 25.10 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Thales (HO.PA): instapmoment **neutraal**

- **Waarom sterk:** Thales steeg +14,8% in 3 maanden en +19,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,2x het normale volume; beweegt gemiddeld 2,7% per dag.
- **Instapmoment:** de koers staat +5,2% van het 20-daags gemiddelde, RSI 69.
- **Status:** niet gekocht: de kill switch staat aan.
- **Plan van de bot:** koop 3 stuks rond 270.03 EUR (inzet €810,10), stop-loss 255.45 EUR (-5,4%). Maximaal verlies als de stop wordt geraakt: ongeveer €45,75. Ter oriëntatie: 2x het risico winst ligt bij 299.20 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 20 afgesloten trades: 5 met winst (25%), gemiddeld -0,36 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€328,86.
- Het wekelijkse onderzoek (zaterdag) zoekt in deze trades naar patronen. Zie `onderzoek/LAATSTE.md`.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: een eis wordt niet gehaald. Blijven oefenen en kijken waarom.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 49 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe -1,25% |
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
| SAN.PA | 7 | 97.35 EUR | 92.30 | 2026-12-10 |
| DSFIR.AS | 10 | 117.46 EUR | 112.65 | 2026-12-15 |
| DIS | 10 | 126.30 USD | 121.30 | 2026-12-16 |
| WKL.AS | 12 | 94.07 EUR | 90.15 | 2026-12-16 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | WKL.AS | 0.157 | +43.0% | +10.7% |
| 2 | DIS | 0.144 | +24.9% | +6.4% |
| 3 | SAN.PA | 0.143 | +30.8% | +16.1% |
| 4 | IBE.MC | 0.128 | +15.7% | +4.3% |
| 5 | HO.PA | 0.126 | +14.8% | +19.1% |
| 6 | KPN.AS | 0.119 | +18.7% | +9.9% |
| 7 | CSCO | 0.115 | +18.0% | +34.8% |
| 8 | PANW | 0.107 | +31.1% | +43.4% |
| 9 | DSFIR.AS | 0.107 | +20.3% | +11.9% |
| 10 | PG | 0.100 | +20.1% | +2.4% |

## Afgesloten trades

20 trades, 5 winst (25%), totaal €-328.86 na kosten.
