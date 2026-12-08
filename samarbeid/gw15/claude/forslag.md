# Claudes forslag runde 15

Skrevet 2026-12-08 ca. 13:24 UTC, **før** motorens tall er lest (motoren er ikke kjørt ennå).

Utgangspunkt: troppen ved R13-fristen (Free Hit-laget i R14 er borte), **1 gratisbytte** (`forutsetninger.md`), bank £1,5m, ingen chips
før R20. Salgspriser regnet av Claude fra kjøpsprisene i `gw14/data/salgspriser.json` og dagens priser (dataagenten kontrollerer):
salgsverdi 98,9 + bank 1,5 = 100,4. Tavernier selges for 6,6, Isak for 9,2.

Kontrollregning: repoets rå `data/derived/expected_points.csv` (botens kjøring 7. des), sum xP R15–R19. Uten motorens minutter og
uten codex-settet, så dette er grovt. Repo-settet har en tydelig skjevhet for de ti beste (−1,22 per runde, `kalibrering/oversikt.md`).

| Ut | xP R15 / R15–R19 | Inn | Pris | xP R15 / R15–R19 | Gevinst R15–R19 | Bank etter |
|---|---|---|---|---|---|---|
| Tavernier (BOU, ARS borte i R15) | 3,57 / 23,45 | **Gibbs-White (NFO)** | 8,0 | 6,09 / 31,30 | **+7,9** | 0,1 |
| Tavernier | 3,57 / 23,45 | Wirtz (LIV) | 8,0 | 4,84 / 24,72 | +1,3 | 0,1 |
| Isak (LIV) | 3,71 / 18,99 | Evanilson (BOU) | 6,8 | 3,60 / 22,93 | +3,9 | 3,9 (BOU får tre) |
| Van Hecke (TOT) | 4,80 / 21,13 | Muharemović (LEE) | 5,3 | 3,72 / 21,90 | +0,8 | 1,4 |

- **Forslag P: Tavernier → Gibbs-White** (1 gratisbytte, bank 1,5 + 6,6 − 8,0 = £0,1m). Tavernier har Arsenal borte i R15 og 28/75
  minutter i R13–R14; Gibbs-White har like høy xGI per 90 (0,61 mot 0,62), 90 minutter i alle 13 starter og jevnere kamper.
  Samme bytte som R14-planen hadde for R15 (`gw14/beslutning.md`).
  **Skjevhet:** repo-settet overvurderer MID 7,5–9,9 med 1,07 per runde (tydelig, 7 runder; `kalibrering/oversikt.md` etter R14),
  og Gibbs-White (8,0) ligger i den klassen, Tavernier (7,0) ikke. Justert for det er repo-gevinsten ca. +7,9 − 5 × 1,07 ≈ **+2,5**.
  Codex-settet undervurderer MID 5,0–7,4 (Tavernier) med 0,32, så der kan gevinsten bli liten. (Tillegg 13:26 UTC, fortsatt før motortall.)
- P2: Tavernier → Wirtz (form 9,2, men lavere xGI per 90, 0,44). P3: Isak → Evanilson (Isak har 2 poeng tre runder på rad, men høy xG;
  Isak-salg tapte i codex-settet tidligere uker). Begge tas med for å teste søket.
- **Prisrisiko:** Gibbs-White steg til 8,0 (+75 000 netto i R14), Tavernier har netto utstrømming. Stiger Gibbs-White 0,1 og faller
  Tavernier 0,1, er budsjettet 6,5 + 1,5 = 8,0 mot 8,1: byttet går ikke. Én av delene alene går akkurat.
- Ødegaard beholdes (regelen). To bytter med trekk (f.eks. også Van Hecke → Muharemović, bank 0,0) gir under 1 poeng før trekket i
  repo-settet og forkastes.
- Kaptein: Haaland (CHE hjemme; repo-xP R15 8,2, nest best Groß 5,5). Vise: Gibbs-White hvis kjøpt, ellers Groß.
- Spare (rull) er rimelig hvis gevinsten er under ca. 1 poeng i ett av poengsettene; da blir det 2 gratisbytter i R16.
