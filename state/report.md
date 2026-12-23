# Trend-agent rapport 2026-12-22

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** GESTOPT  
**Waarde:** €9,807.60  
**Kas:** €4,762.61  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -1.92%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 130,28, 4,9% boven het 200-daags gemiddelde (124,22); de afgelopen maand +2,8%. Trend: **stijgend**.
- **Beweeglijkheid:** 21% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 79 van de 129 instrumenten staan boven hun 200-daags gemiddelde (61%; EU 38 van 60, US 41 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 82; niet gestegen over 1 of 3 maanden: 71; te weinig handel: 2.
- **Door de zeef:** 42. Koopbare trends: **42**.

**Wat de bot eruit haalt**

- De markt stijgt breed: goede omstandigheden voor trendvolgen.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- De sterkste trends zijn vooral Europese instrumenten.
- Sterk zonder ver weggelopen te zijn: IBE.MC.
- Er waren trends, maar geen enkele paste binnen de risicoregels (zie Kansen voor de reden per ticker).

## Vandaag gedaan

- SAN.PA: stop omhoog van 92.57 naar 92.89
- DIS: stop omhoog van 123.02 naar 124.56
- WKL.AS: stop omhoog van 90.15 naar 91.64

## Waarschuwingen

- Kill switch staat aan (4 verliestrades op rij). Geen aankopen; stop-losses blijven actief.

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| BAYN.DE | 52.61 EUR | 55.08 | €34,63 (+4,7%) | 51.92 | +6,1% | -€10,67 verlies |
| SAN.PA | 97.35 EUR | 98.89 | €10,79 (+1,6%) | 92.89 | +6,5% | -€32,18 verlies |
| DSFIR.AS | 117.46 EUR | 117.85 | €3,91 (+0,3%) | 112.65 | +4,6% | -€49,11 verlies |
| DIS | 126.30 USD | 132.16 | €53,10 (+4,6%) | 124.56 | +6,1% | -€18,89 verlies |
| WKL.AS | 94.07 EUR | 97.32 | €39,04 (+3,5%) | 91.64 | +6,2% | -€30,16 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €141,01 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -2,78% (grens -10%; top was €10.088,21)
- Vandaag: +0,67% (grens -2%)
- Verliestrades op rij: 4 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Disney (DIS): instapmoment **neutraal**

- **Waarom sterk:** Disney steeg +28,7% in 3 maanden en +12,9% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,3x het normale volume; beweegt gemiddeld 1,9% per dag.
- **Instapmoment:** de koers staat +3,5% van het 20-daags gemiddelde, RSI 66.
- **Status:** al in bezit.
- **Plan van de bot:** koop 10 stuks rond 132.23 USD (inzet €1.235,92), stop-loss 127.16 USD (-3,8%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,33. Ter oriëntatie: 2x het risico winst ligt bij 142.35 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Thales (HO.PA): instapmoment **neutraal**

- **Waarom sterk:** Thales steeg +20,8% in 3 maanden en +23,7% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,3x het normale volume; beweegt gemiddeld 2,7% per dag.
- **Instapmoment:** de koers staat +7,2% van het 20-daags gemiddelde, RSI 75.
- **Status:** niet gekocht: de kill switch staat aan.
- **Plan van de bot:** koop 3 stuks rond 279.44 EUR (inzet €838,32), stop-loss 264.43 EUR (-5,4%). Maximaal verlies als de stop wordt geraakt: ongeveer €47,02. Ter oriëntatie: 2x het risico winst ligt bij 309.45 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Wolters Kluwer (WKL.AS): instapmoment **neutraal**

- **Waarom sterk:** Wolters Kluwer steeg +41,4% in 3 maanden en +16,0% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 1,9% per dag.
- **Instapmoment:** de koers staat +5,0% van het 20-daags gemiddelde, RSI 70.
- **Status:** al in bezit.
- **Plan van de bot:** koop 12 stuks rond 97.37 EUR (inzet €1.168,42), stop-loss 93.58 EUR (-3,9%). Maximaal verlies als de stop wordt geraakt: ongeveer €47,46. Ter oriëntatie: 2x het risico winst ligt bij 104.95 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Sanofi (SAN.PA): instapmoment **neutraal**

- **Waarom sterk:** Sanofi steeg +37,2% in 3 maanden en +16,0% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,1x het normale volume; beweegt gemiddeld 2,0% per dag.
- **Instapmoment:** de koers staat +2,6% van het 20-daags gemiddelde, RSI 65.
- **Status:** al in bezit.
- **Plan van de bot:** koop 12 stuks rond 98.94 EUR (inzet €1.187,27), stop-loss 94.94 EUR (-4,0%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,97. Ter oriëntatie: 2x het risico winst ligt bij 106.93 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Iberdrola (IBE.MC): instapmoment **gunstig**

- **Waarom sterk:** Iberdrola steeg +17,0% in 3 maanden en +3,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 1,6% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+1,8% van het 20-daags gemiddelde, RSI 61).
- **Status:** niet gekocht: de kill switch staat aan.
- **Plan van de bot:** koop 65 stuks rond 23.71 EUR (inzet €1.541,27), stop-loss 22.96 EUR (-3,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,66. Ter oriëntatie: 2x het risico winst ligt bij 25.21 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 20 afgesloten trades: 5 met winst (25%), gemiddeld -0,36 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€328,86.
- Het wekelijkse onderzoek (zaterdag) zoekt in deze trades naar patronen. Zie `onderzoek/LAATSTE.md`.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: een eis wordt niet gehaald. Blijven oefenen en kijken waarom.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 51 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe -0,57% |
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
| SAN.PA | 7 | 97.35 EUR | 92.89 | 2026-12-10 |
| DSFIR.AS | 10 | 117.46 EUR | 112.65 | 2026-12-15 |
| DIS | 10 | 126.30 USD | 124.56 | 2026-12-16 |
| WKL.AS | 12 | 94.07 EUR | 91.64 | 2026-12-16 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | DIS | 0.179 | +28.7% | +12.9% |
| 2 | HO.PA | 0.166 | +20.8% | +23.7% |
| 3 | WKL.AS | 0.164 | +41.4% | +16.0% |
| 4 | SAN.PA | 0.154 | +37.2% | +16.0% |
| 5 | IBE.MC | 0.144 | +17.0% | +3.8% |
| 6 | CSCO | 0.141 | +23.2% | +44.1% |
| 7 | KPN.AS | 0.136 | +20.8% | +12.1% |
| 8 | V | 0.115 | +21.6% | +9.2% |
| 9 | DSFIR.AS | 0.112 | +19.9% | +11.4% |
| 10 | BRK-B | 0.107 | +15.2% | +2.5% |

## Afgesloten trades

20 trades, 5 winst (25%), totaal €-328.86 na kosten.
