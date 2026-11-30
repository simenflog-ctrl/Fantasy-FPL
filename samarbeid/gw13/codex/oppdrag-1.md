<task>
Du er Codex og jobber sammen med Claude om ett virkelig Fantasy Premier League-lag (ID 7089878, sesong 2026/27).
Målet er høyest mulig forventet totalpoengsum resten av sesongen. Neste frist er runde 13 (midtukerunde), tirsdag 2026-12-01 18:30 UTC.
R14-fristen er lørdag 5. des 11:00 UTC. Claude har ansvar for lagnyheter, skader og spilletid. Du har ansvar for beregningene og kontrollen.

Fra denne uken regnes uken med ukemotoren `samarbeid/motor/` (bruksanvisning i `samarbeid/motor/README.md`; du kontrollerte den
23. nov i `samarbeid/modell/codex/motorkontroll.md`). Arbeidsmappe: `samarbeid/gw13/` på `main`. Les først `grunnlag.md`,
`claude/forutsetninger.md`, `samarbeid/gw12/beslutning.md` og `samarbeid/gw12/codex/kontroll.md`.

Claudes oppsett står i `gw13/motor/oppsett.json`, minuttoverstyringene i `gw13/claude/minutter_overstyring.csv`, og repoets poengfiler
er frosset i `gw13/motor/input/`. Botens mandagskjøring hadde ikke kommet 30. nov 11:00 UTC, så filene er bygget lokalt med
repoets egen kode (`src/fetch.py` → `optimize.py`, samme rekkefølge som GitHub-boten) i en separat arbeidskopi, fra et API-uttrekk
30. nov 10:58 UTC som er identisk med `gw13/data/bootstrap.json` for alle 675 spillere. Lokalt miljø gjenskaper botens 28. nov-tall
til 1,5e-5. Se `oppgaver.md`. Ikke frys på nytt.

Kjør motoren: `python samarbeid/motor/kjor.py samarbeid/gw13` (ca. 15 min med skadesimulering). Kontroller deretter resultatet.
Kvoten din har sluppet opp midt i arbeidet flere ganger. Skriv `codex/kontroll.md` tidlig og oppdater den underveis.
</task>

<facts>
Verifisert fra API-et 30. nov 07:42 UTC:
- Tropp etter R12 (bank £0,1m): Trafford, Tzolakis; Gabriel, De Cuyper, Bogle, Justin, Van Hecke; Mbeumo, Groß, Tavernier, Ødegaard, Rudoni;
  Haaland, Barry, Isak. LEE har tre (Trafford, Bogle, Justin).
- Bogle (330) er utestengt i R13 (status `s`, 0 %). Overstyringen gjør ham tilgjengelig R14–R19.
- Mbeumo (427): 21 min som starter i R11, innbytter 45 min i R12. Overstyring R13 p_start 0,6 / 55 min, R14–R15 0,8 / 70 min.
- Gratisbytter: antatt 2 (1–3 mulig). Bare Free Hit 1 igjen (R14–R19; FH i inneværende runde er ikke bygget). BB er brukt.
- Ingen blanke eller doble runder i horisonten. R12 er spilt, men ikke offisielt `data_checked`.
- Nye flagg: Rice 75 %, Vuskovic 75 %, Le Fée 25 %, Maguire utestengt til 5. des.
</facts>

<required_checks>
1. Status og avvik i `motor/kontroll.json`.
2. Gjenregn minst én plan fra `motor/planer.json` og `motor/spillerpoeng.csv` (helst valgt handling mot A).
3. Toppspillernes nivå (Haaland, Fernandes, Isak, Rogers) mot observert snitt og repoets xP.
4. Kjøpsuniverset: ingen status `u`/`n`/`i`/`s`/0 %, benkespillere med p_start ≥ 0,5.
5. Har søket oversett åpenbare kandidater? Vurder minst: spare, 1 FT, 2 FT, ett poengtrekk, og FH-runde (R14–R19).
6. Claudes alternativer (Claude_P, Claude_P2, Claude_P3) i `motor/alternativer_felles.csv`, mot A og mot søkets beste, i begge poengsett.
7. Test egne alternativer med motoren (`kjor.kjor(uke, ut='samarbeid/gw13/codex/<navn>', oppsett=...)` fra Python), ikke med egne modellskript.
   Ta med en plan som selger Ødegaard (regel: bare ved > 3 poeng i begge poengsett over horisonten).
8. Er rutenettets beste FH-runde en annen enn `fh_start` (15)? Kjør i så fall motoren på nytt i `codex/` med `fh_start` lik den og rapporter.
9. Kaptein og visekaptein for R13 (`motor/kapteiner.csv`), med følsomhet for skjevhetene i `samarbeid/kalibrering/oversikt.md`
   (codex: MID < 5,0 +0,63, MID 5,0–7,4 +0,44, MID 7,5–9,9 −0,93, FWD 5,0–7,4 +0,70; repo: MID 7,5–9,9 −1,40). Merk det som følsomhetstest.
</required_checks>

<action_safety>
Skriv bare i `samarbeid/gw13/codex/` og la motoren skrive i `samarbeid/gw13/motor/` (bare kjøringen med Claudes oppsett).
Ikke endre `samarbeid/motor/` (motorkoden rettes ikke midt i en runde; skriv feil i kontroll.md). Ikke endre `src/`, `data/`,
`config/`, `tests/` eller andre uker. Ikke commit. Ikke installer pakker. Ingen nettverkstilgang nødvendig.
Bruk Anaconda: `export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1`.
</action_safety>

<deliverables>
1. `motor/`-utdata fra kjøringen med Claudes oppsett.
2. `codex/kontroll.md` på norsk: punktene over, anbefalt handling for R13 (inn/ut, ellever, kaptein, vise, benk), FH-runde,
   følsomhet for antall gratisbytter, og skille mellom verifiserte data, modellresultater og antakelser.
3. Eventuelle egne motorkjøringer i undermapper av `codex/`.
</deliverables>

<completeness_contract>
Arbeidet er ferdig først når `motor/kontroll.json` finnes med status, `codex/kontroll.md` dekker alle ni punktene, og hvert tall
i kontroll.md kan spores til en fil. Mangler noe, skriv hva som mangler og hvorfor.
</completeness_contract>
