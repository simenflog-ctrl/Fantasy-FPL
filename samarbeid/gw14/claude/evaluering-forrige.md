# Evaluering av prognosen for runde 13 (FORELØPIG)

Skrevet 2026-12-04 av agenten `fpl-datagrunnlag`. Faktiske poeng kommer fra `data/live_gw13.json` (hentet 2026-12-04 08:51 UTC),
og lagets resultat fra `data/picks_gw13.json`, `data/entry.json` og `data/entry_history.json`. Prognosen er `gw13/prognose/prognose_R13.json`
(frosset 2026-11-30 20:18 UTC, committet 20:21 UTC, fristen var 1. des 18:30 UTC).

**FORELØPIG:** R13 har `finished` = false og `data_checked` = false i `bootstrap.json` (`is_current` = 13). Alle ti kampene er ferdigspilt
(`finished_provisional` = true), og bonus står i `fixtures.json` for alle ti. Tallene under kan endres litt ved den offisielle sjekken.
Til sammenligning endret ikke R12 seg ved sjekken (se `grunnlag.md`), så R12-raden i tabellene under er nå endelig.

## Sjekksum

`shasum -a 256 -c prognose/SHA256SUMS` i `samarbeid/gw13`: alle seks OK (`prognose/prognose_R13.json`, `motor/spillerpoeng.csv`,
`motor/input/expected_points.csv`, `motor/input/player_matches.csv`, `data/bootstrap.json`, `data/fixtures.json`).
De forventede summene i prognosen (57,13 / 63,71 for anbefalt, 55,65 / 62,60 for rull, 55,21 / 64,31 for P, 56,50 / 63,30 for 1 FT)
gjenskapes eksakt fra `motor/spillerpoeng.csv` (gw 13, ellever + kaptein).

## Hva Simen faktisk gjorde

- **Som anbefalt:** Bogle → Silva og Mbeumo → Barnes (2 gratisbytter, 0 i trekk, bank 1,5), gjort 30. nov 17:53 UTC, før prisjusteringen.
  Samme ellever og kaptein Haaland.
- **Avvik:** visekaptein **Isak** (anbefalt Tavernier) og benk De Cuyper foran Ødegaard (anbefalt omvendt). Ingen poengeffekt: Haaland
  spilte 90 minutter, og ingen i elleveren hadde 0 minutter.
- Resultat: **66 poeng** (foreløpig), rundens rank 144 778, ingen autobytter, 8 på benken. Totalt 830, rank 163 349 (fra 357 893).

## Anbefalt mot referanse og alternativ (faktiske poeng)

Alle i elleverne spilte minst 28 minutter, så autobytter spiller ingen rolle; «fast» og «med autobytter» er like i alle fire planene.

| Plan | Forventet codex | Forventet repo_hybrid | Faktisk |
|---|---|---|---|
| **Anbefalt C:** Bogle, Mbeumo → Silva, Barnes; C Haaland | 57,13 | 63,71 | **66** |
| Referanse: rull (ingen bytter), C Haaland | 55,65 | 62,60 | **49** |
| Alternativ: Claudes P (Isak, Mbeumo → N.Jackson, Rogers) | 55,21 | 64,31 | **49** |
| Reserve ved 1 FT: Mbeumo → Barnes | 56,50 | 63,30 | **62** |
| Simens faktiske lag (anbefalt, vise Isak) | 57,13 | 63,71 | **66** |
| **Anbefalt − referanse** | +1,48 | +1,11 | **+17** |
| **Anbefalt − P** | +1,92 | −0,60 | **+17** |

- Mot referansen: Silva 9 og Barnes 15 i elleveren mot De Cuyper 5 (69 min) og Ødegaard 2. De solgte satt på benken i rull og telte ikke:
  Mbeumo 4 (45 min), Bogle 0 (utestengt).
- Mot P: Silva 9 + Barnes 15 + Isak 2 mot De Cuyper 5 + N.Jackson 2 (73 min) + Rogers 2.
- Byttene ga altså 17 poeng mot forventet 1,1–1,5. Barnes (15, forventet 4,71 / 5,08) sto for det meste.
- Kapteinen: Haaland 8 (forventet 5,92 / 7,69). Tavernier (vise i anbefalt) 1 på 28 min, Isak (Simens vise) 2.

Spillere i anbefalt plan (faktisk (min) / forventet codex / forventet repo_hybrid):
Tzolakis 3 / 4,07 / 4,17; Gabriel 2 / 4,24 / 5,20; Van Hecke 0 (45) / 4,55 / 5,29; Silva 9 / 4,24 / 4,24; Tavernier 1 (28) / 5,30 / 5,52;
Groß 3 / 4,02 / 4,62; Rudoni 10 / 4,36 / 5,08; Barnes 15 / 4,71 / 5,08; Barry 5 (81) / 4,45 / 4,31; Isak 2 / 5,34 / 4,83;
Haaland (C) 8×2 / 5,92×2 / 7,69×2. Benk: Trafford 1, Ødegaard 2, De Cuyper 5 (69), Justin 0 (45).

