# Trend-agent rapport 2026-12-01

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** OK  
**Waarde:** €9,924.07  
**Kas:** €1,621.79  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -0.76%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 129,99, 5,6% boven het 200-daags gemiddelde (123,10); de afgelopen maand +0,0%. Trend: **stijgend**.
- **Beweeglijkheid:** 27% op jaarbasis, tegen normaal 10% het afgelopen jaar: **hoog**.
- **Breedte:** 78 van de 129 instrumenten staan boven hun 200-daags gemiddelde (60%; EU 39 van 60, US 39 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 83; niet gestegen over 1 of 3 maanden: 81; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 32. Koopbare trends: **32**.

**Wat de bot eruit haalt**

- De markt stijgt breed: goede omstandigheden voor trendvolgen.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- Sterk zonder ver weggelopen te zijn: PHIA.AS, COST.
- Alle plekken zijn bezet, dus de bot koopt niets bij, hoe sterk een trend ook is.

## Vandaag gedaan

- PG: stop omhoog van 164.78 naar 164.91
- BRK-B: stop omhoog van 554.46 naar 556.27
- PHIA.AS: stop omhoog van 26.16 naar 26.18

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| ABBV | 290.94 USD | 284.83 | €6,01 (-2,1%) | 281.15 | +1,3% | -€1,77 verlies |
| OR.PA | 446.42 EUR | 449.65 | €6,45 (+0,7%) | 434.18 | +3,6% | -€25,50 verlies |
| PG | 167.40 USD | 172.02 | €79,74 (+2,8%) | 164.91 | +4,3% | €26,24 winst vastgezet |
| BRK-B | 574.91 USD | 573.72 | €9,65 (-0,2%) | 556.27 | +3,1% | -€23,55 verlies |
| AI.PA | 189.91 EUR | 192.04 | €17,00 (+1,1%) | 185.17 | +3,7% | -€38,98 verlies |
| PHIA.AS | 26.85 EUR | 27.18 | €11,43 (+1,2%) | 26.18 | +3,8% | -€24,62 verlies |
| KO | 95.99 USD | 93.98 | -€16,99 (-2,1%) | 92.44 | +1,7% | -€39,32 verlies |
| BAYN.DE | 52.61 EUR | 54.32 | €23,99 (+3,3%) | 49.22 | +10,3% | -€48,36 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €202,10 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: +0,00% (grens -10%; top was €9.924,07)
- Vandaag: +0,21% (grens -2%)
- Verliestrades op rij: 0 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Sanofi (SAN.PA): instapmoment **opgelopen**

- **Waarom sterk:** Sanofi steeg +31,7% in 3 maanden en +24,6% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,3x het normale volume; beweegt gemiddeld 3,1% per dag.
- **Instapmoment:** de koers staat +11,7% van het 20-daags gemiddelde (3,8x de normale dagbeweging) en RSI is 80; na zo'n sprint volgt vaak eerst een terugval.
- **Status:** niet gekocht: RSI 80 boven de grens 75.
- **Plan van de bot:** koop 7 stuks rond 100.49 EUR (inzet €703,43), stop-loss 94.25 EUR (-6,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €45,67. Ter oriëntatie: 2x het risico winst ligt bij 112.97 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Disney (DIS): instapmoment **opgelopen**

- **Waarom sterk:** Disney steeg +23,3% in 3 maanden en +18,1% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,3x het normale volume; beweegt gemiddeld 2,6% per dag.
- **Instapmoment:** de koers staat +8,2% van het 20-daags gemiddelde (3,2x de normale dagbeweging) en RSI is 75; na zo'n sprint volgt vaak eerst een terugval.
- **Status:** niet gekocht: RSI 75 boven de grens 75.
- **Plan van de bot:** koop 7 stuks rond 131.05 USD (inzet €846,41), stop-loss 124.32 USD (-5,1%). Maximaal verlies als de stop wordt geraakt: ongeveer €45,47. Ter oriëntatie: 2x het risico winst ligt bij 144.51 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Iberdrola (IBE.MC): instapmoment **neutraal**

- **Waarom sterk:** Iberdrola steeg +18,5% in 3 maanden en +5,2% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,0x het normale volume; beweegt gemiddeld 1,4% per dag.
- **Instapmoment:** de koers staat +2,4% van het 20-daags gemiddelde, RSI 65.
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 73 stuks rond 23.41 EUR (inzet €1.709,05), stop-loss 22.74 EUR (-2,9%). Maximaal verlies als de stop wordt geraakt: ongeveer €51,01. Ter oriëntatie: 2x het risico winst ligt bij 24.75 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Philips (PHIA.AS): instapmoment **gunstig**

- **Waarom sterk:** Philips steeg +21,6% in 3 maanden en +10,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 1,6% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+2,2% van het 20-daags gemiddelde, RSI 64).
- **Status:** al in bezit.
- **Plan van de bot:** koop 56 stuks rond 27.19 EUR (inzet €1.522,84), stop-loss 26.32 EUR (-3,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €50,96. Ter oriëntatie: 2x het risico winst ligt bij 28.94 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 5. Costco (COST): instapmoment **gunstig**

- **Waarom sterk:** Costco steeg +18,0% in 3 maanden en +9,4% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,1x het normale volume; beweegt gemiddeld 1,6% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+2,0% van het 20-daags gemiddelde, RSI 63).
- **Status:** niet gekocht: alle 8 plekken zijn bezet.
- **Plan van de bot:** koop 1 stuk rond 1077.60 USD (inzet €994,30), stop-loss 1043.08 USD (-3,2%). Maximaal verlies als de stop wordt geraakt: ongeveer €33,85. Ter oriëntatie: 2x het risico winst ligt bij 1146.63 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 10 afgesloten trades: 3 met winst (30%), gemiddeld -0,47 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€205,21.
- Pas vanaf 20 trades trekt de bot conclusies over welke omstandigheden goed of slecht uitpakken; met minder is het vooral toeval. Het wekelijkse onderzoek (zaterdag) doet dat.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: de bot is nog bezig met bewijzen. Blijven oefenen.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 37 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe +0,81% |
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
| OR.PA | 2 | 446.42 EUR | 434.17 | 2026-11-04 |
| PG | 8 | 167.40 USD | 164.91 | 2026-11-04 |
| BRK-B | 2 | 574.91 USD | 556.27 | 2026-11-18 |
| AI.PA | 8 | 189.91 EUR | 185.17 | 2026-11-18 |
| PHIA.AS | 35 | 26.85 EUR | 26.18 | 2026-11-19 |
| KO | 15 | 95.99 USD | 92.44 | 2026-11-30 |
| BAYN.DE | 14 | 52.61 EUR | 49.22 | 2026-11-30 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | SAN.PA | 0.172 | +31.7% | +24.6% |
| 2 | DIS | 0.166 | +23.3% | +18.1% |
| 3 | IBE.MC | 0.141 | +18.5% | +5.2% |
| 4 | PHIA.AS | 0.136 | +21.6% | +10.8% |
| 5 | COST | 0.131 | +18.0% | +9.4% |
| 6 | BRK-B | 0.125 | +14.2% | +5.8% |
| 7 | HEIA.AS | 0.112 | +16.8% | +4.2% |
| 8 | PG | 0.107 | +18.4% | +6.5% |
| 9 | AI.PA | 0.107 | +11.2% | +5.5% |
| 10 | WMT | 0.103 | +20.2% | +3.1% |

## Afgesloten trades

10 trades, 3 winst (30%), totaal €-205.21 na kosten.
