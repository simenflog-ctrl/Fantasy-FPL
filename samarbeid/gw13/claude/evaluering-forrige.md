# Evaluering av prognosen for runde 12 (FORELØPIG)

Skrevet 2026-11-30 av agenten `fpl-datagrunnlag`. Faktiske poeng kommer fra `data/live_gw12.json` (hentet 2026-11-30 07:42 UTC),
og lagets resultat fra `data/picks_gw12.json` og `data/entry.json`. Prognosen er `gw12/prognose/prognose_R12.json`
(frosset 2026-11-26 08:48 UTC, committet 09:10 UTC, fristen var 27. nov 18:30 UTC).

**FORELØPIG:** R12 har `finished` = false og `data_checked` = false i `bootstrap.json`. Alle ti kampene er ferdigspilt
(`finished_provisional` = true), og bonus står i `live_gw12.json` for alle ti. Tallene under kan endres litt ved den offisielle sjekken.

## Sjekksum

`shasum -a 256 -c prognose/SHA256SUMS` i `samarbeid/gw12`: alle fire OK (`prognose/prognose_R12.json`, `codex/spillerpoeng.csv`,
`data/bootstrap.json`, `data/fixtures.json`). Eneste usporede innhold i gw12 er `codex/checkpoints/`, som ikke inngår i prognosen.
De forventede summene i prognosen (55,33 / 60,89 for anbefalt, 54,75 / 60,14 for rull) gjenskapes eksakt fra `codex/spillerpoeng.csv`.

## Hva Simen faktisk gjorde

- **Som anbefalt:** Dasilva → Justin og Silva → Bogle (2 gratisbytter, 0 i trekk, bank 0,1), gjort 27. nov 07:46 UTC. Samme ellever og
  samme benk i samme rekkefølge.
- **Avvik:** kaptein **Haaland** og visekaptein **Isak**, i stedet for De Cuyper og Haaland.
- Avviket ga **+7 poeng**: Haaland 9 mot De Cuyper 2. Prognosen hadde dem nesten likt (De Cuyper 4,93 / 5,78, Haaland 4,92 / 5,94;
  i blandingen under 0,2 fra hverandre). Simens plan var forventet 55,32 / 61,05, altså like god som den anbefalte innenfor støyen.
- Resultat: **56 poeng** (foreløpig; `entry.json`), rundens rank 1 732 295, ingen autobytter. Totalt 764, rank 351 635 (fra 403 909).
  `entry_history.json` viser fortsatt 19 poeng for R12 (utdatert, se `grunnlag.md` under avvik).

## Anbefalt mot referanse og alternativ (faktiske poeng)

Alle i de tre elleverne spilte, så autobytter spiller ingen rolle; «fast» og «med autobytter» er like.

| Plan | Forventet codex | Forventet repo_hybrid | Faktisk |
|---|---|---|---|
| **Anbefalt:** Dasilva, Silva → Justin, Bogle; C De Cuyper | 55,33 | 60,89 | **49** |
| Referanse: rull (ingen bytter), C De Cuyper | 54,75 | 60,14 | **46** |
| Alternativ: Claudes P (Ødegaard, Dasilva → Le Fée, Konsa), C De Cuyper | 54,55 | 61,07 | **46** |
| Simens faktiske lag (anbefalt med C Haaland) | 55,32 | 61,05 | **56** |
| **Anbefalt − referanse** | +0,58 | +0,75 | **+3** |
| **Anbefalt − P** | +0,78 | −0,18 | **+3** |

- Mot referansen: Bogle 5 og Justin 6 i elleveren mot Van Hecke 7 og Ødegaard 1 (57 min). De solgte satt på benken i rull og telte ikke:
  Silva 4, Dasilva 0 (90 min, selv om han ble solgt som skadet).
- Mot P: Bogle 5 + Justin 6 mot Van Hecke 7 + Le Fée 1 (68 min); Ødegaard 1 telte ikke i noen av dem (benk i anbefalt, solgt i P).
- Med Haaland som kaptein i alle tre blir tallene 56 / 53 / 53; forskjellene mellom planene er de samme.
- Prognosen så R12-gevinsten mot rull som liten (+0,6 / +0,8) og hovedgevinsten senere i perioden. Over R12–R14 med fast ellever var
  anbefalt forventet −1,5 / −2,9 mot rull (`prognose_R12.json`); gevinsten i beslutningen kom fra modellens senere bytter.

