# Evaluering av prognosen for runde 15

Skrevet 2026-12-17 av agenten `fpl-datagrunnlag`. Faktiske poeng kommer fra `data/live_gw15.json` (hentet 2026-12-17 11:57 UTC), og lagets
resultat fra `data/picks_gw15.json`, `data/entry.json`, `data/entry_history.json` og `data/transfers.json`. Prognosen er
`gw15/prognose/prognose_R15.json` (frosset 2026-12-08 15:47 UTC, committet 20:20 UTC i `3b61e34`, fristen var 12. des 13:30 UTC).

R15 er `finished` og `data_checked`, så tallene er **endelige**.

## Sjekksum

`shasum -a 256 -c prognose/SHA256SUMS` i `samarbeid/gw15`: alle seks OK (`prognose/prognose_R15.json`, `motor/spillerpoeng.csv`,
`motor/input/expected_points.csv`, `motor/input/player_matches.csv`, `data/bootstrap.json`, `data/fixtures.json`).
De forventede summene for anbefalt plan (57,79 / 66,90) gjenskapes fra spillertallene i prognosen (ellever + kaptein).

## Hva Simen faktisk gjorde

- **Som anbefalt:** Tavernier → Gibbs-White (`transfers.json`, 11. des 09:37 UTC; salg 6,6, kjøp 8,0, bank 0,1). Byttet ble gjort fredag
  morgen, etter prisjusteringene 9.–11. des, ikke «i kveld» 8. des som anbefalt. Prisene holdt seg, så det kostet ingenting.
- Samme ellever, kaptein Haaland, vise Gibbs-White, benk Trafford; Barry, Silva, Justin.
- **Én autobytte:** Van Hecke (syk, 0 min; nyheten kom 14. des 20:30 UTC, etter fristen) ut, Silva inn. Barry (første på benken) ble
  hoppet over fordi elleveren trengte en tredje forsvarer. Silva ga 2, så autobyttet ga +2.
- Resultat: **62 poeng**, rundens rank 3 995 610, 19 på benken (Trafford 11, Justin 6, Barry 2, Van Hecke 0). Totalt 959, rank 115 670
  (fra 91 064). Rundesnitt 55, høyeste 145.

## Anbefalt mot referanse og alternativ (faktiske poeng)

| Plan | Forventet codex | Forventet repo_hybrid | Faktisk fast ellever | Faktisk med autobytter |
|---|---|---|---|---|
| **Anbefalt: Tavernier → Gibbs-White; C Haaland, V Gibbs-White** | 57,79 | 66,90 | 60 | **62** |
| Referanse: rull (ingen bytter); C Haaland, V De Cuyper | 57,53 | 65,05 | 60 | **62** |
| Alternativ B: Ødegaard → Gibbs-White (stoppet av Ødegaard-regelen) | 58,17 | 66,49 | 47 | **49** |
| Simens faktiske lag (= anbefalt) | 57,79 | 66,90 | 60 | **62** |
| **Anbefalt − referanse** | +0,26 | +1,85 | **0** | **0** |
| **Anbefalt − B** | −0,38 | +0,41 | **+13** | **+13** |

- **Mot referansen (0):** elleverne er like bortsett fra Gibbs-White (anbefalt) mot Barry (rull), og begge fikk 2. Tavernier, som anbefalt
  solgte, fikk 2 (71 min) på rulls benk. Autobyttet (Silva for Van Hecke) er likt i begge planene.
- **Mot B (+13):** B solgte Ødegaard, som fikk 15 (rundens beste i troppen); Gibbs-White, som tok plassen hans, fikk 2. Ødegaard-regelen
  sparte 13 poeng denne runden. Ødegaard hadde lavest forventning i elleveren (3,97 / 4,48).
- **Kaptein:** Haaland 6 (×2 = 12). Ødegaard (15) ville gitt +9, Groß eller Tzolakis (10) +4. Haaland var klart høyest i forventning
  (6,31 / 8,08).
- Gevinsten fra anbefalt plan var ventet å komme i R15 (+0,26 / +1,85); R15–R17 med samme ellever +0,83 / +4,73. Rull planla samme bytte i R16,
  så resten av gevinsten avhenger av hva som skjer i R16.

