# Beslutning runde 17 (2026/27)

Lag 7089878. Frist **lørdag 26. des 11:00 UTC (12:00 norsk tid)**. Skrevet av Claude torsdag 24. des ca. 07:30 UTC. Startet automatisk;
Simen har ikke gitt opplysninger. Tallpar er codex / repo_hybrid, blanding 50/50, horisont R17–R19.
**[verifisert]** = API 24. des 06:40 UTC, **[nyhet]** = presse, **[modell]** = motorresultat, **[antakelse]** = skjønn.

## Handling nå

**Isak → Calvert-Lewin.** Ett gratisbytte, ingen poengtrekk.

| | |
|---|---|
| Ut | Isak (LIV), salgspris 9,1 **[verifisert]** |
| Inn | Calvert-Lewin (LEE, id 346), 6,5, status a, 16 av 16 starter **[verifisert]** |
| Gratisbytter | 1 (beregnet; appen viser riktig tall) |
| Bank | 1,3 + 9,1 − 6,5 = **3,9** |
| Ellever (3–4–3) | **Tzolakis**; Gabriel, De Cuyper, Silva; Ødegaard, Groß, Barnes, Gibbs-White; Barry, Calvert-Lewin, Haaland |
| Kaptein / vise | **Haaland** / Gibbs-White |
| Benk | Trafford (keeper); 1 Rudoni, 2 Justin, 3 O'Nien |

**Når:** helst i dag, før prisjusteringen kl. 01:00 norsk tid natt til 25. des. Calvert-Lewin har +341 000 netto og kan stige **[antakelse]**.
R18-planen har bare 0,2 i prismargin. Sjekk først at han ikke har fått flagg.

## Rullerende plan R17–R24 (alt etter R17 er foreløpig)

| Runde (frist UTC) | Handling | Kaptein |
|---|---|---|
| R17 (lør 26. des 11:00) | Isak → Calvert-Lewin (bank 3,9) | Haaland |
| R18 (tir 29. des 18:00) | Gibbs-White → B.Fernandes (bank 0,2), hvis Haaland-hvile mot Everton fortsatt er ventet | B.Fernandes |
| R19 (fre 1. jan 18:30) | B.Fernandes → Gibbs-White | Haaland |
| R20 (tir 5. jan 18:00) | Nytt chipsett: WC, FH, BB, TC. Utenfor horisonten | – |
| R21–R24 | Utenfor horisonten | – |

Kilde: `claude/utvidet/planer.json` → `felles.planer.B` **[modell]**. Alle chips i første halvdel er brukt **[verifisert]**. Motoren kan
ikke regne Wildcard og Triple Captain ennå; det må bygges før R20-fristen 5. januar.

## Hvorfor

| Plan mot rull, R17–R19 | codex / repo_hybrid | Blanding | Skadetest 1 % / 2 % (blanding) |
|---|---|---|---|
| **Isak → Calvert-Lewin (X)** | −0,61 / +3,95 | **+1,67** | +1,34 / +1,08 |
| Isak → N. Jackson | −1,40 / +3,36 | +0,98 | +0,67 / +0,42 |
| Justin → Muharemović | −0,12 / +1,93 | +0,90 | +0,64 / +0,43 |
| Justin → Branthwaite | +0,02 / +1,03 | +0,53 | +0,32 / +0,11 |
| O'Nien → Thomas (Codex' valg) | +0,35 / +0,67 | +0,51 | +0,30 / +0,12 |
| Isak, Gibbs-White → Calvert-Lewin, B.Fernandes (−4) | −2,97 / +3,89 | +0,46 | +0,08 / −0,19 |

- **Regelen er på vippen.** X−R er 1,15 deterministisk, 1,04 ved 1 % skaderate og 0,97 ved 2 %, mot terskelen 1,0. To av tre gir X.
  Uten Haaland-hvile er fordelen ca. 0,6, og da ville regelen gitt O'Nien → Thomas. Begrunnelsen for X står i `claude/kritikk.md` punkt 5.
- **Hva gevinsten består av:** spissbyttet alene er −0,43 / +1,80. Resten kommer av at pengene gir B.Fernandes som kaptein i R18.
- **Wildcard:** ikke tilgjengelig før R20. **Ødegaard** beholdes (regelen).
- **Kaptein:** Haaland leder Gibbs-White med 0,92 / 1,58, også etter trekk for hvilerisiko.

## Forventning

R17: **58,74 / 66,55** (rull 58,93 / 66,04). R17–R19: 178,85 / 207,65 (rull 179,46 / 203,70) **[modell]**. I R17 alene er gevinsten bare
−0,19 / +0,51. Frosset prognose (fast lag, ingen autobytter): 55,57 / 63,17 i R17. I den er rull, Thomas og Muharemović like, fordi
byttene deres bare endrer benken.

## Usikkerheter

- **Haaland-hvile.** Maresca sa 23. des at Haaland må hvile en gang i julen, men ikke når **[nyhet]**. Fordelingen 0,93 / 0,65 / 0,92 for
  R17 / R18 / R19 er Claudes skjønn. Pressen tipper Everton i R18.
- **Poengsettene er uenige** om Isak mot Calvert-Lewin: codex foretrekker Isak.
- **R18-byttet** avhenger av B.Fernandes' høye nivå i repo_hybrid (8,1 mot codex 5,6) og må regnes på nytt.
- **Poengfilene** er laget av Claude med botens kode fordi botens siste kjøring manglet CHE–AVL. Metoden gjenskapte botens
  `expected_points.csv` uten avvik (`claude/forutsetninger.md`).
- Tre runders horisont; ingen verdi av tropp eller bank etter R19. Nyheter etter 24. des morgen er ikke med.
- Rudoni (75 %, skulder) står først på benken.

## Før fristen

1. **Sjekk gratisbytter.** Ventet 1. Viser appen 2, er motorens beste **Isak, Gibbs-White → Calvert-Lewin, B.Fernandes** uten trekk (bank
   0,2): +0,87 / +7,92 mot rull med 2 gratisbytter.
2. **Haaland bekreftet hvilt mot Newcastle:** kaptein Gibbs-White, vise Groß, og Haaland på benken med Rudoni inn (Justin hvis Rudoni er ute).
   Er det bare spekulasjon, behold ham som kaptein.
3. **Calvert-Lewin skadet før byttet er gjort:** bruk O'Nien → Thomas (COV, 3,9; bank 1,3).

## Hvem gjorde hva

- **Agenten `fpl-datagrunnlag`:** data, grunnlag, R16-evaluering og kalibrering.
- **Claude:** lagnyheter, hvileantakelse, poengfiler, motorkjøringer, skadetester, beslutning og prognose.
- **Codex** (ett oppdrag, 0,86 mill. input-tokens, 18 kall): gjenregning, søk i 689 enkeltbytter, oppdeling av gevinsten, regelkontroll.
  Codex er uenig i valget og anbefaler O'Nien → Thomas.
