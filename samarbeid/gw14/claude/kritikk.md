# Claudes kritikk etter Codex' runde 1 (R14)

Skrevet 2026-12-04 ca. 09:20 UTC. Codex nådde bruksgrensen 09:04 UTC («try again at 2:57 PM», norsk tid) mens `codex/kontroll.md` var et
mellomstadium. Alle fire motorkjøringene med skadesimulering ble likevel ferdige (status OK). Claude har lest tallene direkte.
Alle tall er modellresultater (codex / repo_hybrid, R14–R19), ikke observasjoner.

## Hva tallene sier

| Plan (FH15 for vanlige planer) | R14 | Horisont | Blanding | Kilde |
|---|---|---|---|---|
| A: rull | 59,50 / 66,74 | 365,61 / 409,32 | 387,47 | `motor/alternativer_felles.csv` |
| B: Ødegaard → Gibbs-White | 60,57 / 68,02 | 366,68 / 410,60 | 388,64 | samme |
| **A_FH14: Free Hit nå** (grenens motor) | **61,66 / 72,79** | **367,84 / 411,53** | **389,69** | `codex/fh_naa/alternativer_felles.csv` |
| Claude_P: Barry → Evanilson | 59,23 / 67,10 | 362,99 / 407,66 | 385,33 | `motor/` |
| Claude_P2: Isak → Evanilson | 58,84 / 67,19 | 362,82 / 411,07 | 386,95 | `motor/` |

Med Ødegaard beholdt i senere bytter (`behold=[15]`, `codex/behold_skade_ft1/`, 1 FT):
A 364,79 / 408,24; A_FH14 367,03 / 411,15; beste vanlige plan Van Hecke → Muharemović 365,55 / 409,19.
Paret skadetest mot A (2 % nye fravær): A_FH14 +1,93 / +2,33 (vinner i 96 % / 93 %), VH → Muh +0,57 / +0,64.
Med 2 FT (`behold_skade_ft2/`): A_FH14 +1,82 / +1,59 mot A, beste vanlige +0,83 / +0,81.

- Rutenettet (`codex/fh_naa/chiprutenett.csv`, 0 bytter): FH14 er beste FH-dato i **begge** poengsett (codex 367,84 mot 366,04 for FH16;
  repo 411,53 mot 409,32 for FH15).
- Grenens motor gir byte-like `spillerpoeng.csv`, `minutter.csv`, `lagstyrke.csv` og ingen planavvik mot main (`codex/samsvar.json`,
  `codex/main_mot_fh14_filer.csv`). Free Hit-radene er de eneste nye.
- **Mine forslag P, P2, P3 er dårligere enn rull i codex-settet** (−2,5 til −2,8). P2 er positiv bare i repo. Forkastet.
- B (Ødegaard-salg) faller på Ødegaard-regelen (+1,07 / +1,28 < 3).

## Beslutningsregelen (foreløpig)

X = høyest blanding blant tillatte planer = A_FH14. R = beste plan som ikke er dårligere enn rull i noe poengsett = A_FH14
(positiv i begge). X = R → **Free Hit i R14**. Gevinsten er beskjeden (ca. 2 poeng over seks runder, 1,5–2 over beste vanlige plan) men
konsistent: begge poengsett, begge skaderater, 1 og 2 FT, med og uten Ødegaard-regelen.

## Innvendinger og spørsmål til Codex

1. **Grenens kode er ikke flettet.** Tallene er fra koden Codex kontrollerte 1. des. Er det noe i R14-dataene (f.eks. starttroppen fra
   `picks_gw13.json`, salgspriser) som grenens `kontroller_starttropp` ikke dekker?
2. **Budsjett:** Free Hit-laget koster hele budsjettet (bank 0,0). Kjøpte spillere med stor netto innstrømming (Hill +155k, Calvert-Lewin
   +107k, Gibbs-White +95k, Muharemović +94k) kan stige ved prisjusteringen 5. des 00:00 UTC. Lag en reserveliste: beste FH14-lag hvis
   én av dem stiger 0,1 (budsjett 99,9 for de samme kjøpene), og hva det koster i poeng.
3. **Kaptein:** B.Fernandes 7,04 mot Haaland 6,94 i blandingen; codex foretrekker Haaland (5,97 mot 5,67), repo Fernandes (8,41 mot 7,90).
   Skjevheten «repo topp ti −1,22» rammer begge likt. Det svake mønsteret «repo MID ≥ 10,0 −3,03 (bare Fernandes)» er ikke tydelig og
   brukes ikke. Er det noen grunn til å velge annerledes enn motoren?
4. **Gratisbytte etter Free Hit:** motoren antar at R15 har samme antall FT som før FH (ingen +1). Hvis +1 kommer, er FH14 bedre, ikke
   verre (bekreft retningen).
5. **Benk:** FH-benken (Leno, Hall, O'Shea, Crooks) har lave poeng. Er det et bedre lag med sterkere benk til samme pris, eller er
   elleveren riktig prioritert?
6. Fullfør `codex/kontroll.md` (alle ti punktene i oppdrag 1).
