# Forutsetninger runde 15 (Claude)

Skrevet 2026-12-08 ca. 13:24 UTC, før motorens og Codex' resultater er sett. Analysen er startet tirsdag, ca. 96 timer før fristen
(lørdag 12. des 13:30 UTC), etter Simens ønske. Pressekonferansene kommer torsdag–fredag, så lagnyhetene her er de som står i API-et
tirsdag. Nettsøk etter R15-nyheter for 2026/27 ga bare treff fra tidligere sesonger; alle nyheter er derfor fra API-et.

Kildeklasser: **[API]** = `data/bootstrap.json`, `data/live_gw14.json`, `element_summary/` (hentet 8. des 13:21 UTC);
**[empiri]** = Claudes egen kontroll av offentlige data (se under); **[antakelse]** = Claudes vurdering.

## Egen tropp (troppen ved R13-fristen; R14 var Free Hit)

| Spiller | R15 | Status og kilde | Antatt |
|---|---|---|---|
| Tzolakis | TOT (h) | a, 90 min R12–R14 [API] | Ingen overstyring |
| Trafford | LIV (b) | a, 90 min [API] | Ingen overstyring |
| Gabriel | BOU (h) | a, 90 min [API] | Ingen overstyring |
| Van Hecke | HUL (b) | a, 100 % uten nyhet; 90 min i R14 etter 45 i R13 [API] | Ingen overstyring (smellet fra R13 er borte) |
| Silva | ARS (b) | a, 90 min [API] | Ingen overstyring |
| De Cuyper | EVE (h) | a, 67–69 min R13–R14 [API] | Ingen overstyring |
| Justin | LIV (b) | a, 75 min i R14 [API] | Ingen overstyring |
| Barnes | IPS (b) | a, 90 min [API] | Ingen overstyring |
| Groß | EVE (h) | a, 90 min [API] | Ingen overstyring |
| Tavernier | ARS (b) | a, 75 min i R14 etter 28 i R13 [API] | Ingen overstyring; motorens vektede starter fanger R13 |
| Rudoni | AVL (h) | a, 90 min [API] | Ingen overstyring |
| Ødegaard | BOU (h) | a, 61 min i R14 [API] | Ingen overstyring. Ødegaard-regelen gjelder (`behold: [15]`) |
| Haaland | CHE (h) | a, 100 % [API] | Ingen overstyring |
| Barry | BHA (b) | a, 90 min [API] | Ingen overstyring |
| Isak | LEE (h) | a, 100 %, 63 min i R14 [API] | Ingen overstyring. Ekitiké er ute (akilles, ukjent retur) og Gakpo ventes tilbake 12. des [API]: konkurransen om plassen er ikke større enn før |

`claude/minutter_overstyring.csv` har derfor ingen rader denne uken (bare kolonnelinjen).

## Andre nyheter som påvirker kjøpsuniverset [API]

Ute eller usikre med høy eierandel eller pris: João Pedro (CHE, lår, ukjent), Saka (ARS, lår, tilbake ca. 20. des), Ekitiké (LIV,
akilles, ukjent), Gakpo (LIV, legg, tilbake ca. 12. des), Barcola (LIV, utestengt til 19. des), Watkins (AVL, solgt til Al Hilal).
Motoren tar dem ut av kjøpsuniverset via API-flaggene; ingen overstyring.

## Belastning og kampprogram

- R15 er en helgerunde (lørdag 12.–søndag 13. des). Ingen lagfaktor for rotasjon [antakelse; europacupkamper midt i uken er ikke kjent].
- Ingen blanke eller doble runder i R15–R19 slik `fixtures.json` står nå [API; dataagenten kontrollerer].
- Egne spillere møter hverandre i R15: ARS–BOU (Gabriel, Ødegaard mot Silva, Tavernier) og TOT–HUL (Van Hecke mot Tzolakis).

## Gratisbytter og bank

- **1 gratisbytte** [empiri]. Free Hit i R14 gir ingen +1. Kontroll av 800 offentlige historikker (`claude/gratisbytter_etter_chip.py`,
  `.log`): byttemodellen (+1 per runde, maks 5, trekk når byttene overstiger) stemte for alle 800 i alle runder før første chip, og i
  alle 13 tilfeller der neste runde kunne skille (10 Free Hit, 3 Wildcard) kom det **ikke** +1 etter chipruken (trekk 4 for to bytter
  med ett gratisbytte, osv.). Samme regel gjelder Wildcard, så R9-grenen med +1 er også utelukket: R10 2, R11 3, R12 3, R13 2, R14 1,
  R15 **1**. Motorens antakelse (uendret gjennom en Free Hit-runde, uten +1) er dermed riktig.
- Bank £1,5m (banken før Free Hit) [API: `picks_gw13.json` og `picks_gw14.json` entry_history.bank = 15; dataagenten kontrollerer].
- Ingen chips igjen før R20 (TC R3, WC R9, BB R11, FH R14). Nytt sett (WC, FH, BB, TC) fra R20.
- Simen har ikke opplyst om bytter etter R14-fristen.

## Prisjusteringer før fristen

9., 10. og 11. des 00:00 UTC (01:00 norsk tid) [API, `price_change_deadlines`]. Gibbs-White steg til 8,0 og har stor netto innstrømming;
Tavernier har netto utstrømming (−46 000 i R14) og kan falle. Det kan gjøre ett bytte dyrere før lagnyhetene kommer.
