# Prognoseevaluering

Skrevet av `oppdater.py` fra `logg.csv`; ikke rediger for hånd.

Runder i loggen: R8, R9, R10, R11, R12, R13, R14, R15, R16 (9 runde(r), 2531 rader).

Skjevhet = snitt av faktisk − forventet poeng (positiv = modellen undervurderer). SE = standardfeil (sd/√n).
Tydelig skjevhet krever |skjevhet| > 2 SE, samme fortegn i minst fire runder og minst fire runder (RUTINE steg 2.4).
Svakere mønstre noteres, men brukes ikke.

## Totalt og per runde

| Utvalg | n | Codex skjevhet | Codex SE | Repo skjevhet | Repo SE |
|---|---|---|---|---|---|
| Alle | 2531 | +0,31 | 0,06 | +0,08 | 0,06 |
| R8 | 301 | +0,52 | 0,17 | +0,27 | 0,17 |
| R9 | 267 | +0,18 | 0,16 | -0,05 | 0,16 |
| R10 | 273 | +0,37 | 0,17 | +0,13 | 0,17 |
| R11 | 277 | +0,28 | 0,18 | +0,04 | 0,19 |
| R12 | 273 | +0,25 | 0,19 | +0,03 | 0,19 |
| R13 | 276 | +0,24 | 0,16 | +0,02 | 0,16 |
| R14 | 286 | +0,27 | 0,18 | +0,05 | 0,18 |
| R15 | 287 | +0,37 | 0,19 | +0,16 | 0,19 |
| R16 | 291 | +0,27 | 0,17 | +0,06 | 0,17 |

## Posisjon × prisklasse, codex

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 105 | 9 | 2,68 | 3,14 | +0,47 | 0,28 |  |
| GKP | 5,0–7,4 | 79 | 9 | 3,14 | 3,54 | +0,41 | 0,32 |  |
| DEF | < 5,0 | 585 | 9 | 2,27 | 2,50 | +0,23 | 0,11 | **tydelig** |
| DEF | 5,0–7,4 | 321 | 9 | 2,76 | 2,93 | +0,17 | 0,17 |  |
| DEF | 7,5–9,9 | 9 | 9 | 4,67 | 5,56 | +0,89 | 1,78 |  |
| MID | < 5,0 | 229 | 9 | 1,83 | 2,26 | +0,43 | 0,17 | **tydelig** |
| MID | 5,0–7,4 | 871 | 9 | 2,43 | 2,80 | +0,37 | 0,10 | **tydelig** |
| MID | 7,5–9,9 | 81 | 9 | 3,56 | 3,05 | -0,51 | 0,34 |  |
| MID | ≥ 10,0 | 9 | 9 | 4,49 | 5,89 | +1,39 | 2,05 |  |
| FWD | < 5,0 | 1 | 1 | 0,75 | 0,00 | -0,75 | – |  |
| FWD | 5,0–7,4 | 214 | 9 | 2,58 | 3,08 | +0,50 | 0,24 | **tydelig** |
| FWD | 7,5–9,9 | 18 | 9 | 3,99 | 4,00 | +0,01 | 0,91 |  |
| FWD | ≥ 10,0 | 9 | 9 | 5,95 | 6,22 | +0,27 | 1,29 |  |

## Posisjon × prisklasse, repo_hybrid

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 105 | 9 | 2,84 | 3,14 | +0,30 | 0,28 |  |
| GKP | 5,0–7,4 | 79 | 9 | 3,36 | 3,54 | +0,18 | 0,33 |  |
| DEF | < 5,0 | 585 | 9 | 2,48 | 2,50 | +0,02 | 0,11 |  |
| DEF | 5,0–7,4 | 321 | 9 | 3,01 | 2,93 | -0,08 | 0,17 |  |
| DEF | 7,5–9,9 | 9 | 9 | 5,67 | 5,56 | -0,11 | 1,76 |  |
| MID | < 5,0 | 229 | 9 | 2,03 | 2,26 | +0,23 | 0,16 |  |
| MID | 5,0–7,4 | 871 | 9 | 2,65 | 2,80 | +0,16 | 0,10 |  |
| MID | 7,5–9,9 | 81 | 9 | 4,01 | 3,05 | -0,96 | 0,34 | **tydelig** |
| MID | ≥ 10,0 | 9 | 9 | 6,38 | 5,89 | -0,49 | 2,09 |  |
| FWD | < 5,0 | 1 | 1 | 1,09 | 0,00 | -1,09 | – |  |
| FWD | 5,0–7,4 | 214 | 9 | 2,70 | 3,08 | +0,38 | 0,24 |  |
| FWD | 7,5–9,9 | 18 | 9 | 3,82 | 4,00 | +0,18 | 0,92 |  |
| FWD | ≥ 10,0 | 9 | 9 | 7,81 | 6,22 | -1,59 | 1,37 |  |

## Topp ti forventet per runde (kapteinskandidatene)

Topp ti velges separat for hvert poengsett.

| Poengsett | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|
| codex | 90 | 9 | 4,84 | 4,79 | -0,05 | 0,44 |  |
| repo_hybrid | 90 | 9 | 5,74 | 5,04 | -0,70 | 0,46 |  |

### Topp ti codex, siste runde (R16)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| Haaland | FWD | 15,8 | 6,33 | 13 | 90 |
| De Cuyper | DEF | 5,7 | 5,48 | 14 | 86 |
| Groß | MID | 6,4 | 5,28 | 8 | 90 |
| Tavernier | MID | 6,9 | 5,14 | 3 | 80 |
| Silva | DEF | 5,2 | 5,06 | 10 | 90 |
| Gibbs-White | MID | 8,0 | 5,00 | 2 | 90 |
| Ødegaard | MID | 6,7 | 4,89 | 2 | 82 |
| Hill | DEF | 5,9 | 4,86 | 5 | 90 |
| Gabriel | DEF | 8,3 | 4,71 | 3 | 90 |
| Isak | FWD | 9,3 | 4,58 | 2 | 76 |

### Topp ti repo_hybrid, siste runde (R16)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| Haaland | FWD | 15,8 | 8,04 | 13 | 90 |
| Groß | MID | 6,4 | 6,35 | 8 | 90 |
| De Cuyper | DEF | 5,7 | 6,17 | 14 | 86 |
| Gibbs-White | MID | 8,0 | 6,14 | 2 | 90 |
| Ødegaard | MID | 6,7 | 5,62 | 2 | 82 |
| Tavernier | MID | 6,9 | 5,58 | 3 | 80 |
| Gabriel | DEF | 8,3 | 5,52 | 3 | 90 |
| Wirtz | MID | 8,1 | 5,37 | 6 | 90 |
| Silva | DEF | 5,2 | 5,24 | 10 | 90 |
| B.Fernandes | MID | 11,7 | 5,22 | 15 | 90 |

## Konklusjon

Tydelige skjevheter:

- codex: DEF < 5,0: +0,23 (SE 0,11, 9 runder)
- codex: MID < 5,0: +0,43 (SE 0,17, 9 runder)
- codex: MID 5,0–7,4: +0,37 (SE 0,10, 9 runder)
- codex: FWD 5,0–7,4: +0,50 (SE 0,24, 9 runder)
- repo_hybrid: MID 7,5–9,9: -0,96 (SE 0,34, 9 runder)
