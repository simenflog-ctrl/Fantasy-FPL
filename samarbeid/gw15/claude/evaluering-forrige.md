# Evaluering av prognosen for runde 14

Skrevet 2026-12-08 av agenten `fpl-datagrunnlag`. Faktiske poeng kommer fra `data/live_gw14.json` (hentet 2026-12-08 13:21 UTC), og lagets
resultat fra `data/picks_gw14.json`, `data/entry.json` og `data/entry_history.json`. Prognosen er `gw14/prognose/prognose_R14.json`
(frosset 2026-12-04 14:18 UTC, committet 14:19 UTC i `fb21838`, fristen var 5. des 11:00 UTC).

R14 er `finished` og `data_checked`, så tallene er **endelige**. R13 er nå også sjekket: endelig `event/13/live/` har samme poeng og minutter
for alle spillere som de foreløpige tallene forrige uke, så R13-radene under står uendret, uten «foreløpig».

**R14 ble spilt med Free Hit**, som anbefalt. Referansen er fortsatt `rull` (ingen bytter, kaptein Haaland, vise Tavernier); `uten_fh`
(Van Hecke → Muharemović) var reserven hvis Simen ikke ville bruke chipen.

## Sjekksum

`shasum -a 256 -c prognose/SHA256SUMS` i `samarbeid/gw14`: alle sju OK (`prognose/prognose_R14.json`, `motor/spillerpoeng.csv`,
`codex/fh_naa/spillerpoeng.csv` (samme sjekksum som motorens), `motor/input/expected_points.csv`, `motor/input/player_matches.csv`,
`data/bootstrap.json`, `data/fixtures.json`). De forventede summene i prognosen (58,34 / 68,88 for anbefalt, 56,90 / 63,86 for rull,
57,40 / 64,56 for uten_fh) gjenskapes eksakt fra `motor/spillerpoeng.csv` (gw 14, ellever + kaptein).

## Hva Simen faktisk gjorde

- **Som anbefalt, uten avvik:** Free Hit med de ti midlertidige byttene (chip registrert 4. des 14:34 UTC, byttene 14:50 UTC, før
  prisjusteringen 5. des 00:00 UTC). Samme ellever, kaptein B.Fernandes, vise Haaland, benk Leno; Hall, O'Shea, Crooks i samme rekkefølge.
  Laget kostet 100,0 (inn 61,7 = ut 60,2 + bank 1,5), 0 i trekk.
- Ingen autobytter: alle i elleveren spilte (lavest N.Jackson 59 min). Visekapteinen ble ikke brukt (B.Fernandes spilte 90 min).
- Resultat: **67 poeng**, rundens rank 800 328, 11 på benken. Totalt 897, rank 91 064 (fra 182 758 etter R13).
- Troppen går tilbake til troppen ved R13-fristen i R15, med bank 1,5 (se `grunnlag.md`).

## Anbefalt mot referanse og alternativ (faktiske poeng)

Alle i de tre elleverne spilte minst 59 minutter, så autobytter spiller ingen rolle; «fast» og «med autobytter» er like i alle tre planene.

| Plan | Forventet codex | Forventet repo_hybrid | Faktisk |
|---|---|---|---|
| **Anbefalt: Free Hit (A_FH14); C B.Fernandes, V Haaland** | 58,34 | 68,88 | **67** |
| Referanse: rull (ingen bytter); C Haaland, V Tavernier | 56,90 | 63,86 | **51** |
| Reserve uten Free Hit: Van Hecke → Muharemović; C Haaland, V Tavernier | 57,40 | 64,56 | **47** |
| Simens faktiske lag (= anbefalt) | 58,34 | 68,88 | **67** |
| **Anbefalt − referanse** | +1,44 | +5,02 | **+16** |
| **Anbefalt − uten_fh** | +0,94 | +4,32 | **+20** |
| uten_fh − referanse | +0,50 | +0,70 | **−4** |