Spillere i anbefalt plan (faktisk (min) / forventet codex / forventet repo_hybrid):
Trafford 7 / 4,47 / 4,74; Gabriel 1 / 4,61 / 5,26; De Cuyper (C) 2×2 / 4,93×2 / 5,78×2; Bogle 5 / 4,28 / 4,63; Justin 6 / 4,51 / 4,91;
Tavernier 10 / 4,51 / 4,84; Groß 2 / 4,62 / 5,61; Mbeumo 1 (45) / 4,19 / 4,60; Barry 2 / 4,65 / 4,85; Isak 2 / 4,70 / 3,93;
Haaland 9 / 4,92 / 5,94. Benk: Tzolakis 1, Ødegaard 1 (57), Van Hecke 7, Rudoni 2 (62).

**Etterspill som hører til R13-vurderingen:** Bogle fikk sitt femte gule kort i R12 og er utestengt i R13 (status `s`). Han hadde fire gule
før R12. Om prognosen tok høyde for dette, er ikke undersøkt her.

## Mot de to poengsettene

- **Codex:** anbefalt 49 er 6,3 under 55,33; referansen 46 er 8,8 under 54,75; P 46 er 8,6 under 54,55; Simens 56 er 0,7 over 55,32.
- **Repo-hybrid:** anbefalt 49 er 11,9 under 60,89; referansen 46 er 14,1 under 60,14; P 46 er 15,1 under 61,07; Simens 56 er 5,1 under 61,05.
- Underskuddet kom fra Gabriel 1, De Cuyper 2 (kaptein), Groß 2, Barry 2, Isak 2 og Mbeumo 1 (45 min), alle med forventet 4,2–5,8.
  Tavernier 10, Trafford 7, Justin 6 og Haaland 9 lå over.
- Bootstrap viser et rundesnitt på 11, men det tallet ser ut til å være en mellomstand og er ikke brukt.

## Løpende tabell

| Runde | Handling | Anbefalt faktisk | Referanse faktisk (fast / autobytter) | Forventet gevinst (codex / repo) | Faktisk gevinst (fast / autobytter) | Lagets poeng (offisielt) |
|---|---|---|---|---|---|---|
| R8 | Szoboszlai → Tavernier, WC holdt | 61 | 51 / 53 | +1,4 / +1,7 | +10 / +8 | 61 |
| R9 | Wildcard (11 inn) | 48 | 57 / 57 | +8,0 / +7,4 | −9 / −9 | 48 |
| R10 | Rull (ingen bytter), ikke BB | 88 | 88 / 88 (= anbefalt) | 0 / 0 | 0 / 0 | 88 |
| R11 | Muharemović → Van Hecke, Bench Boost (referanse: rull med BB) | 67 | 63 / 63 | +0,9 / +1,4 | +4 / +4 | 67 |
| R12 (foreløpig) | Dasilva, Silva → Justin, Bogle; C De Cuyper | 49 | 46 / 46 | +0,6 / +0,8 | +3 / +3 | 56 (C Haaland) |
| **Sum** | | 313 | 305 / 307 | +10,9 / +11,3 | +8 / +6 | 320 |

Anbefalt mot frosset alternativ (bare runder der alternativet ikke er referansen):

| Runde | Alternativ | Alternativ faktisk | Forventet gevinst for anbefalt (codex / repo) | Faktisk gevinst |
|---|---|---|---|---|
| R10 | Ødegaard, Dasilva → Iwobi, Van Hecke | 79 | +0,1 / −0,3 i R10 (R10–R13: +1,2 / +1,6) | +9 |
| R11 | C: Dasilva, Mbeumo → Van Hecke, Le Fée (BB) | 71 | −0,5 / −0,7 i R11 (R11–R14: +2,1 / +0,5) | −4 |
| R12 (foreløpig) | Claudes P: Ødegaard, Dasilva → Le Fée, Konsa | 46 | +0,8 / −0,2 i R12 (R12–R14: −1,5 / −5,0) | +3 |

Anbefalt plan, forventet mot faktisk (fast ellever; R11 med Bench Boost, alle 15 teller):

| Runde | Forventet codex | Forventet repo_hybrid | Faktisk | Faktisk − codex | Faktisk − repo_hybrid |
|---|---|---|---|---|---|
| R8 | 52,3 | 64,0 | 61 | +8,7 | −3,0 |
| R9 | 56,0 | 62,8 | 48 | −8,0 | −14,8 |
| R10 | 56,3 | 64,7 | 88 | +31,7 | +23,3 |
| R11 | 74,3 | 84,1 | 67 | −7,3 | −17,1 |
| R12 (foreløpig) | 55,3 | 60,9 | 49 | −6,3 | −11,9 |
| **Sum** | 294,2 | 336,5 | 313 | +18,8 | −23,5 |

