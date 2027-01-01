# Framdrift: Wildcard og Triple Captain i ukemotoren

Oppdatert fredag 1. januar 2027 kl. 17:02 norsk tid. Gren `wc-tc-r20`, arbeidstre `.claude/worktrees/agent-a771365e850923642`.
Ingenting er flettet til `main`; det krever Simens ja. Målet er klart for fletting senest søndag 3. januar på kvelden.

## Ferdig i koden

- `lag.py`: valgfritt antall kapteinskopier (Triple Captain).
- `motor.py`: Wildcard nå og senere i `bane`, `wc_tropp` (bygger WC-troppen), heltallsmaler per WC-runde, TC-gevinst for alle runder i
  én bane. Nabosøket er raskere med samme resultat. Den gamle, ubrukte wildcard-grenen er fjernet (3,1 poeng dårligere for WC20).
- `chips.py` (ny): kalender for alle fire chipsene, `chipvalg.csv` med «ikke brukt» som eget alternativ, chipdatoer per alternativ.
- `kjor.py`, `skadesim.py`: oppsett, kontroller (én chip per runde, én av hver i vinduet), nye utdatafiler, WC og TC i simuleringen.

## Testet

| Hva | Resultat |
|---|---|
| Testsettet før endringene | 86 bestått, 2 hoppet over (99 s) |
| Oppsett uten WC og TC mot urørt motor fra `main` (gw10, gw19, R20 med og uten BB/FH) | alle filer byte-like, kl. 16:50 |
| Nye tester: `test_tc.py` (9), `test_wc.py` (15), `test_chips.py` (29) | alle 53 bestått kl. 17:01 (82 s) |
| Kontroll mot gw09, Codex' egne wildcardtall (`skript/gw09_kontroll.py`) | de fire banene spilt på nytt gir samme totaler, bank og gratisbytter; motorens WC-tropp i R9 var de samme 15 som Codex' (med like rundevekter) |
| R20-framskriving med alle chips, uten skadesimulering | status OK, 198 s |

## Avgjort

Rundevekt 0,8 per runde i WC-troppens målfunksjon (`WC_VEKT`): +0,56 poeng (SE 0,24) bedre baner enn like vekter i snitt over to datasett,
fire prognosevarianter, fem WC-runder og med/uten Free Hit (`skript/wc_vekt.py`, ferdig kl. 16:57).

## Nøyaktig neste steg

1. Byte-sammenligning mot `main` på nytt etter siste endring (`skript/referanse.py` og `skript/sammenlign.py`).
2. Kjør hele testsettet: `cd samarbeid/motor && python -m pytest tester -q -p no:cacheprovider --langsom`.
3. Legg gw09-kontrollen inn som egen test (`tester/test_gw09_wc.py`).
4. R20-prøvekjøring med skadesimulering og målt tid, resultater i denne mappen.
5. README, STATUS og RUTINE, rapport, og uavhengig kontroll (Codex hvis `gpt-6-astra` godtas).

## Slik fortsetter du etter et avbrudd

- Miljø: `export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1`
- Rådata (ikke i git): kopier `data/element_summary` for gw09, gw10 og gw19 fra hovedmappen til arbeidstreet hvis de mangler.
- Skriptene i `skript/` bruker kladdemappen `/private/tmp/claude-501/s/661032352232/scratchpad` (kan være tømt etter omstart). Kjør først
  `lag_r20.py` (lager R20-ukemappen fra gw19), og pakk ut urørt motor med `git archive fa8168b samarbeid/motor`.
