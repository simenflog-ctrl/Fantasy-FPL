# Evaluering av prognosen for runde 17

Skrevet av Claude 29. des 2026. Faktiske poeng fra `data/live_gw17.json`. R17 er `finished` og `data_checked`: tallene er **endelige**.
Sjekksummene i `gw17/prognose/SHA256SUMS` er OK (6 av 6).

## Hva Simen gjorde

- Isak → Calvert-Lewin (25. des 11:01 UTC, bank 3,9), kaptein Haaland, vise Gibbs-White: som anbefalt.
- **Ett avvik:** Trafford i mål i stedet for Tzolakis (2 mot 4 poeng).
- **57 poeng**, 15 på benken (O'Nien 10, Tzolakis 4, Justin 1, Rudoni 0). Rundesnitt 60. Totalt 1108, rank 161 563 (fra 103 339).

## Anbefalt mot alternativene (R17)

| Plan | Forventet codex | Forventet repo_hybrid | Faktisk |
|---|---|---|---|
| **Anbefalt: Isak → Calvert-Lewin** | 55,57 | 63,17 | **59** |
| Referanse: rull | 55,67 | 62,56 | 59 |
| Codex' valg: O'Nien → Thomas | 55,67 | 62,56 | 59 |
| Justin → Muharemović | 55,67 | 62,56 | 59 |

Isak og Calvert-Lewin fikk begge 2, så byttet ga ingen forskjell i R17. Alle i elleveren spilte. Haaland (12, doblet) var riktig kaptein.
O'Nien (10) ble stående på benken i alle planene.

## Løpende tabell

| Runde | Handling | Anbefalt faktisk | Referanse faktisk (fast / autobytter) | Forventet gevinst (codex / repo) | Faktisk gevinst (fast / autobytter) | Lagets poeng (offisielt) |
|---|---|---|---|---|---|---|
| R8 | Szoboszlai → Tavernier, WC holdt | 61 | 51 / 53 | +1,4 / +1,7 | +10 / +8 | 61 |
| R9 | Wildcard (11 inn) | 48 | 57 / 57 | +8,0 / +7,4 | −9 / −9 | 48 |
| R10 | Rull (ingen bytter), ikke BB | 88 | 88 / 88 (= anbefalt) | 0 / 0 | 0 / 0 | 88 |
| R11 | Muharemović → Van Hecke, Bench Boost (referanse: rull med BB) | 67 | 63 / 63 | +0,9 / +1,4 | +4 / +4 | 67 |
| R12 | Dasilva, Silva → Justin, Bogle; C De Cuyper | 49 | 46 / 46 | +0,6 / +0,8 | +3 / +3 | 56 (C Haaland) |
| R13 | Bogle, Mbeumo → Silva, Barnes; C Haaland | 66 | 49 / 49 | +1,5 / +1,1 | +17 / +17 | 66 |
| R14 | Free Hit (10 midlertidig inn); C B.Fernandes | 67 | 51 / 51 | +1,4 / +5,0 | +16 / +16 | 67 |
| R15 | Tavernier → Gibbs-White; C Haaland | 62 (fast 60) | 60 / 62 | +0,3 / +1,9 | 0 / 0 | 62 |
| R16 | Van Hecke → O'Nien; C Haaland | 92 | 97 / 97 | +0,3 / +0,8 | −5 / −5 | 92 |
| R17 | Isak → Calvert-Lewin; C Haaland | 59 | 59 / 59 | −0,1 / +0,6 | 0 / 0 | 57 (Trafford i mål) |
| **Sum** | | 659 | 621 / 625 | +14,3 / +20,7 | +36 / +34 | 664 |

Anbefalt mot frosset alternativ (bare runder der alternativet ikke er referansen):

| Runde | Alternativ | Alternativ faktisk | Forventet gevinst for anbefalt (codex / repo) | Faktisk gevinst |
|---|---|---|---|---|
| R10 | Ødegaard, Dasilva → Iwobi, Van Hecke | 79 | +0,1 / −0,3 i R10 (R10–R13: +1,2 / +1,6) | +9 |
| R11 | C: Dasilva, Mbeumo → Van Hecke, Le Fée (BB) | 71 | −0,5 / −0,7 i R11 (R11–R14: +2,1 / +0,5) | −4 |
| R12 | Claudes P: Ødegaard, Dasilva → Le Fée, Konsa | 46 | +0,8 / −0,2 i R12 (R12–R14: −1,5 / −5,0) | +3 |
| R13 | Claudes P: Isak, Mbeumo → N.Jackson, Rogers | 49 | +1,9 / −0,6 i R13 (R13–R15: +4,6 / −2,8) | +17 |
| R14 | Uten Free Hit: Van Hecke → Muharemović | 47 | +0,9 / +4,3 i R14 (R14–R19: +1,5 / +2,0 ifølge `gw14/beslutning.md`) | +20 |
| R15 | B: Ødegaard → Gibbs-White (Ødegaard-regelen) | 49 (fast 47) | −0,4 / +0,4 i R15 (R15–R19: −1,7 / +0,9 ifølge `gw15/beslutning.md`) | +13 |
| R16 | Claudes P: Van Hecke → Jacquet | 94 | −0,9 / −0,3 i R16 (R16–R19, fast lag: −4,4 / −2,6) | −2 |
| R16 | B: Isak → N. Jackson (høyest blanding, valgt bort av regelen) | 97 | +0,7 / +0,2 i R16 (R16–R19, fast lag: +2,8 / −1,0) | −5 |
| R17 | Codex' valg: O'Nien → Thomas | 59 | −0,1 / +0,6 i R17 (R17–R19, fast lag: −0,4 / +1,8) | 0 |

Anbefalt plan, forventet mot faktisk (fast ellever; R11 med Bench Boost, alle 15 teller; R14 Free Hit-laget):

| Runde | Forventet codex | Forventet repo_hybrid | Faktisk | Faktisk − codex | Faktisk − repo_hybrid |
|---|---|---|---|---|---|
| R8 | 52,3 | 64,0 | 61 | +8,7 | −3,0 |
| R9 | 56,0 | 62,8 | 48 | −8,0 | −14,8 |
| R10 | 56,3 | 64,7 | 88 | +31,7 | +23,3 |
| R11 | 74,3 | 84,1 | 67 | −7,3 | −17,1 |
| R12 | 55,3 | 60,9 | 49 | −6,3 | −11,9 |
| R13 | 57,1 | 63,7 | 66 | +8,9 | +2,3 |
| R14 | 58,3 | 68,9 | 67 | +8,7 | −1,9 |
| R15 | 57,8 | 66,9 | 60 | +2,2 | −6,9 |
| R16 | 59,4 | 68,4 | 92 | +32,6 | +23,6 |
| R17 | 55,6 | 63,2 | 59 | +3,4 | −4,2 |
| **Sum** | 582,4 | 667,6 | 657 | +74,6 | −10,6 |


Ti utfall beviser lite. Summen ligger fortsatt mellom poengsettene, nærmest repo_hybrid.

## Prognoseevaluering (spillernivå)

R17 er lagt inn med uendret `oppdater.py`: 280 spillere, 30 med 0 minutter. Lagt inn 28. des; poengene er kontrollert uendret 29. des etter
at runden ble endelig. Skjevhet R17: codex +0,49 (SE 0,18), repo_hybrid +0,29 (0,18). R8–R17: +0,33 / +0,10 (0,06).

**Tydelige skjevheter** (ti runder): codex GKP < 5,0 +0,56 (0,27, ny), DEF < 5,0 +0,32 (0,11), MID < 5,0 +0,43 (0,16), MID 5,0–7,4 +0,37
(0,09); repo_hybrid MID 7,5–9,9 −1,03 (0,32). Falt ut: codex FWD 5,0–7,4 (+0,40, SE 0,22).
