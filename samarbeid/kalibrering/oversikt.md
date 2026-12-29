# Prognoseevaluering

Skrevet av `oppdater.py` fra `logg.csv`; ikke rediger for hånd.

Runder i loggen: R8, R9, R10, R11, R12, R13, R14, R15, R16, R17 (10 runde(r), 2811 rader).

Skjevhet = snitt av faktisk − forventet poeng (positiv = modellen undervurderer). SE = standardfeil (sd/√n).
Tydelig skjevhet krever |skjevhet| > 2 SE, samme fortegn i minst fire runder og minst fire runder (RUTINE steg 2.4).
Svakere mønstre noteres, men brukes ikke.

## Totalt og per runde

| Utvalg | n | Codex skjevhet | Codex SE | Repo skjevhet | Repo SE |
|---|---|---|---|---|---|
| Alle | 2811 | +0,33 | 0,06 | +0,10 | 0,06 |
| R8 | 301 | +0,52 | 0,17 | +0,27 | 0,17 |
| R9 | 267 | +0,18 | 0,16 | -0,05 | 0,16 |
| R10 | 273 | +0,37 | 0,17 | +0,13 | 0,17 |
| R11 | 277 | +0,28 | 0,18 | +0,04 | 0,19 |
| R12 | 273 | +0,25 | 0,19 | +0,03 | 0,19 |
| R13 | 276 | +0,24 | 0,16 | +0,02 | 0,16 |
| R14 | 286 | +0,27 | 0,18 | +0,05 | 0,18 |
| R15 | 287 | +0,37 | 0,19 | +0,16 | 0,19 |
| R16 | 291 | +0,27 | 0,17 | +0,06 | 0,17 |
| R17 | 280 | +0,49 | 0,18 | +0,29 | 0,18 |

## Posisjon × prisklasse, codex

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 116 | 10 | 2,69 | 3,25 | +0,56 | 0,27 | **tydelig** |
| GKP | 5,0–7,4 | 87 | 10 | 3,15 | 3,54 | +0,39 | 0,30 |  |
| DEF | < 5,0 | 648 | 10 | 2,27 | 2,59 | +0,32 | 0,11 | **tydelig** |
| DEF | 5,0–7,4 | 353 | 10 | 2,76 | 2,91 | +0,14 | 0,16 |  |
| DEF | 7,5–9,9 | 10 | 10 | 4,64 | 5,20 | +0,56 | 1,62 |  |
| MID | < 5,0 | 259 | 10 | 1,84 | 2,27 | +0,43 | 0,16 | **tydelig** |
| MID | 5,0–7,4 | 968 | 10 | 2,44 | 2,81 | +0,37 | 0,09 | **tydelig** |
| MID | 7,5–9,9 | 89 | 10 | 3,55 | 2,99 | -0,56 | 0,32 |  |
| MID | ≥ 10,0 | 10 | 10 | 4,57 | 5,90 | +1,33 | 1,83 |  |
| FWD | < 5,0 | 1 | 1 | 0,75 | 0,00 | -0,75 | – |  |
| FWD | 5,0–7,4 | 238 | 10 | 2,57 | 2,97 | +0,40 | 0,22 |  |
| FWD | 7,5–9,9 | 22 | 10 | 3,83 | 4,64 | +0,80 | 1,07 |  |
| FWD | ≥ 10,0 | 10 | 10 | 5,91 | 6,80 | +0,89 | 1,31 |  |

## Posisjon × prisklasse, repo_hybrid

