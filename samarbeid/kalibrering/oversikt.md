# Prognoseevaluering

Skrevet av `oppdater.py` fra `logg.csv`; ikke rediger for hånd.

Runder i loggen: R8, R9, R10, R11, R12, R13 (6 runde(r), 1667 rader).

Skjevhet = snitt av faktisk − forventet poeng (positiv = modellen undervurderer). SE = standardfeil (sd/√n).
Tydelig skjevhet krever |skjevhet| > 2 SE, samme fortegn i minst fire runder og minst fire runder (RUTINE steg 2.4).
Svakere mønstre noteres, men brukes ikke.

## Totalt og per runde

| Utvalg | n | Codex skjevhet | Codex SE | Repo skjevhet | Repo SE |
|---|---|---|---|---|---|
| Alle | 1667 | +0,31 | 0,07 | +0,08 | 0,07 |
| R8 | 301 | +0,52 | 0,17 | +0,27 | 0,17 |
| R9 | 267 | +0,18 | 0,16 | -0,05 | 0,16 |
| R10 | 273 | +0,37 | 0,17 | +0,13 | 0,17 |
| R11 | 277 | +0,28 | 0,18 | +0,04 | 0,19 |
| R12 | 273 | +0,25 | 0,19 | +0,03 | 0,19 |
| R13 | 276 | +0,24 | 0,16 | +0,02 | 0,16 |

## Posisjon × prisklasse, codex

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 70 | 6 | 2,58 | 3,24 | +0,66 | 0,34 |  |
| GKP | 5,0–7,4 | 54 | 6 | 3,10 | 3,48 | +0,38 | 0,36 |  |
| DEF | < 5,0 | 382 | 6 | 2,28 | 2,49 | +0,21 | 0,14 |  |
| DEF | 5,0–7,4 | 218 | 6 | 2,73 | 2,91 | +0,18 | 0,21 |  |
| DEF | 7,5–9,9 | 6 | 6 | 4,73 | 5,83 | +1,10 | 2,50 |  |
| MID | < 5,0 | 138 | 6 | 1,81 | 2,29 | +0,48 | 0,23 | **tydelig** |
| MID | 5,0–7,4 | 583 | 6 | 2,40 | 2,80 | +0,40 | 0,11 | **tydelig** |
| MID | 7,5–9,9 | 53 | 6 | 3,64 | 2,96 | -0,67 | 0,41 |  |
| MID | ≥ 10,0 | 6 | 6 | 4,39 | 3,17 | -1,23 | 1,47 |  |
| FWD | < 5,0 | 1 | 1 | 0,75 | 0,00 | -0,75 | – |  |
| FWD | 5,0–7,4 | 138 | 6 | 2,58 | 3,12 | +0,54 | 0,28 |  |
| FWD | 7,5–9,9 | 12 | 6 | 4,19 | 4,17 | -0,02 | 1,17 |  |
| FWD | ≥ 10,0 | 6 | 6 | 5,88 | 5,17 | -0,71 | 1,56 |  |

## Posisjon × prisklasse, repo_hybrid

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 70 | 6 | 2,73 | 3,24 | +0,51 | 0,34 |  |
| GKP | 5,0–7,4 | 54 | 6 | 3,28 | 3,48 | +0,20 | 0,37 |  |
| DEF | < 5,0 | 382 | 6 | 2,49 | 2,49 | +0,00 | 0,14 |  |
| DEF | 5,0–7,4 | 218 | 6 | 2,97 | 2,91 | -0,07 | 0,21 |  |
| DEF | 7,5–9,9 | 6 | 6 | 5,78 | 5,83 | +0,05 | 2,48 |  |
| MID | < 5,0 | 138 | 6 | 2,02 | 2,29 | +0,27 | 0,23 |  |
| MID | 5,0–7,4 | 583 | 6 | 2,63 | 2,80 | +0,17 | 0,11 |  |
| MID | 7,5–9,9 | 53 | 6 | 4,12 | 2,96 | -1,16 | 0,40 | **tydelig** |
| MID | ≥ 10,0 | 6 | 6 | 6,20 | 3,17 | -3,03 | 1,57 |  |
| FWD | < 5,0 | 1 | 1 | 1,09 | 0,00 | -1,09 | – |  |
| FWD | 5,0–7,4 | 138 | 6 | 2,75 | 3,12 | +0,37 | 0,28 |  |
| FWD | 7,5–9,9 | 12 | 6 | 4,00 | 4,17 | +0,17 | 1,21 |  |
| FWD | ≥ 10,0 | 6 | 6 | 7,78 | 5,17 | -2,61 | 1,69 |  |

## Topp ti forventet per runde (kapteinskandidatene)

Topp ti velges separat for hvert poengsett.

| Poengsett | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|
| codex | 60 | 6 | 4,77 | 4,62 | -0,15 | 0,54 |  |
| repo_hybrid | 60 | 6 | 5,70 | 4,48 | -1,22 | 0,54 | **tydelig** |

### Topp ti codex, siste runde (R13)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| Haaland | FWD | 15,7 | 5,92 | 8 | 90 |
| Isak | FWD | 9,4 | 5,34 | 2 | 90 |
| Tavernier | MID | 6,8 | 5,30 | 1 | 28 |
| Palmer | MID | 9,7 | 4,71 | 2 | 90 |
| Barnes | MID | 6,0 | 4,71 | 15 | 90 |
| Van Hecke | DEF | 5,3 | 4,55 | 0 | 45 |
| B.Fernandes | MID | 11,6 | 4,54 | 1 | 90 |
| Rogers | MID | 8,3 | 4,54 | 2 | 90 |
| Wirtz | MID | 7,6 | 4,53 | 10 | 90 |
| Evanilson | FWD | 6,7 | 4,50 | 2 | 78 |

### Topp ti repo_hybrid, siste runde (R13)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| Haaland | FWD | 15,7 | 7,69 | 8 | 90 |
| B.Fernandes | MID | 11,6 | 6,65 | 1 | 90 |
| Rogers | MID | 8,3 | 6,16 | 2 | 90 |
| Palmer | MID | 9,7 | 6,11 | 2 | 90 |
| Tavernier | MID | 6,8 | 5,52 | 1 | 28 |
| Wirtz | MID | 7,6 | 5,33 | 10 | 90 |
| Van Hecke | DEF | 5,3 | 5,29 | 0 | 45 |
| Gabriel | DEF | 8,1 | 5,20 | 2 | 90 |
| Gibbs-White | MID | 7,8 | 5,13 | 8 | 90 |
| Rudoni | MID | 5,0 | 5,08 | 10 | 90 |

## Konklusjon

Tydelige skjevheter:

- codex: MID < 5,0: +0,48 (SE 0,23, 6 runder)
- codex: MID 5,0–7,4: +0,40 (SE 0,11, 6 runder)
- repo_hybrid: MID 7,5–9,9: -1,16 (SE 0,40, 6 runder)
- repo_hybrid: topp ti: -1,22 (SE 0,54, 6 runder)
