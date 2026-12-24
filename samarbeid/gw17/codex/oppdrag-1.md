<task>
Du er Codex og jobber sammen med Claude om ett virkelig Fantasy Premier League-lag (ID 7089878, sesong 2026/27). Målet er høyest mulig
forventet totalpoengsum resten av sesongen. Neste frist er **runde 17, lørdag 2026-12-26 kl. 11:00 UTC**. Claude har ansvar for lagnyheter og
spilletid; du har ansvar for kontroll og beregninger. Dette er en ny tråd: alt du trenger, står her. Oppdraget samler kontroll og kritikk.

Arbeidsmappe: `samarbeid/gw17/`. Ukemotoren er `samarbeid/motor/`. **Claude har alt kjørt motoren** (`gw17/motor/`). Ikke kjør hovedkjøringen
på nytt og ikke frys. Claudes `claude/forutsetninger.md` og `claude/forslag.md` kan leses hele. Tilleggskjøringer i `gw17/claude/`, alle med
samme filer som `motor/`: `utvidet` (flere trygge bytter), `utvidet_uten_hvile`, `utvidet_hvile_r18`, `hvile_r17`, og med paret skadetest
`skadesim_utvidet` og `skadesim_uten_hvile` (kan fortsatt være under kjøring når du starter; ferdig når loggen med samme navn slutter med FERDIG).
</task>

<facts>
- Tropp (ID, salgspris): Trafford 385 5,1, Tzolakis 572 4,7; Gabriel 4 8,1, De Cuyper 115 5,5, Silva 566 5,2, O'Nien 539 3,9, Justin 332 4,5;
  Barnes 453 6,3, Ødegaard 15 6,7, Gibbs-White 480 8,0, Rudoni 183 5,0 (d, 75 %), Groß 124 6,0; Haaland 411 15,7, Isak 379 9,1, Barry 249 5,6.
  Bank 1,3. 1 gratisbytte (beregnet). Ingen chips før R20. Horisont R17–R19 (tre runder).
- **Haaland-hvile:** Maresca sa 23. des at Haaland må hvile en gang i julen, uten å si når. Claudes antakelse: faktor 0,93 / 0,65 / 0,92 i
  R17 / R18 / R19 (`claude/minutter_overstyring.csv`). Dette er skjønn, ikke data.
- **Poengfilene:** botens data manglet CHE–AVL, så Claude kjørte botens uendrede kode i en isolert kopi 24. des og la filene i `motor/input/`.
- Kjøpskandidater: Calvert-Lewin 346 (LEE, 6,5), N. Jackson 166 (AVL, 7,0), Gomez 127 (BHA, 5,1), Muharemović 334 (LEE, 5,5),
  Branthwaite 230 (EVE, 5,5), Thomas 173 (COV, 3,9).
- Resultat mot rull over R17–R19 (codex / repo_hybrid, blanding), `claude/utvidet/alternativer_felles.csv`:
  Isak → Calvert-Lewin −0,61 / +3,95, +1,67 (X); Justin → Muharemović −0,12 / +1,93, +0,90; Justin → Branthwaite +0,02 / +1,03, +0,53 (R);
  O'Nien → Thomas +0,35 / +0,67, +0,51; Barry → Calvert-Lewin +0,08 / +0,73, +0,41; Rudoni → Gomez +0,08 / +0,51, +0,30.
  Uten Haaland-hvile: X −0,87 / +2,99, +1,06; Branthwaite −0,02 / +0,99; O'Nien → Thomas +0,33 / +0,54, +0,44.
- **Beslutningsregel:** X = høyeste blanding (50/50), med den parede skadetesten. R = beste plan som ikke er dårligere enn rull (A) i noe
  poengsett. Velg R i stedet for X bare når poengsettene er uenige om fortegnet på X − R **og** blandingsfordelen er mindre enn S = største
  fall i totalen til X eller R i ett poengsett når gratisbyttene øker med én (`ft_folsomhet.csv`), men minst 1,0.
- **Ødegaard-regelen** (Simens): 15 selges bare når planen er mer enn 3 poeng bedre i begge poengsett. `"behold": [15]` er satt.
- Tydelige skjevheter (R8–R16, faktisk − forventet per kamp): codex DEF < 5,0 +0,23, MID < 5,0 +0,43, MID 5,0–7,4 +0,37, FWD 5,0–7,4 +0,50;
  repo_hybrid MID 7,5–9,9 −0,96. Bare som uttalt følsomhet, ikke i modellen.