- **Mot referansen (+16):** fem spillere er i begge elleverne (Trafford 2, Silva 1, Barnes 2, Tavernier 2, Haaland 6). Free Hit-lagets seks
  andre ga 38 (B.Fernandes 16, Calvert-Lewin 13, Muharemović 4, Gibbs-White 3, Hill 1, N.Jackson 1) mot 32 fra rulls seks (Gabriel 10,
  Rudoni 8, Barry 8, Groß 3, Isak 2, Justin 1): **+6**. Kapteinen ga **+10**: B.Fernandes 16 ekstra mot Haaland 6 ekstra.
- Med Haaland som kaptein i Free Hit-laget ville resultatet blitt 57 (+6 mot rull). Kapteinsvalget var nesten likt i forventning
  (Haaland ca. 0,1 dårligere ifølge `gw14/beslutning.md`), men ga 10 poeng.
- **uten_fh (−4 mot rull):** Muharemović 4 i elleveren i stedet for Rudoni 8 (Rudoni til benken); Van Hecke (2) var på benken i rull.
- Rull hadde Tzolakis 11 på benken (Trafford 2 i mål); benkpoeng teller ikke.

Spillere i anbefalt plan (faktisk (min) / forventet codex / forventet repo_hybrid):
Trafford 2 / 4,26 / 4,60; Hill 1 / 4,78 / 4,90; Muharemović 4 / 4,64 / 5,21; Silva 1 / 5,03 / 5,14; Tavernier 2 (75) / 4,99 / 5,64;
B.Fernandes (C) 16×2 / 4,98×2 / 7,49×2; Barnes 2 / 4,81 / 4,81; Gibbs-White 3 / 4,72 / 5,29; N.Jackson 1 (59) / 4,62 / 5,69;
Calvert-Lewin 13 / 4,82 / 5,13; Haaland (V) 6 / 5,70 / 7,48. Benk: Leno 2, Hall 2, O'Shea 3, Crooks 4 (alle 90 min).

Referansens egne (ikke i Free Hit-elleveren): Gabriel 10 / 4,37 / 5,36; Groß 3 / 4,06 / 4,96; Rudoni 8 / 4,14 / 4,51; Barry 8 / 4,71 / 4,72;
Isak 2 (63) / 4,92 / 4,43; Justin 1 (75) / 4,20 / 4,73. Benk i rull: Tzolakis 11, De Cuyper 6 (67), Ødegaard 2 (61), Van Hecke 2.

## Mot de to poengsettene

- **Codex:** anbefalt 67 er 8,7 over 58,34; referansen 51 er 5,9 under 56,90; uten_fh 47 er 10,4 under 57,40.
- **Repo-hybrid:** anbefalt 67 er 1,9 under 68,88; referansen 51 er 12,9 under 63,86; uten_fh 47 er 17,6 under 64,56.
- I anbefalt plan sto B.Fernandes (32 som kaptein, forventet 9,96 / 14,98) og Calvert-Lewin (13, forventet 4,82 / 5,13) for 45 av 67.
  De ni andre i elleveren fikk til sammen 22 mot forventet 43,6 / 48,8 (Haaland 6, Muharemović 4, Gibbs-White 3, resten 1–2).
- Bootstrap viser rundesnitt 48 (høyeste 122). Mest valgte kaptein var Haaland.

## Løpende tabell

| Runde | Handling | Anbefalt faktisk | Referanse faktisk (fast / autobytter) | Forventet gevinst (codex / repo) | Faktisk gevinst (fast / autobytter) | Lagets poeng (offisielt) |
|---|---|---|---|---|---|---|
| R8 | Szoboszlai → Tavernier, WC holdt | 61 | 51 / 53 | +1,4 / +1,7 | +10 / +8 | 61 |
| R9 | Wildcard (11 inn) | 48 | 57 / 57 | +8,0 / +7,4 | −9 / −9 | 48 |
| R10 | Rull (ingen bytter), ikke BB | 88 | 88 / 88 (= anbefalt) | 0 / 0 | 0 / 0 | 88 |
| R11 | Muharemović → Van Hecke, Bench Boost (referanse: rull med BB) | 67 | 63 / 63 | +0,9 / +1,4 | +4 / +4 | 67 |
| R12 | Dasilva, Silva → Justin, Bogle; C De Cuyper | 49 | 46 / 46 | +0,6 / +0,8 | +3 / +3 | 56 (C Haaland) |
| R13 | Bogle, Mbeumo → Silva, Barnes; C Haaland | 66 | 49 / 49 | +1,5 / +1,1 | +17 / +17 | 66 |
| R14 | Free Hit (10 midlertidig inn); C B.Fernandes | 67 | 51 / 51 | +1,4 / +5,0 | +16 / +16 | 67 |
| **Sum** | | 446 | 405 / 407 | +13,8 / +17,4 | +41 / +39 | 453 |

