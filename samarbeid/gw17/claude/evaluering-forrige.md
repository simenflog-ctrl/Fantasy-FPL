# Evaluering av prognosen for runde 16

Skrevet 2026-12-24 av agenten `fpl-datagrunnlag`. Faktiske poeng kommer fra `data/live_gw16.json` (hentet 2026-12-24 06:40 UTC), og lagets
resultat fra `data/picks_gw16.json`, `data/entry.json`, `data/entry_history.json` og `data/transfers.json`. Prognosen er
`gw16/prognose/prognose_R16.json` (frosset 2026-12-19 08:11 UTC, committet 08:14 UTC i `901a077`, fristen var 11:00 UTC).

R16 er `finished` og `data_checked`, så tallene er **endelige**.

## Sjekksum

`shasum -a 256 -c prognose/SHA256SUMS` i `samarbeid/gw16`: alle seks OK (`prognose/prognose_R16.json`, `motor/spillerpoeng.csv`,
`motor/input/expected_points.csv`, `motor/input/player_matches.csv`, `data/bootstrap.json`, `data/fixtures.json`).
De forventede summene for anbefalt plan (59,36 / 68,43) gjenskapes fra spillertallene i prognosen (ellever + kaptein; avrunding ≤ 0,01).

## Hva Simen faktisk gjorde

- **Som anbefalt:** Van Hecke → O'Nien (19. des 08:22 UTC; salg 5,1, kjøp 3,9, bank 1,3), samme ellever, kaptein Haaland og samme benk.
- **Ett avvik:** visekaptein Groß i stedet for De Cuyper. Uten betydning, siden Haaland spilte 90 minutter.
- Ingen autobytter; alle elleve spilte.
- Resultat: **92 poeng**, rundens rank 1 241 253, 10 på benken (Justin 6, Barry 2, Rudoni 2, Tzolakis 0). Totalt 1051, rank 103 339
  (fra 115 670). Rundesnitt 68, høyeste 155.

## Anbefalt mot referanse og alternativer (faktiske poeng)

Ingen i noen av elleverne hadde 0 minutter, så fast ellever og autobytter gir samme tall.

| Plan | Forventet codex | Forventet repo_hybrid | Faktisk |
|---|---|---|---|
| **Anbefalt: Van Hecke → O'Nien; C Haaland, V De Cuyper** | 59,36 | 68,43 | **92** |
| Referanse: rull (Justin i elleveren); C Haaland, V De Cuyper | 59,06 | 67,67 | **97** |
| Claudes P: Van Hecke → Jacquet | 60,23 | 68,69 | **94** |
| B = X: Isak → N. Jackson (Justin i elleveren) | 58,69 | 68,27 | **97** |
| Simens faktiske lag (= anbefalt, vise Groß) | 59,36 | 68,43 | **92** |
| **Anbefalt − referanse** | +0,30 | +0,76 | **−5** |
| **Anbefalt − Jacquet** | −0,87 | −0,26 | **−2** |
| **Anbefalt − B** | +0,67 | +0,16 | **−5** |

- **Mot referansen (−5):** hele forskjellen er O'Nien (1) mot Justin (6) på den fjerde forsvarsplassen. Justin sto på benken i anbefalt plan.
- **Mot Jacquet (−2):** Jacquet fikk 3, O'Nien 1. Van Hecke, som ble solgt, fikk 3 (90 min).
- **Mot B (−5):** N. Jackson og Isak fikk begge 2, så også her er forskjellen O'Nien mot Justin. Valget mellom Isak og N. Jackson
  betydde ingenting i R16.
- **Kaptein:** Haaland 13 (×2 = 26). Barnes (18) ville gitt +5, De Cuyper (14) +1. Haaland var klart høyest i forventning (6,33 / 8,04).
- Byttet ble begrunnet med pengene det frigjør til R17, så R16 alene måler ikke hele planen.

Spillere i anbefalt plan (faktisk (min hvis under 90) / forventet codex / forventet repo_hybrid):
Trafford 6 / 4,19 / 4,36; Gabriel 3 / 4,71 / 5,52; De Cuyper (V) 14 (86) / 5,48 / 6,17; O'Nien 1 / 3,25 / 4,14; Silva 10 / 5,06 / 5,24;
Ødegaard 2 (82) / 4,89 / 5,62; Groß 8 / 5,28 / 6,35; Barnes 18 / 4,26 / 4,53; Gibbs-White 2 / 5,00 / 6,14; Isak 2 (76) / 4,58 / 4,29;
Haaland (C) 13×2 / 6,33×2 / 8,04×2. Benk: Tzolakis 0, Justin 6 (61), Barry 2, Rudoni 2 (63).

## Mot de to poengsettene

- **Codex:** 92 er 32,6 over 59,36. **Repo-hybrid:** 92 er 23,6 over 68,43.
- Fire spillere sto for 68 av 92: Haaland 26 (med dobling), Barnes 18, De Cuyper 14 og Silva 10. De sju andre fikk 24 mot forventet
  31,9 / 36,4. Runden var høy generelt (snitt 68).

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
| R16 | Van Hecke → O'Nien; C Haaland | 92 | 97 / 97 | +0,3 / +0,8 | −5 / −5 | 92 |
| **Sum** | | 600 | 562 / 566 | +14,4 / +20,1 | +36 / +34 | 607 |

Anbefalt mot frosset alternativ (bare runder der alternativet ikke er referansen):

