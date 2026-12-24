# Forutsetninger runde 17 (Claude)

Skrevet 24. des 2026 ca. 06:55 UTC, før motorens tall er lest. Startet automatisk; Simen har ikke gitt opplysninger.
**[API]** = `data/` hentet 24. des 06:40 UTC. **[nyhet]** = lest 24. des. **[antakelse]** = Claudes vurdering.

## Haaland: ventet hvile i julen
- **[nyhet]** Maresca sa 23. des at Haaland må få hvile og at det er umulig for ham å spille alle kampene. Han sa ikke hvilken kamp
  ([The False 9](https://thefalse9.com/2026/12/haaland-rest-maresca-impossible-every-game-newcastle-everton-23-december.html),
  [Goal](https://www.goal.com/en-sg/news/enzo-maresca-erling-haaland-rest-man-city-festive/blt85c9ca230dc48d96)).
- **[nyhet]** 1 429 av 1 440 ligaminutter. Hvilte i ligacupen 18. des. Semenyo er tilbake og er alternativet på topp.
- **[nyhet]** The False 9 og Premier League News Now tror hvilen kommer mot Everton (R18). Det er journalistenes gjetning.
- **[antakelse]** Faktor på startandel og minutter: R17 0,93, R18 0,65, R19 0,92 (samlet ca. en halv kamp hvile). Fordelingen er skjønn og
  testes med en kjøring uten overstyring og en med strengere R18.

## Egen tropp ellers
- Rudoni (COV) d, 75 %, skulder **[API]**; vurderes før Chelsea søndag **[nyhet]**. Motoren bruker 75 %.
- De andre 13 er `a` **[API]**, og ingen av dem har skadenyheter i det som er lest. Justin er frisk igjen. Ingen andre overstyringer.
- Ingen i troppen er suspendert **[API]**. Gule kort: De Cuyper, Silva og Groß har fire. Ett til kan gi utestengelse i R18 **[antakelse]**.

## Andre nyheter
- Ute: Brobbey (SUN), Mateta (CRY), Kelleher (BRE), Colwill (CHE), Araujo (LIV), Garner (EVE), Wissa (NEW), Ampadu (LEE), Robinson (FUL)
  **[API/nyhet]**. Virgil 25 % **[API]**. Isidor (SUN) 75 % **[API]**. Motoren tar flaggene fra API-et.
- Flere pressekonferanser kommer trolig før fristen; en samlet tidsplan er ikke funnet.
- Fantasy Football Scout-siden ble bare delvis lest.

## Kampprogram, chips og priser
- Ingen blanke eller doble runder. R17 26.–27. des, R18 29.–30. des, R19 1.–3. jan **[API]**. Ingen lagfaktor for rotasjon **[antakelse]**.
- 1 gratisbytte (beregnet), bank 1,3. Ingen chips før R20. Motorens horisont er bare R17–R19.
- Prisjusteringer 25. og 26. des 00:00 UTC, begge før fristen. Isak (−231 000 netto) kan falle til 9,1; salgsprisen er da fortsatt 9,1.

## Poengfilene
Botens siste kjøring (21. des) mangler CHE–AVL, og motoren ville stoppet. Claude kjørte botens uendrede kode (`src/` fra `70006c6`:
`fetch`, `build_matches`, `team_strength`, `minutes`, `expected_points`) i en isolert kopi utenfor repoet 24. des, og la
`player_matches.csv` og `expected_points.csv` i `motor/input/`. `--frys` er derfor ikke brukt. `data/` i roten er ikke endret.
Kontroll: med CHE–AVL nullet ut gjenskaper samme miljø botens `expected_points.csv` uten avvik i noen av 4116 rader;
`player_matches.csv` avviker i én rad (bps, 2 poeng).