</facts>

<budget>
Mål: under 1 million input-tokens, høyst ca. 18 kall. Hele samtalen sendes på nytt i hvert kall.
- Ikke les motorkoden (`samarbeid/motor/*.py`), uendret siden `43d9963` og kontrollert. Utdatafilene: `sed -n '102,120p' samarbeid/motor/README.md`.
  Les kode bare når noe feiler, høyst ca. 80 linjer.
- Ikke les `RUTINE.md`, `grunnlag.md` eller tidligere ukers filer. Ikke `cat` filer over ca. 60 linjer; bruk små Python-utdrag. Under 8 000 tegn per kall.
- Det finnes ingen `AGENTS.md`. Ikke list hele mapper. Samle kommandoer i ett kall.
- Egne kjøringer (ca. 20 s hver uten skadesimulering, inntil tre parallelt):
  ```bash
  export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1
  python - > samarbeid/gw17/codex/<navn>.log 2>&1 <<'PY'
  import sys, json, copy; sys.path.insert(0, 'samarbeid/motor'); import kjor
  o = copy.deepcopy(json.load(open('samarbeid/gw17/motor/oppsett.json'))); o['skadesim']['trekk'] = 0  # endre o her
  # o['overstyringer'] = 'claude/minutter_uten_hvile.csv'   # stien er relativ til ukemappen
  kjor.kjor('samarbeid/gw17', ut='samarbeid/gw17/codex/<navn>', oppsett=o)
  PY
  tail -n 5 samarbeid/gw17/codex/<navn>.log
  ```
- Skriv `codex/kontroll.md` tidlig og oppdater den underveis.
</budget>

<required_checks>
1. `motor/kontroll.json`: status, gjenregningsavvik, inndatahasher.
2. Gjenregn A og X fra `motor/planer.json` og `motor/spillerpoeng.csv`, R17 og horisont.
3. Nivået til Haaland, B.Fernandes, Gibbs-White, Isak og Calvert-Lewin i begge sett mot observert snitt per kamp og rå repo-xP.
4. Kjøpsuniverset i planene: ingen status u/n/i/s/0 %, benk med p_start ≥ 0,5.
5. Søksdekning: finnes et enkeltbytte som ikke er dårligere enn rull i noe sett og har høyere blanding enn Justin → Branthwaite?
   Prøv særlig bytter for O'Nien, Justin, Rudoni, Barry og keeper innenfor budsjettet. Det kan snu regelen (X må slå R med minst S).
6. **Hovedspørsmålet:** er Isak → Calvert-Lewin riktig? Hvor kommer +3,95 i repo_hybrid fra: Calvert-Lewin selv, eller pengene (planen kjøper
   B.Fernandes for Gibbs-White i R18 og bytter tilbake i R19)? Er de senere byttene realistiske? Hvor følsom er gevinsten for Haaland-hvilen?
   Test helst også med Isak/Calvert-Lewin og fast lag uten senere bytter (sum fra `spillerpoeng.csv`).
7. Beslutningsregelen: X, R og S med tall, deterministisk og med skadetesten, med og uten Haaland-hvile. Hva velger regelen?
8. Kaptein og vise i R17 for rull og X (`motor/kapteiner.csv`), gitt at Haaland har ca. 12 % sjanse for ikke å spille.
</required_checks>

<action_safety>
Skriv bare i `samarbeid/gw17/codex/`. Ikke endre noe annet i repoet. Ikke commit. Ikke installer pakker. Ingen nettverkstilgang nødvendig.
Ingen endringer på FPL-kontoen.
</action_safety>

<deliverables>
`codex/kontroll.md` på norsk: øverst høyst ti linjer med anbefalt handling, enig/uenig i X, kaptein og vise og tallene som avgjør.
Deretter punkt 1–8. Skill mellom verifiserte data, modellresultater og antakelser; tallpar er codex / repo_hybrid.
</deliverables>

<completeness_contract>
Ferdig når alle åtte punktene er dekket og hvert tall kan spores til en fil. Mangler noe, skriv hva og hvorfor.
</completeness_contract>