| Runde | Alternativ | Alternativ faktisk | Forventet gevinst for anbefalt (codex / repo) | Faktisk gevinst |
|---|---|---|---|---|
| R10 | Ødegaard, Dasilva → Iwobi, Van Hecke | 79 | +0,1 / −0,3 i R10 (R10–R13: +1,2 / +1,6) | +9 |
| R11 | C: Dasilva, Mbeumo → Van Hecke, Le Fée (BB) | 71 | −0,5 / −0,7 i R11 (R11–R14: +2,1 / +0,5) | −4 |
| R12 | Claudes P: Ødegaard, Dasilva → Le Fée, Konsa | 46 | +0,8 / −0,2 i R12 (R12–R14: −1,5 / −5,0) | +3 |
| R13 | Claudes P: Isak, Mbeumo → N.Jackson, Rogers | 49 | +1,9 / −0,6 i R13 (R13–R15: +4,6 / −2,8) | +17 |
| R14 | Uten Free Hit: Van Hecke → Muharemović | 47 | +0,9 / +4,3 i R14 (R14–R19: +1,5 / +2,0 ifølge `gw14/beslutning.md`) | +20 |
| R15 | B: Ødegaard → Gibbs-White (Ødegaard-regelen) | 49 (fast 47) | −0,4 / +0,4 i R15 (R15–R19: −1,7 / +0,9 ifølge `gw15/beslutning.md`) | +13 |
| R16 | Claudes P: Van Hecke → Jacquet | 94 | −0,9 / −0,3 i R16 (R16–R19, fast lag: −4,4 / −2,6) | −2 |
| R16 | B: Isak → N. Jackson (høyest blanding, valgt bort av regelen) | 97 | +0,7 / +0,2 i R16 (R16–R19, fast lag: +2,8 / −1,0) | −5 |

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
| R16 | 59,4 | 68,4 | 92 | +32,6 | +23,6 |
| **Sum** | 526,8 | 604,4 | 598 | +71,2 | −6,4 |

Ni utfall beviser lite. Summen over R8–R16 ligger fortsatt mellom de to poengsettene, nå svært nær repo_hybrid (−6,4 av 604). R16 var første
runde siden R9 der anbefalt plan ga mindre enn referansen; begge alternativene slo den også.

## Prognoseevaluering (spillernivå)

R16 er lagt inn i `samarbeid/kalibrering/logg.csv` med `oppdater.py` (uendret skript): 291 spillere med forventet ≥ 1 i minst ett
poengsett, 31 av dem med 0 minutter. Kilden er den frosne `gw16/motor/spillerpoeng.csv` (gw == 16; sjekksummen er kontrollert av skriptet),
og prisene er fra `gw16/data/bootstrap.json`. Oversikten står i `samarbeid/kalibrering/oversikt.md`.

| Utvalg | Codex skjevhet (SE) | Repo_hybrid skjevhet (SE) |
|---|---|---|
| R16 alle | +0,27 (0,17) | +0,06 (0,17) |
| R8–R16 alle | +0,31 (0,06) | +0,08 (0,06) |
| Topp ti forventet, R8–R16 | −0,05 (0,44) | −0,70 (0,46) |

**Tydelige skjevheter etter kriteriet** (> 2 SE, samme fortegn i minst fire runder, ni runder):

| Poengsett | Gruppe | Skjevhet (SE) | n | Per runde R8 / R9 / R10 / R11 / R12 / R13 / R14 / R15 / R16 | Endring fra forrige uke |
|---|---|---|---|---|---|
| codex | DEF < 5,0 | +0,23 (0,11) | 585 | +0,56 / +0,30 / +0,15 / −0,16 / −0,13 / +0,57 / +0,32 / +0,27 / +0,21 | **Ny** (var +0,24, 1,92 SE; nå 2,04 SE) |
| codex | MID < 5,0 | +0,43 (0,17) | 229 | +0,10 / +0,50 / +0,77 / +0,53 / +1,24 / −0,13 / +0,82 / +0,10 / +0,15 | Fortsatt (svakere, var +0,47) |
| codex | MID 5,0–7,4 | +0,37 (0,10) | 871 | +0,52 / +0,03 / +0,28 / +0,71 / +0,63 / +0,22 / −0,22 / +0,68 / +0,45 | Fortsatt (var +0,36); 3,8 SE, den sterkeste |
| codex | FWD 5,0–7,4 | +0,50 (0,24) | 214 | +0,47 / +0,54 / +1,19 / +0,90 / +0,52 / −0,26 / +0,29 / +1,28 / −0,26 | Fortsatt (svakere, var +0,62); 2,09 SE |
| repo_hybrid | MID 7,5–9,9 | −0,96 (0,34) | 81 | −2,50 / −0,73 / −0,27 / −1,89 / −1,41 / −0,11 / −0,61 / +0,02 / −1,22 | Fortsatt (var −0,93); 2,8 SE |

Falt ut siden forrige uke:
- **repo_hybrid topp ti:** nå −0,70 (SE 0,46; 1,52 SE), var −1,00; R16 +1,68 (Haaland 13, De Cuyper 14, B.Fernandes 15, Silva 10).

Forbehold som hovedagenten bør vurdere før noe brukes:
- Codex DEF < 5,0 og FWD 5,0–7,4 er så vidt over grensen (2,04 og 2,09 SE).
- Codex-skjevhetene er positive i de fleste grupper; hele codex-settet ligger +0,31 for lavt per spiller.
- MID 7,5–9,9 (repo) bygger på ni spillere per runde; Gibbs-White er i gruppen.
- Rundt 28 grupper testes; med 2 SE ventes omtrent én falsk treff, men kravet om samme fortegn i fire runder demper det.

Svakere mønstre (noteres, brukes ikke): codex GKP < 5,0 +0,47 (SE 0,28); codex MID 7,5–9,9 −0,51 (SE 0,34); repo_hybrid FWD 5,0–7,4
+0,38 (SE 0,24); repo_hybrid MID 5,0–7,4 +0,16 (SE 0,10); repo_hybrid FWD ≥ 10,0 −1,59 (SE 1,37, bare Haaland).
