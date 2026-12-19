# Prognoseevaluering

Skrevet av `oppdater.py` fra `logg.csv`; ikke rediger for hånd.

Runder i loggen: R8, R9, R10, R11, R12, R13, R14, R15 (8 runde(r), 2240 rader).

Skjevhet = snitt av faktisk − forventet poeng (positiv = modellen undervurderer). SE = standardfeil (sd/√n).
Tydelig skjevhet krever |skjevhet| > 2 SE, samme fortegn i minst fire runder og minst fire runder (RUTINE steg 2.4).
Svakere mønstre noteres, men brukes ikke.

## Totalt og per runde

| Utvalg | n | Codex skjevhet | Codex SE | Repo skjevhet | Repo SE |
|---|---|---|---|---|---|
| Alle | 2240 | +0,31 | 0,06 | +0,08 | 0,06 |
| R8 | 301 | +0,52 | 0,17 | +0,27 | 0,17 |
| R9 | 267 | +0,18 | 0,16 | -0,05 | 0,16 |
| R10 | 273 | +0,37 | 0,17 | +0,13 | 0,17 |
| R11 | 277 | +0,28 | 0,18 | +0,04 | 0,19 |
| R12 | 273 | +0,25 | 0,19 | +0,03 | 0,19 |
| R13 | 276 | +0,24 | 0,16 | +0,02 | 0,16 |
| R14 | 286 | +0,27 | 0,18 | +0,05 | 0,18 |
| R15 | 287 | +0,37 | 0,19 | +0,16 | 0,19 |

## Posisjon × prisklasse, codex

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 93 | 8 | 2,66 | 3,22 | +0,56 | 0,30 |  |
| GKP | 5,0–7,4 | 71 | 8 | 3,12 | 3,66 | +0,54 | 0,33 |  |
| DEF | < 5,0 | 518 | 8 | 2,28 | 2,52 | +0,24 | 0,12 |  |
| DEF | 5,0–7,4 | 288 | 8 | 2,74 | 2,84 | +0,10 | 0,18 |  |
| DEF | 7,5–9,9 | 8 | 8 | 4,66 | 5,88 | +1,21 | 1,98 |  |
| MID | < 5,0 | 199 | 8 | 1,83 | 2,30 | +0,47 | 0,18 | **tydelig** |
| MID | 5,0–7,4 | 772 | 8 | 2,43 | 2,78 | +0,36 | 0,10 | **tydelig** |
| MID | 7,5–9,9 | 72 | 8 | 3,59 | 3,11 | -0,48 | 0,37 |  |
| MID | ≥ 10,0 | 8 | 8 | 4,55 | 4,75 | +0,20 | 1,89 |  |
| FWD | < 5,0 | 1 | 1 | 0,75 | 0,00 | -0,75 | – |  |
| FWD | 5,0–7,4 | 186 | 8 | 2,59 | 3,21 | +0,62 | 0,27 | **tydelig** |
| FWD | 7,5–9,9 | 16 | 8 | 4,02 | 4,06 | +0,04 | 1,01 |  |
| FWD | ≥ 10,0 | 8 | 8 | 5,91 | 5,38 | -0,53 | 1,15 |  |

## Posisjon × prisklasse, repo_hybrid

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 93 | 8 | 2,82 | 3,22 | +0,40 | 0,31 |  |
| GKP | 5,0–7,4 | 71 | 8 | 3,34 | 3,66 | +0,33 | 0,33 |  |
| DEF | < 5,0 | 518 | 8 | 2,49 | 2,52 | +0,02 | 0,12 |  |
| DEF | 5,0–7,4 | 288 | 8 | 2,98 | 2,84 | -0,14 | 0,18 |  |
| DEF | 7,5–9,9 | 8 | 8 | 5,69 | 5,88 | +0,19 | 1,97 |  |
| MID | < 5,0 | 199 | 8 | 2,03 | 2,30 | +0,27 | 0,18 |  |
| MID | 5,0–7,4 | 772 | 8 | 2,64 | 2,78 | +0,14 | 0,10 |  |
| MID | 7,5–9,9 | 72 | 8 | 4,04 | 3,11 | -0,93 | 0,37 | **tydelig** |
| MID | ≥ 10,0 | 8 | 8 | 6,52 | 4,75 | -1,77 | 1,87 |  |
| FWD | < 5,0 | 1 | 1 | 1,09 | 0,00 | -1,09 | – |  |
| FWD | 5,0–7,4 | 186 | 8 | 2,73 | 3,21 | +0,48 | 0,26 |  |
| FWD | 7,5–9,9 | 16 | 8 | 3,83 | 4,06 | +0,23 | 1,02 |  |
| FWD | ≥ 10,0 | 8 | 8 | 7,78 | 5,38 | -2,41 | 1,25 |  |

## Topp ti forventet per runde (kapteinskandidatene)

Topp ti velges separat for hvert poengsett.

| Poengsett | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|
| codex | 80 | 8 | 4,80 | 4,61 | -0,19 | 0,47 |  |
| repo_hybrid | 80 | 8 | 5,72 | 4,72 | -1,00 | 0,47 | **tydelig** |

### Topp ti codex, siste runde (R15)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| Haaland | FWD | 15,8 | 6,31 | 6 | 90 |
| B.Fernandes | MID | 11,6 | 5,08 | 3 | 90 |
| De Cuyper | DEF | 5,7 | 4,91 | 2 | 90 |
| Isak | FWD | 9,4 | 4,70 | 2 | 79 |
| Barnes | MID | 6,4 | 4,69 | 3 | 75 |
| Groß | MID | 6,4 | 4,66 | 10 | 90 |
| Gibbs-White | MID | 8,0 | 4,60 | 2 | 90 |
| Gabriel | DEF | 8,2 | 4,54 | 2 | 90 |
| Rudoni | MID | 5,1 | 4,52 | 2 | 90 |
| Mbeumo | MID | 7,7 | 4,52 | 6 | 90 |

### Topp ti repo_hybrid, siste runde (R15)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| Haaland | FWD | 15,8 | 8,08 | 6 | 90 |
| B.Fernandes | MID | 11,6 | 7,48 | 3 | 90 |
| Gibbs-White | MID | 8,0 | 5,92 | 2 | 90 |
| De Cuyper | DEF | 5,7 | 5,45 | 2 | 90 |
| Gabriel | DEF | 8,2 | 5,43 | 2 | 90 |
| Groß | MID | 6,4 | 5,42 | 10 | 90 |
| Barnes | MID | 6,4 | 5,24 | 3 | 75 |
| Rudoni | MID | 5,1 | 5,20 | 2 | 90 |
| Wirtz | MID | 8,0 | 4,91 | 3 | 90 |
| Tzolakis | GKP | 4,7 | 4,79 | 10 | 90 |

## Konklusjon

Tydelige skjevheter:

- codex: MID < 5,0: +0,47 (SE 0,18, 8 runder)
- codex: MID 5,0–7,4: +0,36 (SE 0,10, 8 runder)
- codex: FWD 5,0–7,4: +0,62 (SE 0,27, 8 runder)
- repo_hybrid: MID 7,5–9,9: -0,93 (SE 0,37, 8 runder)
- repo_hybrid: topp ti: -1,00 (SE 0,47, 8 runder)