| Posisjon | Prisklasse | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|---|
| GKP | < 5,0 | 116 | 10 | 2,85 | 3,25 | +0,40 | 0,27 |  |
| GKP | 5,0–7,4 | 87 | 10 | 3,38 | 3,54 | +0,16 | 0,31 |  |
| DEF | < 5,0 | 648 | 10 | 2,49 | 2,59 | +0,11 | 0,11 |  |
| DEF | 5,0–7,4 | 353 | 10 | 3,01 | 2,91 | -0,10 | 0,16 |  |
| DEF | 7,5–9,9 | 10 | 10 | 5,63 | 5,20 | -0,43 | 1,61 |  |
| MID | < 5,0 | 259 | 10 | 2,04 | 2,27 | +0,24 | 0,16 |  |
| MID | 5,0–7,4 | 968 | 10 | 2,65 | 2,81 | +0,16 | 0,09 |  |
| MID | 7,5–9,9 | 89 | 10 | 4,02 | 2,99 | -1,03 | 0,32 | **tydelig** |
| MID | ≥ 10,0 | 10 | 10 | 6,52 | 5,90 | -0,62 | 1,88 |  |
| FWD | < 5,0 | 1 | 1 | 1,09 | 0,00 | -1,09 | – |  |
| FWD | 5,0–7,4 | 238 | 10 | 2,68 | 2,97 | +0,29 | 0,22 |  |
| FWD | 7,5–9,9 | 22 | 10 | 3,67 | 4,64 | +0,96 | 1,07 |  |
| FWD | ≥ 10,0 | 10 | 10 | 7,75 | 6,80 | -0,95 | 1,38 |  |

## Topp ti forventet per runde (kapteinskandidatene)

Topp ti velges separat for hvert poengsett.

| Poengsett | n | Runder | Snitt forventet | Snitt faktisk | Skjevhet | SE | Merknad |
|---|---|---|---|---|---|---|---|
| codex | 100 | 10 | 4,82 | 4,75 | -0,07 | 0,41 |  |
| repo_hybrid | 100 | 10 | 5,75 | 5,03 | -0,72 | 0,43 |  |

### Topp ti codex, siste runde (R17)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| Haaland | FWD | 15,9 | 5,54 | 12 | 90 |
| B.Fernandes | MID | 11,7 | 5,24 | 6 | 90 |
| Gibbs-White | MID | 8,0 | 4,71 | 2 | 90 |
| Barry | FWD | 5,7 | 4,70 | 2 | 90 |
| Isak | FWD | 9,2 | 4,58 | 2 | 90 |
| Groß | MID | 6,4 | 4,50 | 3 | 90 |
| De Cuyper | DEF | 5,8 | 4,50 | 10 | 80 |
| Mbeumo | MID | 7,5 | 4,48 | 3 | 78 |
| Calvert-Lewin | FWD | 6,5 | 4,48 | 2 | 90 |
| Barnes | MID | 6,6 | 4,46 | 2 | 84 |

### Topp ti repo_hybrid, siste runde (R17)

| Spiller | Pos | Pris | Forventet | Faktisk | Min |
|---|---|---|---|---|---|
| B.Fernandes | MID | 11,7 | 7,77 | 6 | 90 |
| Haaland | FWD | 15,9 | 7,25 | 12 | 90 |
| Gibbs-White | MID | 8,0 | 5,75 | 2 | 90 |
| Dewsbury-Hall | MID | 6,7 | 5,70 | 2 | 90 |
| Groß | MID | 6,4 | 5,60 | 3 | 90 |
| Gabriel | DEF | 8,3 | 5,33 | 2 | 90 |
| Ødegaard | MID | 6,8 | 5,14 | 6 | 90 |
| Wirtz | MID | 8,1 | 5,13 | 1 | 19 |
| De Cuyper | DEF | 5,8 | 5,09 | 10 | 80 |
| Rogers | MID | 8,0 | 5,03 | 5 | 90 |

## Konklusjon

Tydelige skjevheter:

- codex: GKP < 5,0: +0,56 (SE 0,27, 10 runder)
- codex: DEF < 5,0: +0,32 (SE 0,11, 10 runder)
- codex: MID < 5,0: +0,43 (SE 0,16, 10 runder)
- codex: MID 5,0–7,4: +0,37 (SE 0,09, 10 runder)
- repo_hybrid: MID 7,5–9,9: -1,03 (SE 0,32, 10 runder)
