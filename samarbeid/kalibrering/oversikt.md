# Prognoseevaluering

Skrevet av `oppdater.py` fra `logg.csv`; ikke rediger for hånd.

Runder i loggen: R8, R9, R10, R11, R12, R13, R14 (7 runde(r), 1953 rader).

Skjevhet = snitt av faktisk − forventet poeng (positiv = modellen undervurderer). SE = standardfeil (sd/√n).
Tydelig skjevhet krever |skjevhet| > 2 SE, samme fortegn i minst fire runder og minst fire runder (RUTINE steg 2.4).
Svakere mønstre noteres, men brukes ikke.

## Totalt og per runde

| Utvalg | n | Codex skjevhet | Codex SE | Repo skjevhet | Repo SE |
|---|---|---|---|---|---|
| Alle | 1953 | +0,31 | 0,07 | +0,07 | 0,07 |
| R8 | 301 | +0,52 | 0,17 | +0,27 | 0,17 |
| R9 | 267 | +0,18 | 0,16 | -0,05 | 0,16 |
| R10 | 273 | +0,37 | 0,17 | +0,13 | 0,17 |
| R11 | 277 | +0,28 | 0,18 | +0,04 | 0,19 |
| R12 | 273 | +0,25 | 0,19 | +0,03 | 0,19 |
| R13 | 276 | +0,24 | 0,16 | +0,02 | 0,16 |
| R14 | 286 | +0,27 | 0,18 | +0,05 | 0,18 |

## Posisjon × prisklasse, codex

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 81 | 7 | 2,61 | 3,42 | +0,81 | 0,32 | **tydelig** |
| GKP | 5,0–7,4 | 63 | 7 | 3,12 | 3,41 | +0,30 | 0,32 |  |
| DEF | < 5,0 | 451 | 7 | 2,28 | 2,51 | +0,23 | 0,13 |  |
| DEF | 5,0–7,4 | 253 | 7 | 2,73 | 2,91 | +0,18 | 0,20 |  |
| DEF | 7,5–9,9 | 7 | 7 | 4,68 | 6,43 | +1,75 | 2,21 |  |
| MID | < 5,0 | 168 | 7 | 1,82 | 2,36 | +0,54 | 0,21 | **tydelig** |
| MID | 5,0–7,4 | 679 | 7 | 2,42 | 2,73 | +0,32 | 0,11 | **tydelig** |
| MID | 7,5–9,9 | 63 | 7 | 3,60 | 3,00 | -0,60 | 0,40 |  |
| MID | ≥ 10,0 | 7 | 7 | 4,48 | 5,00 | +0,52 | 2,15 |  |
| FWD | < 5,0 | 1 | 1 | 0,75 | 0,00 | -0,75 | – |  |
| FWD | 5,0–7,4 | 159 | 7 | 2,60 | 3,11 | +0,51 | 0,27 |  |
| FWD | 7,5–9,9 | 14 | 7 | 4,09 | 4,36 | +0,27 | 1,14 |  |
| FWD | ≥ 10,0 | 7 | 7 | 5,85 | 5,29 | -0,56 | 1,33 |  |

## Posisjon × prisklasse, repo_hybrid

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 81 | 7 | 2,76 | 3,42 | +0,66 | 0,33 | **tydelig** |
| GKP | 5,0–7,4 | 63 | 7 | 3,32 | 3,41 | +0,09 | 0,33 |  |
| DEF | < 5,0 | 451 | 7 | 2,49 | 2,51 | +0,02 | 0,13 |  |
| DEF | 5,0–7,4 | 253 | 7 | 2,97 | 2,91 | -0,06 | 0,20 |  |
| DEF | 7,5–9,9 | 7 | 7 | 5,72 | 6,43 | +0,71 | 2,20 |  |
| MID | < 5,0 | 168 | 7 | 2,03 | 2,36 | +0,34 | 0,20 |  |
| MID | 5,0–7,4 | 679 | 7 | 2,64 | 2,73 | +0,09 | 0,11 |  |
| MID | 7,5–9,9 | 63 | 7 | 4,07 | 3,00 | -1,07 | 0,40 | **tydelig** |
| MID | ≥ 10,0 | 7 | 7 | 6,38 | 5,00 | -1,38 | 2,12 |  |
| FWD | < 5,0 | 1 | 1 | 1,09 | 0,00 | -1,09 | – |  |
| FWD | 5,0–7,4 | 159 | 7 | 2,76 | 3,11 | +0,35 | 0,26 |  |
| FWD | 7,5–9,9 | 14 | 7 | 3,89 | 4,36 | +0,46 | 1,16 |  |
| FWD | ≥ 10,0 | 7 | 7 | 7,74 | 5,29 | -2,45 | 1,44 |  |

## Topp ti forventet per runde (kapteinskandidatene)

Topp ti velges separat for hvert poengsett.

| Poengsett | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|
| codex | 70 | 7 | 4,79 | 4,73 | -0,06 | 0,52 |  |
| repo_hybrid | 70 | 7 | 5,71 | 4,79 | -0,92 | 0,52 |  |

### Topp ti codex, siste runde (R14)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| Haaland | FWD | 15,7 | 5,70 | 6 | 90 |
| Silva | DEF | 5,2 | 5,03 | 1 | 90 |
| Tavernier | MID | 6,9 | 4,99 | 2 | 75 |
| B.Fernandes | MID | 11,6 | 4,98 | 16 | 90 |
| Isak | FWD | 9,5 | 4,92 | 2 | 63 |
| Calvert-Lewin | FWD | 6,1 | 4,82 | 13 | 90 |
| Barnes | MID | 6,2 | 4,81 | 2 | 90 |
| Hill | DEF | 5,8 | 4,78 | 1 | 90 |
| Gibbs-White | MID | 7,9 | 4,72 | 3 | 90 |
| Barry | FWD | 5,7 | 4,71 | 8 | 90 |

### Topp ti repo_hybrid, siste runde (R14)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| B.Fernandes | MID | 11,6 | 7,49 | 16 | 90 |
| Haaland | FWD | 15,7 | 7,48 | 6 | 90 |
| N.Jackson | FWD | 7,2 | 5,69 | 1 | 59 |
| Tavernier | MID | 6,9 | 5,64 | 2 | 75 |
| Gabriel | DEF | 8,1 | 5,36 | 10 | 90 |
| Gibbs-White | MID | 7,9 | 5,29 | 3 | 90 |
| Dewsbury-Hall | MID | 6,7 | 5,28 | 10 | 90 |
| Muharemović | DEF | 5,3 | 5,21 | 4 | 90 |
| Silva | DEF | 5,2 | 5,14 | 1 | 90 |
| Calvert-Lewin | FWD | 6,1 | 5,13 | 13 | 90 |

## Konklusjon

Tydelige skjevheter:

- codex: GKP < 5,0: +0,81 (SE 0,32, 7 runder)
- codex: MID < 5,0: +0,54 (SE 0,21, 7 runder)
- codex: MID 5,0–7,4: +0,32 (SE 0,11, 7 runder)
- repo_hybrid: GKP < 5,0: +0,66 (SE 0,33, 7 runder)
- repo_hybrid: MID 7,5–9,9: -1,07 (SE 0,40, 7 runder)
