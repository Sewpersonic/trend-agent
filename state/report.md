# Trend-agent rapport 2026-12-17

_Oefenportefeuille met nepgeld. Geen beleggingsadvies; resultaten uit het verleden zeggen niets over de toekomst._

**Status:** GESTOPT  
**Waarde:** €9,656.79  
**Kas:** €4,762.61  
**Marktregime:** stijgend-hoog  
**Strategieversie:** trend-1.1-eaf4f8  
**Koersbronnen:** 69 bevestigd door 2 bronnen, 60 uit 1 bron, 0 afwijkend; wisselkoers bevestigd  
**Sinds start:** -3.43%  

## Analyse van vandaag

**Wat de bot zag**

- **Markt (IWDA.AS):** koers 127,57, 2,9% boven het 200-daags gemiddelde (123,95); de afgelopen maand +0,4%. Trend: **stijgend**.
- **Beweeglijkheid:** 27% op jaarbasis, tegen normaal 11% het afgelopen jaar: **hoog**.
- **Breedte:** 66 van de 129 instrumenten staan boven hun 200-daags gemiddelde (51%; EU 32 van 60, US 34 van 69).
- **Bekeken:** 129 instrumenten.
- **Afgevallen** (een instrument kan op meer regels afvallen): geen stijgende trend (koers niet boven 50- en 200-daags gemiddelde): 94; niet gestegen over 1 of 3 maanden: 95; te weinig handel: 2; verdachte dagsprong: 1.
- **Door de zeef:** 23. Koopbare trends: **23**.

**Wat de bot eruit haalt**

- De markt stijgt, maar gedragen door een minderheid van de aandelen: kwetsbaarder dan het lijkt.
- De markt beweegt meer dan normaal: stops worden sneller geraakt. Het risico per trade blijft gelijk, dus de posities worden vanzelf kleiner.
- Sterk zonder ver weggelopen te zijn: DIS, WKL.AS, SAN.PA, IBE.MC.
- Er waren trends, maar geen enkele paste binnen de risicoregels (zie Kansen voor de reden per ticker).

## Vandaag gedaan

- SELL 2 x OR.PA @ 446.40 (stop-loss geraakt, resultaat €-2.04)
- SAN.PA: stop omhoog van 90.95 naar 92.00
- SELL 18 x HEIA.AS @ 83.08 (stop-loss geraakt, resultaat €-50.58)
- SELL 24 x UNA.AS @ 59.56 (stop-loss geraakt, resultaat €-51.06)

## Waarom

- **SELL OR.PA**: stop-loss geraakt. Omstandigheden: RSI 47, MACD-histogram -0.44%, ATR 1.6% per dag, +15.0% boven SMA200, markt stijgend-hoog, R = -0.06 na 43 dagen
- **SELL HEIA.AS**: stop-loss geraakt. Omstandigheden: RSI 40, MACD-histogram -0.77%, ATR 1.6% per dag, +12.4% boven SMA200, markt stijgend-hoog, R = -1.04 na 7 dagen
- **SELL UNA.AS**: stop-loss geraakt. Omstandigheden: RSI 47, MACD-histogram -0.34%, ATR 1.7% per dag, +11.5% boven SMA200, markt stijgend-hoog, R = -1.03 na 3 dagen

## Waarschuwingen

- Kill switch aangezet: 4 verliestrades op rij. Hij gaat na 5 handelsdagen vanzelf weer uit; eerder kan met 'resume'.

## Verlies en risico

| Ticker | Instap | Koers nu | Resultaat | Stop | Afstand tot stop | Als de stop geraakt wordt |
| --- | --- | --- | --- | --- | --- | --- |
| BAYN.DE | 52.61 EUR | 54.22 | €22,59 (+3,1%) | 51.92 | +4,4% | -€10,67 verlies |
| SAN.PA | 97.35 EUR | 96.44 | -€6,36 (-0,9%) | 92.00 | +4,8% | -€38,44 verlies |
| DSFIR.AS | 117.46 EUR | 115.70 | -€17,59 (-1,5%) | 112.65 | +2,7% | -€49,11 verlies |
| DIS | 126.30 USD | 126.39 | -€5,25 (+0,1%) | 121.30 | +4,2% | -€53,67 verlies |
| WKL.AS | 94.07 EUR | 93.84 | -€2,72 (-0,2%) | 90.15 | +4,1% | -€47,95 verlies |

