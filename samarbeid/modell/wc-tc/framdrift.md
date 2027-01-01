# Framdrift: Wildcard og Triple Captain i ukemotoren

Oppdatert fredag 1. januar 2027 kl. 17:41 norsk tid. Gren `wc-tc-r20`, arbeidstre `.claude/worktrees/agent-a771365e850923642`.
Ingenting er flettet til `main`; det krever Simens ja, som trengs før mandag 4. januar kl. 07:30.

## Ferdig

- Koden: Triple Captain, Wildcard nå og senere, «ikke brukt» som eget alternativ, chipregler, WC og TC i skadesimuleringen.
- Dokumentasjonen: motorens `README.md`, `RUTINE.md` (steg 3–5 og sesongplanen), `STATUS.md` og `rapport.md`. Tallene fra sluttkjøringen mangler.

## Testet

| Hva | Resultat |
|---|---|
| Hele testsettet med `--langsom` (kl. 17:05, før de siste testene) | 139 av 141; de to andre krevde at WC og TC ble avvist, og er rettet |
| Nye tester siden: `test_wc.py` (16), `test_chips.py` (31), `test_gw09_wc.py` (8) | bestått |
| Oppsett uten WC og TC mot urørt motor fra `main` | byte-likt (kl. 17:08) |
| Mutasjonstester, 16 bevisste feil | alle fanget (`mutasjoner.log`) |
| Første R20-kjøring, 200 skadeverdener x 2 rater, 8 alternativer | 765 s; alle planer spilt på nytt fra filene, største avvik 0,00001 |
| Codex' wildcardtall fra R9 | gjenskapt nøyaktig |
| Codex-kontroll | **ikke gjort**: `gpt-6-astra` avvist kl. 17:26, modellen er ikke byttet |

## Nøyaktig neste steg

1. Sluttrekken går i bakgrunnen fra kl. 17:41 (R20-kjøring, `skript/kontroll_filer.py`, hele testsettet, byte-sammenligning). Logger i
   kladdemappen: `r20_slutt.log`, `kontroll_slutt.log`, `pytest_slutt.log`, `ref_slutt.log`. Er de borte, kjør rekken på nytt.
2. Kopier resultatene til `r20-fra-gw19/` og fyll ut plassholderne i `rapport.md`, `STATUS.md`, `README.md` og `RUTINE.md` (STORE BOKSTAVER).
3. Be om Simens ja til fletting. Flettekommandoene står nederst i `rapport.md`.

## Slik fortsetter du etter et avbrudd

- Miljø: `export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1`
- Rådata (ikke i git): kopier `data/element_summary` for gw09, gw10 og gw19 fra hovedmappen til arbeidstreet hvis de mangler.
- Skriptene i `skript/` bruker kladdemappen `/private/tmp/claude-501/s/661032352232/scratchpad` (kan være tømt etter omstart). Kjør først
  `lag_r20.py` (lager R20-ukemappen fra gw19), og pakk ut urørt motor med `git archive fa8168b samarbeid/motor`.