Spillere i anbefalt plan (faktisk (min) / forventet codex / forventet repo_hybrid):
Tzolakis 10 / 4,50 / 4,79; Gabriel 2 / 4,54 / 5,43; Van Hecke 0 (0) / 4,08 / 4,57; De Cuyper 2 / 4,91 / 5,45; Ødegaard 15 / 3,97 / 4,48;
Groß 10 / 4,66 / 5,42; Rudoni 2 / 4,52 / 5,20; Barnes 3 (75) / 4,69 / 5,24; Gibbs-White (V) 2 / 4,60 / 5,92; Isak 2 (79) / 4,70 / 4,24;
Haaland (C) 6×2 / 6,31×2 / 8,08×2. Benk: Trafford 11, Barry 2 (62), Silva 2 (inn), Justin 6. Tavernier (solgt) 2 (71).

## Mot de to poengsettene

- **Codex:** anbefalt 60 (fast) er 2,2 over 57,79; 62 med autobytte er 4,2 over.
- **Repo-hybrid:** anbefalt 60 er 6,9 under 66,90; 62 med autobytte er 4,9 under.
- Tre spillere sto for 35 av 60 i fast ellever: Ødegaard 15, Tzolakis 10 og Groß 10. De åtte andre fikk 25 (med kapteinsdobling) mot
  forventet 44,7 / 52,2. Seks av elleveren fikk 2 eller mindre.
- Repo-hybrids topp ti (Haaland 8,08, B.Fernandes 7,48, Gibbs-White 5,92 …) bommet igjen: −1,49 i snitt i R15 (se under).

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
| R15 | Tavernier → Gibbs-White; C Haaland | 62 (fast 60) | 60 / 62 | +0,3 / +1,9 | 0 / 0 | 62 |
| **Sum** | | 508 | 465 / 469 | +14,1 / +19,3 | +41 / +39 | 515 |

Anbefalt mot frosset alternativ (bare runder der alternativet ikke er referansen):

| Runde | Alternativ | Alternativ faktisk | Forventet gevinst for anbefalt (codex / repo) | Faktisk gevinst |
|---|---|---|---|---|
| R10 | Ødegaard, Dasilva → Iwobi, Van Hecke | 79 | +0,1 / −0,3 i R10 (R10–R13: +1,2 / +1,6) | +9 |
| R11 | C: Dasilva, Mbeumo → Van Hecke, Le Fée (BB) | 71 | −0,5 / −0,7 i R11 (R11–R14: +2,1 / +0,5) | −4 |
| R12 | Claudes P: Ødegaard, Dasilva → Le Fée, Konsa | 46 | +0,8 / −0,2 i R12 (R12–R14: −1,5 / −5,0) | +3 |
| R13 | Claudes P: Isak, Mbeumo → N.Jackson, Rogers | 49 | +1,9 / −0,6 i R13 (R13–R15: +4,6 / −2,8) | +17 |
| R14 | Uten Free Hit: Van Hecke → Muharemović | 47 | +0,9 / +4,3 i R14 (R14–R19: +1,5 / +2,0 ifølge `gw14/beslutning.md`) | +20 |
| R15 | B: Ødegaard → Gibbs-White (Ødegaard-regelen) | 49 (fast 47) | −0,4 / +0,4 i R15 (R15–R19: −1,7 / +0,9 ifølge `gw15/beslutning.md`) | +13 |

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
| R15 | 57,8 | 66,9 | 60 | +2,2 | −6,9 |
| **Sum** | 467,4 | 536,0 | 506 | +38,6 | −30,0 |

Åtte utfall beviser lite. Summen over R8–R15 ligger fortsatt mellom de to poengsettene (over codex, under repo_hybrid). R15 ga ingen
faktisk gevinst mot referansen (forventet +0,3 / +1,9). Den største enkeltforskjellen denne runden var Ødegaard-regelen (+13 mot B).

## Prognoseevaluering (spillernivå)