Anbefalt mot frosset alternativ (bare runder der alternativet ikke er referansen):

| Runde | Alternativ | Alternativ faktisk | Forventet gevinst for anbefalt (codex / repo) | Faktisk gevinst |
|---|---|---|---|---|
| R10 | Ødegaard, Dasilva → Iwobi, Van Hecke | 79 | +0,1 / −0,3 i R10 (R10–R13: +1,2 / +1,6) | +9 |
| R11 | C: Dasilva, Mbeumo → Van Hecke, Le Fée (BB) | 71 | −0,5 / −0,7 i R11 (R11–R14: +2,1 / +0,5) | −4 |
| R12 | Claudes P: Ødegaard, Dasilva → Le Fée, Konsa | 46 | +0,8 / −0,2 i R12 (R12–R14: −1,5 / −5,0) | +3 |
| R13 | Claudes P: Isak, Mbeumo → N.Jackson, Rogers | 49 | +1,9 / −0,6 i R13 (R13–R15: +4,6 / −2,8) | +17 |
| R14 | Uten Free Hit: Van Hecke → Muharemović | 47 | +0,9 / +4,3 i R14 (R14–R19: +1,5 / +2,0 ifølge `gw14/beslutning.md`) | +20 |

Anbefalt plan, forventet mot faktisk (fast ellever; R11 med Bench Boost, alle 15 teller; R14 Free Hit-laget):

| Runde | Forventet codex | Forventet repo_hybrid | Faktisk | Faktisk − codex | Faktisk − repo_hybrid |
|---|---|---|---|---|---|
| R8 | 52,3 | 64,0 | 61 | +8,7 | −3,0 |
| R9 | 56,0 | 62,8 | 48 | −8,0 | −14,8 |
| R10 | 56,3 | 64,7 | 88 | +31,7 | +23,3 |
| R11 | 74,3 | 84,1 | 67 | −7,3 | −17,1 |
| R12 | 55,3 | 60,9 | 49 | −6,3 | −11,9 |
| R13 | 57,1 | 63,7 | 66 | +8,9 | +2,3 |
| R14 | 58,3 | 68,9 | 67 | +8,7 | −1,9 |
| **Sum** | 409,6 | 469,1 | 446 | +36,4 | −23,1 |

Sju utfall beviser lite. Summen over R8–R14 ligger fortsatt mellom de to poengsettene (over codex, under repo_hybrid). Den faktiske gevinsten
mot referansen i R14 (+16) er mye større enn den forventede (+1,4 / +5,0), og 10 av de 16 poengene kom fra kapteinsvalget, som var nesten
likt i forventning. Spriket fra runde til runde (−17 til +32 mot forventet) er fortsatt mye større enn forskjellen mellom planene.

## Prognoseevaluering (spillernivå)

R14 er lagt inn i `samarbeid/kalibrering/logg.csv` med `oppdater.py` (uendret skript): 286 spillere med forventet ≥ 1 i minst ett
poengsett, 35 av dem med 0 minutter. Kilden er den frosne `gw14/motor/spillerpoeng.csv` (gw == 14; sjekksummen er kontrollert av skriptet),
og prisene er fra `gw14/data/bootstrap.json`. R14 er endelig (`data_checked`).
**`i_tropp` og `kaptein` følger skriptets vanlige logikk og bygger på `picks_gw14.json`, altså Free Hit-laget**: de 15 som faktisk spilte R14
er merket (kaptein B.Fernandes), mens spillerne i R15-troppen som var ute av laget i R14 (Tzolakis, Gabriel, Van Hecke, De Cuyper, Justin,
Groß, Rudoni, Ødegaard, Barry, Isak), har `i_tropp` = 0 i R14.
R13-radene (foreløpige forrige uke) er kontrollert mot endelig `event/13/live/` og er uendret (276 av 276).
Oversikten står i `samarbeid/kalibrering/oversikt.md`.