Raken alle stops tegelijk, dan is het verlies hooguit ongeveer €199,84 (bij een koersgat 's ochtends kan het meer zijn).

**Remmen** (bij overschrijden gaat de kill switch aan en koopt de bot niets meer):

- Daling vanaf de top: -4,28% (grens -10%; top was €10.088,21)
- Vandaag: -1,03% (grens -2%)
- Verliestrades op rij: 4 van 3

## Kansen: wat de bot vandaag het sterkst vond

_Dit is wat de oefenbot met zijn nepgeld volgens zijn eigen regels zou doen. Geen advies voor echt geld; het instapmoment is een ongeteste vuistregel en wordt door de bot niet gebruikt._

### 1. Disney (DIS): instapmoment **gunstig**

- **Waarom sterk:** Disney steeg +24,1% in 3 maanden en +8,9% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,3x het normale volume; beweegt gemiddeld 2,0% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (-0,2% van het 20-daags gemiddelde, RSI 54).
- **Status:** al in bezit.
- **Plan van de bot:** koop 10 stuks rond 126.45 USD (inzet €1.177,53), stop-loss 121.47 USD (-3,9%). Maximaal verlies als de stop wordt geraakt: ongeveer €48,42. Ter oriëntatie: 2x het risico winst ligt bij 136.42 USD; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 2. Wolters Kluwer (WKL.AS): instapmoment **gunstig**

- **Waarom sterk:** Wolters Kluwer steeg +39,4% in 3 maanden en +9,5% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 0,9x het normale volume; beweegt gemiddeld 2,0% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+2,5% van het 20-daags gemiddelde, RSI 62).
- **Status:** al in bezit.
- **Plan van de bot:** koop 12 stuks rond 93.89 EUR (inzet €1.126,64), stop-loss 90.10 EUR (-4,0%). Maximaal verlies als de stop wordt geraakt: ongeveer €47,41. Ter oriëntatie: 2x het risico winst ligt bij 101.46 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 3. Sanofi (SAN.PA): instapmoment **gunstig**

- **Waarom sterk:** Sanofi steeg +29,3% in 3 maanden en +11,8% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,2x het normale volume; beweegt gemiddeld 2,3% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+0,7% van het 20-daags gemiddelde, RSI 59).
- **Status:** al in bezit.
- **Plan van de bot:** koop 10 stuks rond 96.49 EUR (inzet €964,88), stop-loss 92.01 EUR (-4,6%). Maximaal verlies als de stop wordt geraakt: ongeveer €46,80. Ter oriëntatie: 2x het risico winst ligt bij 105.45 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.

### 4. Palo Alto Networks (PANW): instapmoment **neutraal**

- **Waarom sterk:** Palo Alto Networks steeg +28,2% in 3 maanden en +50,7% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD positief (de stijging versnelt); handel 1,3x het normale volume; beweegt gemiddeld 6,0% per dag.
- **Instapmoment:** de koers staat +10,5% van het 20-daags gemiddelde, RSI 66.
- **Status:** niet gekocht: de kill switch staat aan.
- **Plan van de bot:** instap rond 466.29 USD, stop 410.83 USD (-11,9%). Met een risicobudget van €48,28 past er geen heel stuk in.

### 5. Iberdrola (IBE.MC): instapmoment **gunstig**

- **Waarom sterk:** Iberdrola steeg +14,8% in 3 maanden en +2,4% in 1 maand; koers boven het 50-daags en dat boven het 200-daags gemiddelde; MACD negatief (de stijging vertraagt); handel 1,1x het normale volume; beweegt gemiddeld 1,6% per dag.
- **Instapmoment:** de trend is sterk maar de koers is niet ver weggelopen (+0,5% van het 20-daags gemiddelde, RSI 54).
- **Status:** niet gekocht: de kill switch staat aan.
- **Plan van de bot:** koop 63 stuks rond 23.31 EUR (inzet €1.468,63), stop-loss 22.55 EUR (-3,3%). Maximaal verlies als de stop wordt geraakt: ongeveer €49,88. Ter oriëntatie: 2x het risico winst ligt bij 24.83 EUR; de bot verkoopt daar niet vanzelf, hij laat de stop meeschuiven.


## Wat de bot tot nu toe geleerd heeft

- 20 afgesloten trades: 5 met winst (25%), gemiddeld -0,36 R per trade (R = winst of verlies gedeeld door het risico bij instap), totaal -€328,86.
- Het wekelijkse onderzoek (zaterdag) zoekt in deze trades naar patronen. Zie `onderzoek/LAATSTE.md`.

## Klaar voor echt geld?

**Trend-agent:** Nog niet klaar: een eis wordt niet gehaald. Blijven oefenen en kijken waarom.

| Eis | Stand | Nu |
| --- | --- | --- |
| Oefentijd | ⏳ | 48 van 63 handelsdagen (ongeveer 3 maanden) |
| Minstens zo goed als de wereld-ETF | ⏳ | verschil tot nu toe -0,03% |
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
| SAN.PA | 7 | 97.35 EUR | 92.00 | 2026-12-10 |
| DSFIR.AS | 10 | 117.46 EUR | 112.65 | 2026-12-15 |
| DIS | 10 | 126.30 USD | 121.30 | 2026-12-16 |
| WKL.AS | 12 | 94.07 EUR | 90.15 | 2026-12-16 |

## Sterkste trends vandaag

| # | Ticker | Score | 3 mnd | 1 mnd |
| --- | --- | --- | --- | --- |
| 1 | DIS | 0.152 | +24.1% | +8.9% |
| 2 | WKL.AS | 0.144 | +39.4% | +9.5% |
| 3 | SAN.PA | 0.131 | +29.3% | +11.8% |
| 4 | PANW | 0.119 | +28.2% | +50.7% |
| 5 | IBE.MC | 0.115 | +14.8% | +2.4% |
| 6 | DSFIR.AS | 0.110 | +22.6% | +10.5% |
| 7 | CSCO | 0.099 | +14.8% | +31.7% |
| 8 | KPN.AS | 0.085 | +14.2% | +6.2% |
| 9 | PG | 0.085 | +18.2% | +0.1% |
| 10 | ENEL.MI | 0.083 | +11.5% | +4.4% |

## Afgesloten trades

20 trades, 5 winst (25%), totaal €-328.86 na kosten.
