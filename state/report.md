# Trend-agent rapport 2026-12-23

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** GESTOPT  
**Waarde:** €9,865.45  
**Kas:** €4,762.61  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -1.35%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 131,22, 5,7% boven het 200-daags gemiddelde (124,13); de afgelopen maand +6,9%. Trend: **stijgend**.
- **Beweeglijkheid:** 22% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 82 van de 129 instrumenten staan boven hun 200-daags gemiddelde (64%; EU 39 van 60, US 43 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 78; niet gestegen over 1 of 3 maanden: 71; te weinig handel: 2.
- **Door de zeef:** 43. Koopbare trends: **43**.

**Wat de bot eruit haalt**

- De markt stijgt breed: goede omstandigheden voor trendvolgen.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- De sterkste trends zijn vooral Europese instrumenten.
- Sterk zonder ver weggelopen te zijn: IBE.MC.
- Er waren trends, maar geen enkele paste binnen de risicoregels (zie Kansen voor de reden per ticker).

## Vandaag gedaan

- SAN.PA: stop omhoog van 92.89 naar 94.72
- DIS: stop omhoog van 124.56 naar 127.06
- WKL.AS: stop omhoog van 91.64 naar 92.13

## Waarschuwingen

- Kill switch staat aan (4 verliestrades op rij). Geen aankopen; stop-losses blijven actief.

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| BAYN.DE | 52.61 EUR | 55.78 | €44,43 (+6,0%) | 51.92 | +7,4% | -€10,67 verlies |
| SAN.PA | 97.35 EUR | 100.62 | €22,90 (+3,4%) | 94.72 | +6,2% | -€19,38 verlies |
| DSFIR.AS | 117.46 EUR | 118.25 | €7,91 (+0,7%) | 112.65 | +5,0% | -€49,11 verlies |
| DIS | 126.30 USD | 134.94 | €79,76 (+6,8%) | 127.06 | +6,2% | €5,09 winst vastgezet |
| WKL.AS | 94.07 EUR | 97.76 | €44,32 (+3,9%) | 92.13 | +6,1% | -€24,26 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €103,42 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -2,21% (grens -10%; top was €10.088,21)
- Vandaag: +0,59% (grens -2%)
- Verliestrades op rij: 4 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Disney (DIS): instapmoment **neutraal**

- **Waarom sterk:** Disney steeg +28,8% in 3 maanden en +13,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,3x het normale volume; beweegt gemiddeld 1,9% per dag.
- **Instapmoment:** de koers staat +5,1% van het 20-daags gemiddelde, RSI 70.
- **Status:** al in bezit.
- **Plan van de bot:** koop 10 stuks rond 135.01 USD (inzet €1.262,59), stop-loss 129.76 USD (-3,9%). Maximaal verlies als de stop wordt geraakt: ongeveer €51,11. Ter oriëntatie: 2x het risico winst ligt bij 145.51 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Thales (HO.PA): instapmoment **opgelopen**

- **Waarom sterk:** Thales steeg +24,0% in 3 maanden en +23,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,3x het normale volume; beweegt gemiddeld 2,3% per dag.
- **Instapmoment:** de koers staat +7,8% van het 20-daags gemiddelde (3,4x de normale dagbeweging) en RSI is 76; na zo'n sprint volgt vaak eerst een terugval.
- **Status:** niet gekocht: de kill switch staat aan.
- **Plan van de bot:** koop 3 stuks rond 283.34 EUR (inzet €850,02), stop-loss 270.18 EUR (-4,7%). Maximaal verlies als de stop wordt geraakt: ongeveer €41,49. Ter oriëntatie: 2x het risico winst ligt bij 309.67 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Wolters Kluwer (WKL.AS): instapmoment **neutraal**

- **Waarom sterk:** Wolters Kluwer steeg +42,4% in 3 maanden en +13,0% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 1,9% per dag.
- **Instapmoment:** de koers staat +4,9% van het 20-daags gemiddelde, RSI 71.
- **Status:** al in bezit.
- **Plan van de bot:** koop 13 stuks rond 97.81 EUR (inzet €1.271,52), stop-loss 94.05 EUR (-3,8%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,81. Ter oriëntatie: 2x het risico winst ligt bij 105.32 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Iberdrola (IBE.MC): instapmoment **gunstig**

- **Waarom sterk:** Iberdrola steeg +17,4% in 3 maanden en +4,5% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 1,6% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+2,2% van het 20-daags gemiddelde, RSI 64).
- **Status:** niet gekocht: de kill switch staat aan.
- **Plan van de bot:** koop 65 stuks rond 23.88 EUR (inzet €1.552,33), stop-loss 23.12 EUR (-3,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €51,31. Ter oriëntatie: 2x het risico winst ligt bij 25.40 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Sanofi (SAN.PA): instapmoment **neutraal**

- **Waarom sterk:** Sanofi steeg +40,2% in 3 maanden en +7,5% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 0,9x het normale volume; beweegt gemiddeld 1,9% per dag.
- **Instapmoment:** de koers staat +4,0% van het 20-daags gemiddelde, RSI 69.
- **Status:** al in bezit.
- **Plan van de bot:** koop 12 stuks rond 100.67 EUR (inzet €1.208,04), stop-loss 96.74 EUR (-3,9%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,18. Ter oriëntatie: 2x het risico winst ligt bij 108.53 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 20 afgesloten trades: 5 met winst (25%), gemiddeld -0,36 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€328,86.
- Het wekelijkse onderzoek (zaterdag) zoekt in deze trades naar patronen. Zie `onderzoek/LAATSTE.md`.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: een eis wordt niet gehaald. Blijven oefenen en kijken waarom.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 52 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe -0,70% |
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
| SAN.PA | 7 | 97.35 EUR | 94.72 | 2026-12-10 |
| DSFIR.AS | 10 | 117.46 EUR | 112.65 | 2026-12-15 |
| DIS | 10 | 126.30 USD | 127.06 | 2026-12-16 |
| WKL.AS | 12 | 94.07 EUR | 92.13 | 2026-12-16 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | DIS | 0.179 | +28.8% | +13.1% |
| 2 | HO.PA | 0.179 | +24.0% | +23.8% |
| 3 | WKL.AS | 0.160 | +42.4% | +13.0% |
| 4 | IBE.MC | 0.150 | +17.4% | +4.5% |
| 5 | SAN.PA | 0.140 | +40.2% | +7.5% |
| 6 | CSCO | 0.132 | +23.0% | +35.4% |
| 7 | KPN.AS | 0.127 | +18.8% | +11.1% |
| 8 | DSFIR.AS | 0.116 | +20.9% | +11.2% |
| 9 | ENEL.MI | 0.112 | +13.1% | +7.0% |
| 10 | BRK-B | 0.111 | +15.9% | +2.3% |

## Afgesloten trades

20 trades, 5 winst (25%), totaal €-328.86 na kosten.
