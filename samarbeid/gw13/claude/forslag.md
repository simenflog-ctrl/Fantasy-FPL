# Claudes forslag runde 13 (før motorens tall)

Skrevet 2026-11-30 07:49 UTC, før `motor/` er kjørt og før Codex' resultater finnes.

## Grov kontrollregning

Repoets rå xP (`data/derived/expected_points.csv`, R13–R17, uten minuttoverstyringer og uten codex-settet; samme metode som var for
optimistisk i gw12, så dette er bare en pekepinn):

| Ut (salg) | xP | Inn (pris) | xP | Diff |
|---|---|---|---|---|
| Isak (9,2) | 19,1 | N.Jackson AVL (7,3) | 23,7 | +4,6 |
| Mbeumo (7,7) | 24,1 (uten minuttrisikoen) | Rogers CHE (8,3) | 27,3 | +3,2 |
| Bogle (4,8), ute R13 | 18,6 | Konsa ARS (4,9) | 23,0 | +4,4 |

## Forslag

- **Claude_P (førstevalg): Isak → N.Jackson og Mbeumo → Rogers.** 2 gratisbytter, 0 i trekk, bank 0,1 + 9,2 − 7,3 + 7,7 − 8,3 = **1,4**.
  Isak har lav xP i repo-settet, og Mbeumo har minuttrisiko (21 og 45 min de to siste rundene). Rogers er toppmidtbane i repo-settet.
  Merk: repo overvurderer MID 7,5–9,9 tydelig (−1,40 per runde), og codex også (−0,93). Det trekker mot Rogers.
- **Claude_P2: Isak → N.Jackson og Bogle → Konsa.** Bank 1,9. Fjerner den utestengte Bogle (ute bare R13) og gir en tredje ARS-spiller.
- **Claude_P3: Isak → N.Jackson alene** (sparer ett bytte; 2 gratisbytter til R14 hvis 2 nå).
- Kaptein: Haaland (LEE hjemme) før motoren er sett. Ødegaard beholdes (regelen).
