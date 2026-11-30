<task>
Runde 2 av kontrollen for FPL-lag 7089878, runde 13 (frist tirsdag 2026-12-01 18:30 UTC). Du nådde bruksgrensen ca. 11:08 UTC
30. nov, før skadesimuleringene var lest og kontrollen var ferdig. Les først din egen `samarbeid/gw13/codex/kontroll.md`, deretter
Claudes kritikk `samarbeid/gw13/claude/kritikk.md`.

Det som har skjedd siden:
- Hovedkjøringen din (`fh_start` 15) ble ferdig 12:09 UTC (status OK, skadesimulering kjørt). Den er kopiert uendret til
  `gw13/claude/motor_fh15/`.
- Claude har kjørt motoren på nytt i `gw13/motor/` med `fh_start` 18 (rutinen, steg 4) og dine alternativer lagt til i
  `motor/oppsett.json` (`Codex_Barnes_Silva`, `Codex_Enkel_GW`, `Codex_Barnes`, `Selg_Odegaard`), med skadesimulering.
  Henvisninger til `../motor/` i kontroll.md gjelder nå denne kjøringen; den gamle står i `../claude/motor_fh15/`.
- Kortlistens skadesimulering (`codex/kortliste_skadesim/`) ble ferdig: Behold_Odegaard (= Barnes/Silva) mot A +3,01 i blandingen
  ved 1 % og +2,66 ved 2 %, positiv i begge poengsett.
- Claude har testet sin Mbeumo-antakelse (`claude/sens_mbeumo_frisk/`) og kalibreringsskjevhetene på plantotalene
  (`claude/kalibreringsfolsomhet.py`). Begge støtter Barnes/Silva.

Claude er enig i anbefalingen din (Bogle, Mbeumo → Barnes, Silva; kaptein Haaland, vise Tavernier; Ødegaard beholdes), og foreslår
Mbeumo → Barnes i stedet for Mbeumo → Gibbs-White hvis Simen bare har ett gratisbytte (se kritikk punkt 5). Finn feil i dette.
</task>

<facts>
- Fersk `bootstrap-static` 30. nov 12:12 UTC (Claudes kladd, ikke i repoet): ingen nye flagg siden 07:42 UTC. Netto overganger denne
  runden: Gibbs-White +137 000, Mbeumo −131 000, Barnes +108 000, Silva +4 800. Neste prisjustering 1. des 00:00 UTC (den eneste
  før fristen). Mbeumo → Gibbs-White koster nøyaktig salg 7,7 + bank 0,1 = 7,8 og går ikke opp hvis en av prisene endres.
- Bogle → Silva alene går ikke opp (bank 0,1 + 4,8 − 5,1 = −0,2).
- Gratisbytter er fortsatt antatt 2 (1–3 mulig).
</facts>

<required_checks>
1. Status, avvik og `parvise.csv` i den nye `../motor/` (fh_start 18): C mot A, Selg_Odegaard, Codex_Barnes og Codex_Enkel_GW i begge
   poengsett og blandingen, ved 1 % og 2 %. Er tallene for felles planer de samme som i `fh18_egne/` og kortlisten?
2. Claudes faste tropp-kontroll (kritikk punkt 2: C mot A +2,41 / +2,43 over R13–R17 uten senere bytter, enkel beregning uten
   autobytter). Gjenta den med motorens egne funksjoner (eksakte autobytter i `lag.py`, ingen endring i motorkoden) for A, C,
   Codex_Barnes og Codex_Enkel_GW, R13–R17, begge poengsett.
3. Kalibreringsfølsomhet for byttevalget, ikke bare kapteinen: kontroller `claude/kalibreringsfolsomhet.py` (additive skjevheter på
   motorens eierbaner). Er metoden rimelig, og er det feil i klassene eller vektene? Merk det som følsomhetstest.
4. Valget ved 1 FT: Mbeumo → Barnes eller Mbeumo → Gibbs-White, med `../motor/ft_folsomhet.csv`, punkt 3 og prisrisikoen.
   Og ved 3 FT: C (spar to til R14) eller noe annet som beholder Ødegaard?
5. Mbeumo-følsomheten i `claude/sens_mbeumo_frisk/`: innvendinger?
6. Ellever, benk (rekkefølge), kaptein og vise for anbefalt plan i R13 fra `../motor/planer.json` (felles C, R13).
7. Reserve hvis Barnes eller Silva meldes ute før Simen har gjort byttene (tirsdagens nyheter): beste lovlige erstatning med
   samme salg (Bogle, Mbeumo), eller ett av byttene alene. Bruk motoren, gjerne uten skadesimulering.
8. Alt annet du mener er feil eller mangler før Claude tar beslutningen.
</required_checks>

<action_safety>
Skriv bare i `samarbeid/gw13/codex/`. Ikke endre `samarbeid/motor/`, `gw13/motor/` (ikke kjør motoren mot `gw13/motor/`; bruk
`kjor.kjor(uke, ut='samarbeid/gw13/codex/<navn>', oppsett=...)` for egne kjøringer), `gw13/claude/`, `src/`, `data/`, `config/`,
`tests/` eller andre uker. Ikke commit. Ikke installer pakker. Ingen nettverkstilgang nødvendig.
Bruk Anaconda: `export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1`.
</action_safety>

<deliverables>
`codex/kontroll.md` oppdatert: status øverst, henvisningene rettet (ny `../motor/`, gammel `../claude/motor_fh15/`), og et nytt
avsnitt «Runde 2» med svar på punkt 1–8 og din endelige anbefaling for 1, 2 og 3 gratisbytter (inn/ut, bank, ellever, benk,
kaptein, vise). Skill mellom verifiserte data, modellresultater og antakelser.
</deliverables>

<completeness_contract>
Ferdig når «Runde 2» dekker alle åtte punktene og hvert tall kan spores til en fil. Kvoten din kan ta slutt igjen: skriv avsnittet
tidlig og oppdater det underveis. Mangler noe, skriv hva og hvorfor.
</completeness_contract>