## Mot de to poengsettene

- **Codex:** anbefalt 66 er 8,9 over 57,13; referansen 49 er 6,7 under 55,65; P 49 er 6,2 under 55,21.
- **Repo-hybrid:** anbefalt 66 er 2,3 over 63,71; referansen 49 er 13,6 under 62,60; P 49 er 15,3 under 64,31.
- Overskuddet kom fra Barnes 15, Rudoni 10, Silva 9 og Haaland 8 (kaptein). Under forventet: Van Hecke 0 (45 min), Tavernier 1 (28 min),
  Gabriel 2, Isak 2, Tzolakis 3, Groß 3, alle med forventet 4,0–5,5.
- Bootstrap viser et foreløpig rundesnitt på 39 (høyeste 111).

## Løpende tabell

| Runde | Handling | Anbefalt faktisk | Referanse faktisk (fast / autobytter) | Forventet gevinst (codex / repo) | Faktisk gevinst (fast / autobytter) | Lagets poeng (offisielt) |
|---|---|---|---|---|---|---|
| R8 | Szoboszlai → Tavernier, WC holdt | 61 | 51 / 53 | +1,4 / +1,7 | +10 / +8 | 61 |
| R9 | Wildcard (11 inn) | 48 | 57 / 57 | +8,0 / +7,4 | −9 / −9 | 48 |
| R10 | Rull (ingen bytter), ikke BB | 88 | 88 / 88 (= anbefalt) | 0 / 0 | 0 / 0 | 88 |
| R11 | Muharemović → Van Hecke, Bench Boost (referanse: rull med BB) | 67 | 63 / 63 | +0,9 / +1,4 | +4 / +4 | 67 |
| R12 | Dasilva, Silva → Justin, Bogle; C De Cuyper | 49 | 46 / 46 | +0,6 / +0,8 | +3 / +3 | 56 (C Haaland) |
| R13 (foreløpig) | Bogle, Mbeumo → Silva, Barnes; C Haaland | 66 | 49 / 49 | +1,5 / +1,1 | +17 / +17 | 66 (foreløpig) |
| **Sum** | | 379 | 354 / 356 | +12,4 / +12,4 | +25 / +23 | 386 |

Anbefalt mot frosset alternativ (bare runder der alternativet ikke er referansen):

| Runde | Alternativ | Alternativ faktisk | Forventet gevinst for anbefalt (codex / repo) | Faktisk gevinst |
|---|---|---|---|---|
| R10 | Ødegaard, Dasilva → Iwobi, Van Hecke | 79 | +0,1 / −0,3 i R10 (R10–R13: +1,2 / +1,6) | +9 |
| R11 | C: Dasilva, Mbeumo → Van Hecke, Le Fée (BB) | 71 | −0,5 / −0,7 i R11 (R11–R14: +2,1 / +0,5) | −4 |
| R12 | Claudes P: Ødegaard, Dasilva → Le Fée, Konsa | 46 | +0,8 / −0,2 i R12 (R12–R14: −1,5 / −5,0) | +3 |
| R13 (foreløpig) | Claudes P: Isak, Mbeumo → N.Jackson, Rogers | 49 | +1,9 / −0,6 i R13 (R13–R15: +4,6 / −2,8) | +17 |

Anbefalt plan, forventet mot faktisk (fast ellever; R11 med Bench Boost, alle 15 teller):

| Runde | Forventet codex | Forventet repo_hybrid | Faktisk | Faktisk − codex | Faktisk − repo_hybrid |
|---|---|---|---|---|---|
| R8 | 52,3 | 64,0 | 61 | +8,7 | −3,0 |
| R9 | 56,0 | 62,8 | 48 | −8,0 | −14,8 |
| R10 | 56,3 | 64,7 | 88 | +31,7 | +23,3 |
| R11 | 74,3 | 84,1 | 67 | −7,3 | −17,1 |
| R12 | 55,3 | 60,9 | 49 | −6,3 | −11,9 |
| R13 (foreløpig) | 57,1 | 63,7 | 66 | +8,9 | +2,3 |
| **Sum** | 351,3 | 400,2 | 379 | +27,7 | −21,2 |

Seks utfall beviser lite. Summen over R8–R13 ligger fortsatt mellom de to poengsettene (over codex, under repo_hybrid). Den faktiske gevinsten
mot referansen i R13 (+17) er langt større enn den forventede (+1,1–1,5) og skyldes nesten bare Barnes; spriket fra runde til runde
(−17 til +32 mot forventet) er fortsatt mye større enn forskjellen mellom planene.

