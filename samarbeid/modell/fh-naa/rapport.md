# Free Hit nå i ukemotoren (1. desember 2026)

Bygget av Claude (Opus 5.5) i en egen økt, på grenen `claude/xenodochial-swartz-6de304` (egen arbeidskopi). **Ikke flettet til
`main`**: venter på Simens ja etter R13-fristen (1. des 18:30 UTC). Punkt 4 i `samarbeid/modell/STATUS.md`. Alle tall under er
modellresultater, ikke observasjoner.

## Hva er bygget

- Inneværende runde kan stå i `chips.FH`. Motoren regner da planen **`A_FH<runde>`** (f.eks. `A_FH14`): eget Free Hit-lag for runden,
  deretter tilbake til dagens tropp med samme salgsverdier, bank og gratisbytter. Laget bygges med samme funksjon som Free Hit senere
  (`ny_tropp`), med heltallsforslagene for runden som ekstra frø.
- Byttene i en Free Hit-runde går tilbake ved neste frist, så **bare planen uten faste bytter nå kan ha Free Hit nå**. A–D4 regnes på
  beste FH-runde alle planene kan bruke (`FH` i `kontroll.json`), og `fh_start`-regelen i `RUTINE.md` steg 4 gjelder den.
- Free Hit nå står i alle sammenligningene: `chiprutenett.csv` (radene med 0 bytter), `chiprutenett_egne.csv` (egne alternativer uten
  bytter), `alternativer.csv` (`F_FH<runde>`), `alternativer_felles.csv`, `ft_folsomhet.csv` og skadesimuleringen (`skadesim.csv`,
  `parvise.csv`, `skadetrekk.csv`), alltid på samme BB-runde som de andre (egen beste BB-runde hvis den felles er inneværende runde).
  Nytt: `kapteiner_fh_naa.csv`, og `FH_rutenett_beste` og `FH_naa` i `kontroll.json`.
- **Antakelse (ikke verifisert):** gratisbyttene står uendret gjennom Free Hit-runden, uten +1. Slik har motoren alltid regnet Free Hit
  senere i horisonten, så Free Hit nå og Free Hit senere behandles likt. FPL-regelen står som ikke verifisert i `RUTINE.md` steg 1.
- Å legge inneværende runde til i `chips.FH` endrer ingen tall for de andre planene; det kommer bare nye rader.

## Endringer

| Fil | Endring |
|---|---|
| `motor.py` | `bane`: grenen for Free Hit nå (ingen transact, tilstanden står). `fh_valg`, `uten_bytter`, `FH_NAA`, `MALER_NAA` (malene for runden brukes bare i runden). `standardanalyse`: lovlige par i rutenettet, `fh` / `fh_beste` / `fh_naa`, F-raden, reserverunden ved BB-kollisjon er aldri inneværende. `chipdatoer`; `faste_planer`, `ft_folsomhet` og `rutenett_for` med chipdatoer per alternativ. `fh_start` kan ikke være inneværende runde. |
| `skadesim.py` | BB- og FH-runde per alternativ. |
| `kjor.py` | `kontroller_oppsett` slipper inneværende runde gjennom, men ikke som felles FH-runde og ikke med 0 gratisbytter (også i `ft_folsomhet`). `A_FH<runde>` i tabellene, `kapteiner_fh_naa.csv`, nye felt i `planer.json` og `kontroll.json`, og gjenregningskontrollen dekker også F-planene. |
| `tester/` | `test_fh_naa.py` (12 tester). `test_oppsett.py`: tilfellet som ventet stopp på FH i inneværende runde, er byttet med fire nye stopp. `skriv_uke` flyttet til `syntetisk.py`. |
| Dokumenter | Motorens `README.md` (nytt avsnitt «Free Hit nå»), `STATUS.md`, og tre steder i `RUTINE.md` (steg 3 punkt 3, steg 4 og sesongplanen), siden rutinen ellers sier at Free Hit ikke kan stå i inneværende runde. |

## Tester

- `python -m pytest tester -q -p no:cacheprovider`: **79 bestått, 2 hoppet over** (før: 64 og 2). Med `--langsom`: **81 av 81
  bestått** (263 s, `pytest-langsom.log`). gw10-fasiten (`test_gw10.py`) er uendret og består.
- `test_fh_naa.py` viser:
  - Free Hit-laget er lovlig og innenfor budsjettet; ingen trekk; tropp, bank og gratisbytter står; R7 starter fra dagens tropp.
  - **Uavhengig kontroll av grenen:** fra runde to er banen lik rull med ett gratisbytte mindre (samme tilstand, annen kodegren),
    for 1, 2 og 5 gratisbytter, også i skadeverdener.
  - Med inneværende runde i `fh_runder` er søket, A–D, E, G, de andre F-radene og resten av rutenettet nøyaktig som uten.
  - Ulovlige kombinasjoner stoppes: faste bytter + Free Hit nå, `fh_start` lik inneværende runde, 0 gratisbytter, BB og FH i samme runde.
  - Blank runde nå: Free Hit nå blir best i rutenettet, ingen i elleveren uten kamp, og laget er minst like godt som heltallsforslagene
    for runden.
  - Felles BB i inneværende runde gir Free Hit nå sin egen BB-runde, også i FT-følsomheten og skadesimuleringen.
  - Hele `kjor.kjor`: `A_FH6` i alle sammenligningstabellene, aldri for et alternativ med bytter nå.
