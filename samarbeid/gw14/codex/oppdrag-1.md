<task>
Du er Codex og jobber sammen med Claude om ett virkelig Fantasy Premier League-lag (ID 7089878, sesong 2026/27).
Målet er høyest mulig forventet totalpoengsum resten av sesongen. Neste frist er runde 14, lørdag 2026-12-05 11:00 UTC.
Claude har ansvar for lagnyheter, skader og spilletid. Du har ansvar for beregningene og kontrollen.

Arbeidsmappe: `samarbeid/gw14/` på `main`. Les først `grunnlag.md`, `claude/forutsetninger.md`, `claude/forslag.md`,
`samarbeid/gw13/beslutning.md` og `samarbeid/gw13/codex/kontroll.md`. Ukemotoren er `samarbeid/motor/` (README der).
Claudes oppsett: `gw14/motor/oppsett.json`; overstyringer: `gw14/claude/minutter_overstyring.csv`; repoets poengfiler er frosset i
`gw14/motor/input/` (botens kjøring 4. des). Ikke frys på nytt.

Kjør motoren: `python samarbeid/motor/kjor.py samarbeid/gw14` (ca. 10–15 min med skadesimulering). Kontroller resultatet.
Kvoten din har sluppet opp midt i arbeidet flere ganger. Skriv `codex/kontroll.md` tidlig og oppdater den underveis.
</task>

<facts>
Verifisert fra API-et 4. des 08:51 UTC:
- Tropp etter R13 (bank £1,5m): Tzolakis, Trafford; Gabriel, Van Hecke, Silva, De Cuyper, Justin; Barnes, Groß, Tavernier, Rudoni, Ødegaard;
  Haaland, Barry, Isak. Alle status `a`, ingen nyheter.
- Gratisbytter: antatt 1 (2 mulig). Bare Free Hit 1 igjen (R14–R19). BB, WC og TC er brukt.
- Ingen blanke eller doble runder i horisonten. R13 er spilt (`finished_provisional`), ikke `data_checked`.
- R13: Tavernier innbytter 28 min; Van Hecke og Justin byttet ut ved pause, uten flagg.
</facts>

<required_checks>
1. Status og avvik i `motor/kontroll.json`.
2. Gjenregn minst én plan fra `motor/planer.json` og `motor/spillerpoeng.csv` (helst søkets beste mot A).
3. Toppspillernes nivå (Haaland, B.Fernandes, Isak, Gibbs-White) mot observert snitt og repoets xP.
4. Kjøpsuniverset: ingen status `u`/`n`/`i`/`s`/0 %, benkespillere med p_start ≥ 0,5.
5. Har søket oversett åpenbare kandidater? Vurder minst: spare, 1 FT, ett poengtrekk (2 bytter), og FH-runde (R15–R19).
6. Claudes alternativer (Claude_P, Claude_P2, Claude_P3) i `motor/alternativer_felles.csv`, mot A og mot søkets beste, i begge poengsett.
7. Test egne alternativer med motoren (`kjor.kjor(uke, ut='samarbeid/gw14/codex/<navn>', oppsett=...)` fra Python), ikke egne modellskript.
   Ødegaard-regelen: salg bare ved > 3 poeng i begge poengsett over horisonten mot beste plan som beholder ham.
8. Er rutenettets beste FH-runde en annen enn `fh_start` (18)? Kjør i så fall motoren på nytt i `codex/` med `fh_start` lik den og rapporter.
9. **Free Hit nå (R14), tilleggsberegning.** `main`-motoren kan ikke regne FH i inneværende runde. Grenen
   `claude/xenodochial-swartz-6de304` har det (din kontroll 1. des), sjekket ut i arbeidskopien
   `.claude/worktrees/xenodochial-swartz-6de304/`. Importer motoren derfra (sett `sys.path` til den arbeidskopiens `samarbeid/motor`),
   kjør den på ukens data i `samarbeid/gw14` med samme oppsett, men `"FH": [14, 15, 16, 17, 18, 19]`, og skriv til `samarbeid/gw14/codex/fh_naa/`.
   Rapporter `A_FH14` mot A og mot søkets beste plan (begge poengsett, horisont og R14, og skadetesten), og om alle andre tall er like
   main-kjøringen. Ikke endre noe i arbeidskopien, og ikke flett eller commit.
10. Kaptein og visekaptein for R14 (`motor/kapteiner.csv`), med følsomhet for skjevhetene i `samarbeid/kalibrering/oversikt.md`
   (codex: MID < 5,0 +0,48, MID 5,0–7,4 +0,40; repo: MID 7,5–9,9 −1,16, topp ti −1,22). Merk det som følsomhetstest.
</required_checks>

<action_safety>
Skriv bare i `samarbeid/gw14/codex/` og la motoren skrive i `samarbeid/gw14/motor/` (bare kjøringen med Claudes oppsett).
Ikke endre `samarbeid/motor/` eller grenens arbeidskopi (feil skrives i kontroll.md). Ikke endre `src/`, `data/`,
`config/`, `tests/` eller andre uker. Ikke commit. Ikke installer pakker. Ingen nettverkstilgang nødvendig.
Bruk Anaconda: `export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1`.
</action_safety>

<deliverables>
1. `motor/`-utdata fra kjøringen med Claudes oppsett.
2. `codex/kontroll.md` på norsk: punktene over, anbefalt handling for R14 (inn/ut, ellever, kaptein, vise, benk), FH-runde (inkludert FH14),
   følsomhet for antall gratisbytter (1 og 2), og skille mellom verifiserte data, modellresultater og antakelser.
3. Egne motorkjøringer i undermapper av `codex/`.
</deliverables>

<completeness_contract>
Arbeidet er ferdig først når `motor/kontroll.json` finnes med status, `codex/kontroll.md` dekker alle ti punktene, og hvert tall
i kontroll.md kan spores til en fil. Mangler noe, skriv hva som mangler og hvorfor.
</completeness_contract>