## Prognoseevaluering (spillernivå)

R13 er lagt inn i `samarbeid/kalibrering/logg.csv` med `oppdater.py` (uendret skript): 276 spillere med forventet ≥ 1 i minst ett
poengsett, 31 av dem med 0 minutter, 15 i egen tropp. Kilden er den frosne `gw13/motor/spillerpoeng.csv` (gw == 13; sjekksummen er kontrollert
av skriptet), og prisene er fra `gw13/data/bootstrap.json`. **Radene bygger på foreløpige R13-poeng** (alle kamper `finished_provisional`,
bonus med); skriptet krever ikke ferdig runde, men nekter å legge inn en runde på nytt, så eventuelle rettelser etter den offisielle sjekken
kommer ikke med automatisk. R12-radene (foreløpige forrige uke) er kontrollert mot endelig `event/12/live/` og er uendret.
Oversikten står i `samarbeid/kalibrering/oversikt.md`. Første uke med motorens spillerfil som kilde (før: Codex' spillerfil).

| Utvalg | Codex skjevhet (SE) | Repo_hybrid skjevhet (SE) |
|---|---|---|
| R13 alle | +0,24 (0,16) | +0,02 (0,16) |
| R8–R13 alle | +0,31 (0,07) | +0,08 (0,07) |
| Topp ti forventet, R8–R13 | −0,15 (0,54) | −1,22 (0,54) |

**Tydelige skjevheter etter kriteriet** (> 2 SE, samme fortegn i minst fire runder, seks runder):

| Poengsett | Gruppe | Skjevhet (SE) | n | Per runde R8 / R9 / R10 / R11 / R12 / R13 | Endring fra forrige uke |
|---|---|---|---|---|---|
| codex | MID < 5,0 | +0,48 (0,23) | 138 | +0,10 / +0,50 / +0,77 / +0,53 / +1,24 / −0,13 | Fortsatt (svakere; R13 negativ) |
| codex | MID 5,0–7,4 | +0,40 (0,11) | 583 | +0,52 / +0,03 / +0,28 / +0,71 / +0,63 / +0,22 | Fortsatt |
| repo_hybrid | MID 7,5–9,9 | −1,16 (0,40) | 53 | −2,50 / −0,73 / −0,27 / −1,89 / −1,41 / −0,11 | Fortsatt (svakere) |
| repo_hybrid | Topp ti forventet | −1,22 (0,54) | 60 | −2,70 / +0,38 / −1,16 / −1,67 / −0,73 / −1,42 | **Ny** (var 1,97 SE forrige uke) |

Falt ut siden forrige uke:
- codex MID 7,5–9,9: nå −0,67 (SE 0,41), under 2 SE; R13 +0,43 (Wirtz 10, Barcola 7, Doku 6). Fem av seks runder er fortsatt negative.
- codex FWD 5,0–7,4: nå +0,54 (SE 0,28), akkurat under 2 SE (0,56); R13 −0,26 brøt fortegnet.

Forbehold som hovedagenten bør vurdere før noe brukes:
- repo_hybrid topp ti betyr at repo-settets kapteinskandidater i snitt har fått 1,2 poeng mindre enn forventet per runde (fem av seks runder
  negative). Codex-settets topp ti har ingen skjevhet (−0,15). I R13 var repo-topp ti Haaland 8 (7,69), B.Fernandes 1 (6,65), Rogers 2 (6,16),
  Palmer 2 (6,11), Tavernier 1 (5,52), Wirtz 10, Van Hecke 0, Gabriel 2, Gibbs-White 8, Rudoni 10. Gruppen overlapper med MID 7,5–9,9 og MID ≥ 10,0.
- Haaland alene (FWD ≥ 10,0): repo −2,61 (SE 1,69), codex −0,71 (SE 1,56); under 2 SE. Haaland 8 mot 7,69 i R13.
- MID 7,5–9,9 har 53 observasjoner fra omtrent ni spillere per runde; det svekkes i R13 i begge poengsett.
- 28 grupper testes (26 posisjon × prisklasse + to topp ti); med 2 SE ventes omtrent én falsk treff, men kravet om samme fortegn i fire runder demper det.

Svakere mønstre (noteres, brukes ikke): codex GKP < 5,0 +0,66 (SE 0,34, fem av seks positive, akkurat under 2 SE); repo_hybrid GKP < 5,0
+0,51 (SE 0,34); codex FWD 5,0–7,4 +0,54 (SE 0,28); codex MID 7,5–9,9 −0,67 (SE 0,41); repo_hybrid MID ≥ 10,0 −3,03 (SE 1,57, bare B.Fernandes).
