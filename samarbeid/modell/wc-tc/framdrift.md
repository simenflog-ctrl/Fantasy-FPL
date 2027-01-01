# Framdrift: Wildcard og Triple Captain i ukemotoren

Oppdatert fredag 1. januar 2027 kl. 16:54 norsk tid. Gren `wc-tc-r20`, arbeidstre `.claude/worktrees/agent-a771365e850923642`.
Ingenting er flettet til `main`; det krever Simens ja. Målet er klart for fletting senest søndag 3. januar på kvelden.

## Ferdig i koden (WIP-commit fb2511c)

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
| `test_tc.py` (9 tester, mot uavhengig fasit) | bestått |
| `test_wc.py` (15) og `test_chips.py` (29) | siste kjøring: to feil i selve testene, rettet; de to består. Hele settet er ikke kjørt samlet etterpå |
| R20-framskriving med alle chips, uten skadesimulering | status OK, 198 s |

## Pågår

Målfunksjonen for WC-troppen. «Best hvis den blir stående ut horisonten» gir WC i R21 og R24 lavere total enn ingen WC (−2,1 og −1,3), og
det er trolig en svakhet i byggeren. `skript/wc_vekt.py` måler andre rundevekter (fem av åtte blokker ferdig kl. 16:52, ingen tall lest ennå).

## Nøyaktig neste steg

1. Les resultatet av `wc_vekt.py` (kjør på nytt hvis det er borte, ca. 16 min), velg rundevekt og legg den i `wc_tropp` og `lag_wc_maler`.
2. Kjør hele testsettet: `cd samarbeid/motor && python -m pytest tester -q -p no:cacheprovider --langsom`.
3. Kontroller mot gw09 (Codex' egne wildcardtall, `samarbeid/gw09/codex/alternativer_r2.csv`).
4. R20-prøvekjøring med skadesimulering og målt tid, resultater i denne mappen.
5. README, STATUS og RUTINE, rapport, og uavhengig kontroll (Codex hvis `gpt-6-astra` godtas).

## Slik fortsetter du etter et avbrudd

- Miljø: `export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1`
- Rådata (ikke i git): kopier `data/element_summary` for gw09, gw10 og gw19 fra hovedmappen til arbeidstreet hvis de mangler.
- Skriptene i `skript/` bruker kladdemappen `/private/tmp/claude-501/s/661032352232/scratchpad` (kan være tømt etter omstart). Kjør først
  `lag_r20.py` (lager R20-ukemappen fra gw19), og pakk ut urørt motor med `git archive fa8168b samarbeid/motor`.
