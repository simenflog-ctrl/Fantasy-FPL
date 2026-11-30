# Prognoseevaluering

Skrevet av `oppdater.py` fra `logg.csv`; ikke rediger for hånd.

Runder i loggen: R8, R9, R10, R11, R12 (5 runde(r), 1391 rader).

Skjevhet = snitt av faktisk − forventet poeng (positiv = modellen undervurderer). SE = standardfeil (sd/√n).
Tydelig skjevhet krever |skjevhet| > 2 SE, samme fortegn i minst fire runder og minst fire runder (RUTINE steg 2.4).
Svakere mønstre noteres, men brukes ikke.

## Totalt og per runde

| Utvalg | n | Codex skjevhet | Codex SE | Repo skjevhet | Repo SE |
|---|---|---|---|---|---|
| Alle | 1391 | +0,33 | 0,08 | +0,09 | 0,08 |
| R8 | 301 | +0,52 | 0,17 | +0,27 | 0,17 |
| R9 | 267 | +0,18 | 0,16 | -0,05 | 0,16 |
| R10 | 273 | +0,37 | 0,17 | +0,13 | 0,17 |
| R11 | 277 | +0,28 | 0,18 | +0,04 | 0,19 |
| R12 | 273 | +0,25 | 0,19 | +0,03 | 0,19 |

## Posisjon × prisklasse, codex

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 59 | 5 | 2,55 | 3,15 | +0,60 | 0,37 |  |
| GKP | 5,0–7,4 | 45 | 5 | 3,08 | 3,69 | +0,61 | 0,41 |  |
| DEF | < 5,0 | 319 | 5 | 2,28 | 2,42 | +0,14 | 0,15 |  |
| DEF | 5,0–7,4 | 184 | 5 | 2,72 | 2,83 | +0,11 | 0,23 |  |
| DEF | 7,5–9,9 | 5 | 5 | 4,83 | 6,60 | +1,77 | 2,95 |  |
| MID | < 5,0 | 111 | 5 | 1,80 | 2,43 | +0,63 | 0,28 | **tydelig** |
| MID | 5,0–7,4 | 488 | 5 | 2,39 | 2,83 | +0,44 | 0,13 | **tydelig** |
| MID | 7,5–9,9 | 43 | 5 | 3,63 | 2,70 | -0,93 | 0,44 | **tydelig** |
| MID | ≥ 10,0 | 5 | 5 | 4,36 | 3,60 | -0,76 | 1,71 |  |
| FWD | < 5,0 | 1 | 1 | 0,75 | 0,00 | -0,75 | – |  |
| FWD | 5,0–7,4 | 115 | 5 | 2,55 | 3,25 | +0,70 | 0,31 | **tydelig** |
| FWD | 7,5–9,9 | 11 | 5 | 4,08 | 4,36 | +0,28 | 1,24 |  |
| FWD | ≥ 10,0 | 5 | 5 | 5,87 | 4,60 | -1,27 | 1,79 |  |

## Posisjon × prisklasse, repo_hybrid

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 59 | 5 | 2,69 | 3,15 | +0,46 | 0,38 |  |
| GKP | 5,0–7,4 | 45 | 5 | 3,26 | 3,69 | +0,43 | 0,42 |  |
| DEF | < 5,0 | 319 | 5 | 2,49 | 2,42 | -0,07 | 0,15 |  |
| DEF | 5,0–7,4 | 184 | 5 | 2,96 | 2,83 | -0,13 | 0,23 |  |
| DEF | 7,5–9,9 | 5 | 5 | 5,90 | 6,60 | +0,70 | 2,93 |  |
| MID | < 5,0 | 111 | 5 | 2,02 | 2,43 | +0,42 | 0,28 |  |
| MID | 5,0–7,4 | 488 | 5 | 2,62 | 2,83 | +0,20 | 0,13 |  |
| MID | 7,5–9,9 | 43 | 5 | 4,10 | 2,70 | -1,40 | 0,43 | **tydelig** |
| MID | ≥ 10,0 | 5 | 5 | 6,11 | 3,60 | -2,51 | 1,82 |  |
| FWD | < 5,0 | 1 | 1 | 1,09 | 0,00 | -1,09 | – |  |
| FWD | 5,0–7,4 | 115 | 5 | 2,74 | 3,25 | +0,52 | 0,31 |  |
| FWD | 7,5–9,9 | 11 | 5 | 3,92 | 4,36 | +0,44 | 1,29 |  |
| FWD | ≥ 10,0 | 5 | 5 | 7,80 | 4,60 | -3,20 | 1,94 |  |

## Topp ti forventet per runde (kapteinskandidatene)

Topp ti velges separat for hvert poengsett.

| Poengsett | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|
| codex | 50 | 5 | 4,75 | 4,68 | -0,07 | 0,58 |  |
| repo_hybrid | 50 | 5 | 5,68 | 4,50 | -1,18 | 0,60 |  |

### Topp ti codex, siste runde (R12)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| De Cuyper | DEF | 5,5 | 4,93 | 2 | 90 |
| Haaland | FWD | 15,8 | 4,92 | 9 | 90 |
| B.Fernandes | MID | 11,6 | 4,76 | 4 | 90 |
| Isak | FWD | 9,4 | 4,70 | 2 | 90 |
| Barry | FWD | 5,7 | 4,65 | 2 | 90 |
| Groß | MID | 6,3 | 4,62 | 2 | 90 |
| Gabriel | DEF | 8,1 | 4,62 | 1 | 90 |
| Muharemović | DEF | 5,1 | 4,61 | 8 | 90 |
| Justin | DEF | 4,5 | 4,51 | 6 | 90 |
| Tavernier | MID | 6,8 | 4,51 | 10 | 90 |

### Topp ti repo_hybrid, siste runde (R12)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| B.Fernandes | MID | 11,6 | 6,95 | 4 | 90 |
| Haaland | FWD | 15,8 | 5,94 | 9 | 90 |
| De Cuyper | DEF | 5,5 | 5,78 | 2 | 90 |
| Groß | MID | 6,3 | 5,61 | 2 | 90 |
| Gibbs-White | MID | 7,8 | 5,29 | 13 | 90 |
| Gabriel | DEF | 8,1 | 5,26 | 1 | 90 |
| Muharemović | DEF | 5,1 | 5,21 | 8 | 90 |
| E.Le Fée | MID | 5,7 | 5,20 | 1 | 68 |
| Dewsbury-Hall | MID | 6,7 | 5,13 | 6 | 88 |
| N.Jackson | FWD | 7,3 | 4,95 | 2 | 82 |

## Konklusjon

Tydelige skjevheter:

- codex: MID < 5,0: +0,63 (SE 0,28, 5 runder)
- codex: MID 5,0–7,4: +0,44 (SE 0,13, 5 runder)
- codex: MID 7,5–9,9: -0,93 (SE 0,44, 5 runder)
- codex: FWD 5,0–7,4: +0,70 (SE 0,31, 5 runder)
- repo_hybrid: MID 7,5–9,9: -1,40 (SE 0,43, 5 runder)
