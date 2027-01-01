# Trend-agent rapport 2026-12-31

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** OK  
**Waarde:** €9,843.83  
**Kas:** €1,551.57  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -1.56%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 131,85, 5,7% boven het 200-daags gemiddelde (124,74); de afgelopen maand +2,5%. Trend: **stijgend**.
- **Beweeglijkheid:** 17% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 81 van de 129 instrumenten staan boven hun 200-daags gemiddelde (63%; EU 40 van 60, US 41 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 76; niet gestegen over 1 of 3 maanden: 72; te weinig handel: 2.
- **Door de zeef:** 46, waarvan 7 met verdachte data (niet koopbaar). Koopbare trends: **39**.

**Wat de bot eruit haalt**

- De markt stijgt breed: goede omstandigheden voor trendvolgen.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- De sterkste trends zijn vooral Europese instrumenten.
- Sterk zonder ver weggelopen te zijn: DIS.
- Alle plekken zijn bezet, dus de bot koopt niets bij, hoe sterk een trend ook is.

## Vandaag gedaan

- SAN.PA: stop omhoog van 96.84 naar 97.02
- DSFIR.AS: stop omhoog van 113.98 naar 114.29
- WKL.AS: stop omhoog van 92.94 naar 93.18

## Waarschuwingen

- SAP.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- SIE.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- ALV.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- DTE.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- RHM.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- IFX.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- MBG.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- BMW.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- BAS.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- BAYN.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- MUV2.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- DBK.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- ADS.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- DB1.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- ENR.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- MTX.DE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- ISP.MI: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- UCG.MI: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- ENEL.MI: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- RACE.MI: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- NOKIA.HE: verdachte data (koers niet bijgewerkt (laatste 30-12, verwacht 31-12)), niet gekocht
- BAYN.DE: koers niet bevestigd, positie vandaag niet aangepast (dag 1 van max. 3; stop blijft 51.94)

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| BAYN.DE | 52.61 EUR | 55.74 | €43,87 (+6,0%) | 51.94 | +7,3% | -€10,31 verlies |
| SAN.PA | 97.35 EUR | 100.78 | €24,02 (+3,5%) | 97.02 | +3,9% | -€3,30 verlies |
| DSFIR.AS | 117.46 EUR | 119.75 | €22,91 (+1,9%) | 114.29 | +4,8% | -€32,66 verlies |
| DIS | 126.30 USD | 133.12 | €73,99 (+5,4%) | 128.97 | +3,2% | €33,79 winst vastgezet |
| WKL.AS | 94.07 EUR | 97.80 | €44,80 (+4,0%) | 93.18 | +5,0% | -€11,61 verlies |
| TSLA | 386.02 USD | 389.99 | €6,23 (+1,0%) | 357.21 | +9,2% | -€25,70 verlies |
| PG | 173.94 USD | 172.63 | -€13,66 (-0,8%) | 169.25 | +2,0% | -€49,73 verlies |
| AMZN | 271.98 USD | 270.02 | -€7,44 (-0,7%) | 260.56 | +3,6% | -€44,13 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €177,44 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -0,45% (grens -10%; top was €9.888,61)
- Vandaag: -0,31% (grens -2%)
- Verliestrades op rij: 1 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Thales (HO.PA): instapmoment **opgelopen**

- **Waarom sterk:** Thales steeg +30,2% in 3 maanden en +21,0% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,2x het normale volume; beweegt gemiddeld 1,7% per dag.
- **Instapmoment:** de koers staat +6,1% van het 20-daags gemiddelde (3,5x de normale dagbeweging) en RSI is 79; na zo'n sprint volgt vaak eerst een terugval.
- **Status:** niet gekocht: RSI 79 boven de grens 75.
- **Plan van de bot:** koop 4 stuks rond 288.84 EUR (inzet €1.155,38), stop-loss 278.99 EUR (-3,4%). Maximaal verlies als de stop wordt geraakt: ongeveer €41,43. Ter oriëntatie: 2x het risico winst ligt bij 308.56 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Wolters Kluwer (WKL.AS): instapmoment **neutraal**

- **Waarom sterk:** Wolters Kluwer steeg +44,2% in 3 maanden en +11,3% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 1,6% per dag.
- **Instapmoment:** de koers staat +3,0% van het 20-daags gemiddelde, RSI 69.
- **Status:** al in bezit.
- **Plan van de bot:** koop 15 stuks rond 97.85 EUR (inzet €1.467,73), stop-loss 94.72 EUR (-3,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €48,97. Ter oriëntatie: 2x het risico winst ligt bij 104.11 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. KPN (KPN.AS): instapmoment **opgelopen**

- **Waarom sterk:** KPN steeg +23,1% in 3 maanden en +11,2% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 1,4% per dag.
- **Instapmoment:** de koers staat +3,6% van het 20-daags gemiddelde (2,6x de normale dagbeweging) en RSI is 76; na zo'n sprint volgt vaak eerst een terugval.
- **Status:** niet gekocht: RSI 76 boven de grens 75.
- **Plan van de bot:** koop 370 stuks rond 4.85 EUR (inzet €1.794,66), stop-loss 4.72 EUR (-2,7%). Maximaal verlies als de stop wordt geraakt: ongeveer €51,16. Ter oriëntatie: 2x het risico winst ligt bij 5.12 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Disney (DIS): instapmoment **gunstig**

- **Waarom sterk:** Disney steeg +32,4% in 3 maanden en +2,4% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,1x het normale volume; beweegt gemiddeld 1,9% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+1,6% van het 20-daags gemiddelde, RSI 61).
- **Status:** al in bezit.
- **Plan van de bot:** koop 10 stuks rond 133.19 USD (inzet €1.256,81), stop-loss 128.10 USD (-3,8%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,96. Ter oriëntatie: 2x het risico winst ligt bij 143.35 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Sanofi (SAN.PA): instapmoment **neutraal**

- **Waarom sterk:** Sanofi steeg +42,3% in 3 maanden en +0,3% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 0,7x het normale volume; beweegt gemiddeld 1,3% per dag.
- **Instapmoment:** de koers staat +2,5% van het 20-daags gemiddelde, RSI 69.
- **Status:** al in bezit.
- **Plan van de bot:** koop 18 stuks rond 100.83 EUR (inzet €1.814,95), stop-loss 98.22 EUR (-2,6%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,03. Ter oriëntatie: 2x het risico winst ligt bij 106.06 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 21 afgesloten trades: 5 met winst (24%), gemiddeld -0,35 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€342,88.
- Het wekelijkse onderzoek (zaterdag) zoekt in deze trades naar patronen. Zie `onderzoek/LAATSTE.md`.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: een eis wordt niet gehaald. Blijven oefenen en kijken waarom.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 58 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe -1,39% |
| Grootste daling onder 5% | ✅ | grootste daling tot nu toe -4,28% |
| Genoeg afgesloten trades | ✅ | 21 trades |
| Gemiddeld winst per trade | ❌ | gemiddeld -0,35 R |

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
| BAYN.DE | 14 | 52.61 EUR | 51.94 | 2026-11-30 |
| SAN.PA | 7 | 97.35 EUR | 97.02 | 2026-12-10 |
| DSFIR.AS | 10 | 117.46 EUR | 114.29 | 2026-12-15 |
| DIS | 10 | 126.30 USD | 128.97 | 2026-12-16 |
| WKL.AS | 12 | 94.07 EUR | 93.18 | 2026-12-16 |
| TSLA | 1 | 386.02 USD | 357.21 | 2026-12-28 |
| PG | 11 | 173.94 USD | 169.25 | 2026-12-30 |
| AMZN | 4 | 271.98 USD | 260.56 | 2026-12-30 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | HO.PA | 0.183 | +30.2% | +21.0% |
| 2 | WKL.AS | 0.165 | +44.2% | +11.3% |
| 3 | KPN.AS | 0.153 | +23.1% | +11.2% |
| 4 | DIS | 0.152 | +32.4% | +2.4% |
| 5 | SAN.PA | 0.137 | +42.3% | +0.3% |
| 6 | MCD | 0.127 | +25.3% | +6.2% |
| 7 | UMG.AS | 0.126 | +33.4% | +8.0% |
| 8 | CSCO | 0.125 | +24.0% | +32.1% |
| 9 | DSFIR.AS | 0.124 | +24.5% | +9.8% |
| 10 | BRK-B | 0.115 | +17.3% | +2.3% |

## Afgesloten trades

21 trades, 5 winst (24%), totaal €-342.88 na kosten.