Fem utfall beviser lite. Summen over R8–R12 ligger fortsatt mellom de to poengsettene (over codex, under repo_hybrid). Spriket fra runde
til runde (−17 til +32) er mye større enn forskjellen mellom poengsettene og mellom planene. Kapteinsavviket i R12 (+7) var større enn
hele den forventede gevinsten av anbefalingene over fem runder.

## Prognoseevaluering (spillernivå)

R12 er lagt inn i `samarbeid/kalibrering/logg.csv` med `oppdater.py` (uendret skript): 273 spillere med forventet ≥ 1 i minst ett
poengsett, 31 av dem med 0 minutter. Kilden er den frosne `gw12/codex/spillerpoeng.csv` (gw == 12; sjekksummen er kontrollert av
skriptet), og prisene er fra `gw12/data/bootstrap.json`. **Radene bygger på foreløpige R12-poeng** (alle kamper `finished_provisional`,
bonus med); skriptet nekter å legge inn runden på nytt, så eventuelle rettelser etter den offisielle sjekken kommer ikke med automatisk.
Oversikten står i `samarbeid/kalibrering/oversikt.md`.

| Utvalg | Codex skjevhet (SE) | Repo_hybrid skjevhet (SE) |
|---|---|---|
| R12 alle | +0,25 (0,19) | +0,03 (0,19) |
| R8–R12 alle | +0,33 (0,08) | +0,09 (0,08) |
| Topp ti forventet, R8–R12 | −0,07 (0,58) | −1,18 (0,60) |

**Tydelige skjevheter etter kriteriet** (> 2 SE, samme fortegn i minst fire runder, fem runder):

| Poengsett | Gruppe | Skjevhet (SE) | n | Per runde R8 / R9 / R10 / R11 / R12 | Endring fra forrige uke |
|---|---|---|---|---|---|
| codex | MID < 5,0 | +0,63 (0,28) | 111 | +0,10 / +0,50 / +0,77 / +0,53 / +1,24 | Ny |
| codex | MID 5,0–7,4 | +0,44 (0,13) | 488 | +0,52 / +0,03 / +0,28 / +0,71 / +0,63 | Fortsatt |
| codex | MID 7,5–9,9 | −0,93 (0,44) | 43 | −2,07 / −0,31 / +0,21 / −1,30 / −0,99 | Ny (fire av fem med samme fortegn) |
| codex | FWD 5,0–7,4 | +0,70 (0,31) | 115 | +0,47 / +0,54 / +1,19 / +0,90 / +0,52 | Fortsatt |
| repo_hybrid | MID 7,5–9,9 | −1,40 (0,43) | 43 | −2,50 / −0,73 / −0,27 / −1,89 / −1,41 | Fortsatt |

Falt ut siden forrige uke:
- codex GKP < 5,0: nå +0,60 (SE 0,37), under 2 SE; R12 −0,84 brøt fortegnet.
- repo_hybrid FWD ≥ 10,0 (bare Haaland): nå −3,20 (SE 1,94), under 2 SE; Haaland fikk 9 mot forventet 5,94 i R12 (+3,06).
  Codex samme gruppe: −1,27 (SE 1,79). Kapteinsforbeholdet fra gw12 (repo overvurderer Haaland) har dermed svakere støtte nå.

Forbehold som hovedagenten bør vurdere før noe brukes:
- MID 7,5–9,9 har 43 observasjoner fra omtrent ni spillere per runde (R12: Rice, Rogers, Palmer, Cherki, Doku, Mbeumo, Cunha, Gibbs-White,
  Barcola); to av dem hadde 0 minutter i R12. Begge poengsett overvurderer gruppen; Mbeumo i egen tropp hører til her.
- Codex undervurderer billige og mellomdyre midtbanespillere og spisser, i tråd med codex-totalen (+0,33, SE 0,08, positiv i alle fem
  rundene). Repo_hybrid har ingen av disse.
- 26 grupper testes; med 2 SE ventes omtrent én falsk treff, men kravet om samme fortegn i fire runder demper det.

Svakere mønstre (noteres, brukes ikke): topp ti repo_hybrid −1,18 (SE 0,60, per runde −2,70 / +0,38 / −1,16 / −1,67 / −0,73; fire av fem negative, men akkurat under 2 SE
); codex GKP 5,0–7,4 +0,61 (SE 0,41); repo_hybrid GKP < 5,0 +0,46 (SE 0,38); repo_hybrid MID < 5,0 +0,42 (SE 0,28).