- **Mutasjonstester** (bevisste feil i en kopi av motoren): +1 gratisbytte i Free Hit-runden, Free Hit-laget beholdt etter runden, og
  malene for runden fjernet. Alle tre fanges (av tre, fire og én test; den siste av kvalitetskontrollen mot heltallsforslagene).

## Prøvekjøring A: de offisielle R13-dataene med Free Hit også i R13 (`a-gw13-fh13/`)

Kopi av `samarbeid/gw13/` (i Claudes kladdemappe, ikke i ukemappen), samme oppsett som den offisielle kjøringen (`fh_start` 18,
2 FT, sju egne alternativer), men `"FH": [13, ..., 19]`. 749 s med skadesimulering (offisielt 700 s).

**Alle andre tall er like den offisielle kjøringen**, byte for byte: spillerpoeng, minutter, søk, rutenett, alle alternativer,
FT-følsomhet, kapteiner, planer og hver skadeverden (`sammenligning.log`, skript `../sammenlign_gw13.py`). Bare radene for Free Hit
nå er nye.

| Plan (R13–R19, codex / repo_hybrid) | R13 | Horisont | Blanding | Paret mot A, 2 % nye fravær |
|---|---|---|---|---|
| A: rull, FH18 | 57,97 / 64,85 | 426,00 / 477,58 | 451,79 | – |
| **A_FH13: Free Hit nå** | 59,63 / 70,30 | 427,38 / 479,07 | 453,22 | +1,28 / +2,04 |
| C: Bogle, Mbeumo → Silva, Barnes (valgt), FH18 | 59,83 / 66,61 | 428,85 / 481,59 | 455,22 | +2,50 / +2,82 |

R13-valget står: C slår Free Hit i R13 med +1,47 / +2,52, også i skadetesten. For rull er FH13 og FH14 nesten like (453,22 mot 453,27
i rutenettet). Free Hit-laget i R13 er bedre enn alle tre heltallsforslag for runden (blanding 64,97 mot 64,04–64,41); gevinsten i
codex er liten fordi troppen fra wildcarden i R9 alt er nær codex-optimal i R13 (57,97 mot 60,16 for det beste codex-laget).

## Prøvekjøring B: R14-framskriving fra R13-dataene (`b-r14-fra-gw13/`)

Troppen etter R13-byttene (Bogle → Silva, Mbeumo → Barnes), 1 gratisbytte, bank 1,5, `"FH": [14, ..., 19]`, `fh_start` 18,
`ft_folsomhet` [2]. Dataene er fra 30. november (R13 er ikke spilt), og overstyringen for Mbeumo i R13 er fjernet. **Dette er en
demonstrasjon av motoren, ikke et beslutningsgrunnlag for R14.** 283 s.

| Plan (R14–R19, codex / repo_hybrid) | R14 | Horisont | Blanding | Paret mot A, 2 % nye fravær |
|---|---|---|---|---|
| A: rull, FH18 | 59,85 / 67,15 | 366,12 / 409,94 | 388,03 | – |
| **A_FH14: Free Hit nå** | 61,22 / 71,84 | 368,16 / 411,78 | 389,97 | +1,40 / +1,61 |
| B: Ødegaard → Gibbs-White, FH18 | 60,64 / 68,43 | 368,10 / 413,70 | 390,90 | +1,54 / +2,98 |

- Gjenregnet uavhengig fra `planer.json` og `spillerpoeng.csv`: likt motoren på alle desimaler for A_FH14, A og B.
- Free Hit-laget er lovlig (2/5/5/3, maks tre per klubb, alle med status `a`) og koster 98,4 av 99,9. Det er bedre enn alle tre
  heltallsforslag for R14 (blanding 66,53 mot 65,09–66,15). Kaptein B.Fernandes, vise Haaland (`kapteiner_fh_naa.csv`).
- Etter runden: tilbake til dagens tropp med 1 gratisbytte og bank 1,5 i R15.
- I rutenettet er FH14 beste FH-runde for rull (389,97 mot 388,03 for FH18), men beste celle er B med FH18 (390,90). Poengsettene
  er uenige om B mot A_FH14 (−0,06 / +1,92), og B selger Ødegaard. Hvordan dette slår ut, avgjøres i R14-analysen med ferske data.

## Bruk i R14-analysen

`motor/oppsett.json`: `"chips": {"BB": [], "FH": [14, 15, 16, 17, 18, 19]}`, `fh_start` en senere runde (18, eller `FH` fra en
første kjøring), og `ft_folsomhet` uten 0 (med 1 gratisbytte: `[2]`; FT−1 = 0 er utenfor 1–5 i rutinen uansett).
Sammenlign `A_FH14` med de andre i `motor/alternativer_felles.csv` etter beslutningsregelen (rull = `A`, med FH senere).

## Åpne punkter

- Regelen for gratisbytter gjennom en Free Hit-runde (over).
- Kjøpsuniverset filtreres på spilletiden i runden etter inneværende (som før), også for Free Hit-laget nå.
- Free Hit nå er én plan (dagens tropp, deretter motorens byttepolitikk); søket leter ikke etter bytter rundt den.

## Codex' kontroll

Se `samarbeid/modell/codex/fh-naa-kontroll.md` (oppdrag: `samarbeid/modell/codex/oppdrag-fh-naa.md`).