| Utvalg | Codex skjevhet (SE) | Repo_hybrid skjevhet (SE) |
|---|---|---|
| R14 alle | +0,27 (0,18) | +0,05 (0,18) |
| R8–R14 alle | +0,31 (0,07) | +0,07 (0,07) |
| Topp ti forventet, R8–R14 | −0,06 (0,52) | −0,92 (0,52) |

**Tydelige skjevheter etter kriteriet** (> 2 SE, samme fortegn i minst fire runder, sju runder):

| Poengsett | Gruppe | Skjevhet (SE) | n | Per runde R8 / R9 / R10 / R11 / R12 / R13 / R14 | Endring fra forrige uke |
|---|---|---|---|---|---|
| codex | GKP < 5,0 | +0,81 (0,32) | 81 | +1,58 / +0,44 / +0,57 / +1,29 / −0,84 / +0,97 / +1,75 | **Ny** (var +0,66, SE 0,34) |
| codex | MID < 5,0 | +0,54 (0,21) | 168 | +0,10 / +0,50 / +0,77 / +0,53 / +1,24 / −0,13 / +0,82 | Fortsatt (sterkere) |
| codex | MID 5,0–7,4 | +0,32 (0,11) | 679 | +0,52 / +0,03 / +0,28 / +0,71 / +0,63 / +0,22 / −0,22 | Fortsatt (svakere; R14 negativ) |
| repo_hybrid | GKP < 5,0 | +0,66 (0,33) | 81 | +1,48 / +0,29 / +0,45 / +1,14 / −1,02 / +0,76 / +1,60 | **Ny** (var +0,51, SE 0,34); akkurat over grensen (2,01 SE) |
| repo_hybrid | MID 7,5–9,9 | −1,07 (0,40) | 63 | −2,50 / −0,73 / −0,27 / −1,89 / −1,41 / −0,11 / −0,61 | Fortsatt (alle sju runder negative) |

Falt ut siden forrige uke:
- **repo_hybrid topp ti:** nå −0,92 (SE 0,52, 1,78 SE), under grensen; R14 +0,83 (B.Fernandes 16, Calvert-Lewin 13, Gabriel 10,
  Dewsbury-Hall 10). Fem av sju runder er fortsatt negative. Denne skjevheten ble brukt som uttalt antakelse i kapteinsvalget i gw14;
  den oppfyller ikke kriteriet nå.

Forbehold som hovedagenten bør vurdere før noe brukes:
- GKP < 5,0 bygger på 81 observasjoner fra 11–12 keepere per runde; R14 trekkes opp av Tzolakis 11, Verbruggen 9 og Roefs 9. R12 er negativ
  i begge poengsett. I egen tropp er Tzolakis (4,7) i gruppen; Trafford (5,1 i gw14-prisene) er i GKP 5,0–7,4, som ikke har noen skjevhet
  (+0,30 / +0,09).
- Haaland alene (FWD ≥ 10,0): repo −2,45 (SE 1,44), codex −0,56 (SE 1,33); under 2 SE. Haaland 6 mot 5,70 / 7,48 i R14.
- MID 7,5–9,9 (repo) har 63 observasjoner fra omtrent ni spillere per runde.
- 28 grupper testes (26 posisjon × prisklasse + to topp ti); med 2 SE ventes omtrent én falsk treff, men kravet om samme fortegn i fire runder
  demper det.

Svakere mønstre (noteres, brukes ikke): codex FWD 5,0–7,4 +0,51 (SE 0,27; 1,90 SE); codex DEF < 5,0 +0,23 (SE 0,13; 1,77 SE);
codex MID 7,5–9,9 −0,60 (SE 0,40); repo_hybrid topp ti −0,92 (SE 0,52); repo_hybrid FWD ≥ 10,0 −2,45 (SE 1,44, bare Haaland);
repo_hybrid MID < 5,0 +0,34 (SE 0,20); repo_hybrid MID ≥ 10,0 −1,38 (SE 2,12, bare B.Fernandes).