R15 er lagt inn i `samarbeid/kalibrering/logg.csv` med `oppdater.py` (uendret skript): 287 spillere med forventet ≥ 1 i minst ett
poengsett, 40 av dem med 0 minutter. Kilden er den frosne `gw15/motor/spillerpoeng.csv` (gw == 15; sjekksummen er kontrollert av skriptet),
og prisene er fra `gw15/data/bootstrap.json`. `i_tropp` og `kaptein` bygger på `picks_gw15.json` (kaptein Haaland). R15 er endelig.
Oversikten står i `samarbeid/kalibrering/oversikt.md`.

| Utvalg | Codex skjevhet (SE) | Repo_hybrid skjevhet (SE) |
|---|---|---|
| R15 alle | +0,37 (0,19) | +0,16 (0,19) |
| R8–R15 alle | +0,31 (0,06) | +0,08 (0,06) |
| Topp ti forventet, R8–R15 | −0,19 (0,47) | −1,00 (0,47) |

**Tydelige skjevheter etter kriteriet** (> 2 SE, samme fortegn i minst fire runder, åtte runder):

| Poengsett | Gruppe | Skjevhet (SE) | n | Per runde R8 / R9 / R10 / R11 / R12 / R13 / R14 / R15 | Endring fra forrige uke |
|---|---|---|---|---|---|
| codex | MID < 5,0 | +0,47 (0,18) | 199 | +0,10 / +0,50 / +0,77 / +0,53 / +1,24 / −0,13 / +0,82 / +0,10 | Fortsatt (svakere, var +0,54) |
| codex | MID 5,0–7,4 | +0,36 (0,10) | 772 | +0,52 / +0,03 / +0,28 / +0,71 / +0,63 / +0,22 / −0,22 / +0,68 | Fortsatt (sterkere, var +0,32) |
| codex | FWD 5,0–7,4 | +0,62 (0,27) | 186 | +0,47 / +0,54 / +1,19 / +0,90 / +0,52 / −0,26 / +0,29 / +1,28 | **Ny** (var +0,51, SE 0,27; 1,90 SE) |
| repo_hybrid | MID 7,5–9,9 | −0,93 (0,37) | 72 | −2,50 / −0,73 / −0,27 / −1,89 / −1,41 / −0,11 / −0,61 / +0,02 | Fortsatt (svakere, var −1,07; R15 første positive runde) |
| repo_hybrid | Topp ti | −1,00 (0,47) | 80 | −2,70 / +0,38 / −1,16 / −1,67 / −0,73 / −1,42 / +0,83 / −1,49 | **Tilbake** (var −0,92, SE 0,52, under grensen i gw15); 2,13 SE |

Falt ut siden forrige uke:
- **codex GKP < 5,0:** nå +0,56 (SE 0,30), under grensen; R15 −1,13.
- **repo_hybrid GKP < 5,0:** nå +0,40 (SE 0,31), under grensen; R15 −1,36.

Forbehold som hovedagenten bør vurdere før noe brukes:
- Repo topp ti er akkurat over grensen (2,13 SE), og skjevheten har vært over og under grensen fra uke til uke. Seks av åtte runder
  negative. Haaland er i alle åtte topp ti-utvalgene (repo FWD ≥ 10,0: −2,41, SE 1,25, 1,93 SE, bare Haaland).
- Codex FWD 5,0–7,4 er ny og trekkes av R15 (+1,28); sju av åtte runder positive.
- MID 7,5–9,9 (repo) bygger på omtrent ni spillere per runde; Gibbs-White er i gruppen.
- 28 grupper testes; med 2 SE ventes omtrent én falsk treff, men kravet om samme fortegn i fire runder demper det.

Svakere mønstre (noteres, brukes ikke): codex DEF < 5,0 +0,24 (SE 0,12; 1,92 SE); codex GKP < 5,0 +0,56
(SE 0,30); codex GKP 5,0–7,4 +0,54 (SE 0,33); repo_hybrid FWD 5,0–7,4 +0,48 (SE 0,26); repo_hybrid MID < 5,0 +0,27 (SE 0,18);
repo_hybrid FWD ≥ 10,0 −2,41 (SE 1,25, bare Haaland); repo_hybrid MID ≥ 10,0 −1,77 (SE 1,87, bare B.Fernandes).
