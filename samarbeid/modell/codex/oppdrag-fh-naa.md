<task>
Ny tråd. Kontroller uavhengig at ukemotoren regner **Free Hit i inneværende runde** («Free Hit nå») riktig, før den tas i bruk
i R14-analysen (frist lørdag 5. desember 11:00 UTC; analysen torsdag 3. eller fredag 4. desember). Claude har bygget det på
grenen `claude/xenodochial-swartz-6de304` (denne arbeidskopien), commit 1f9ce9b og senere. Grenen er ikke flettet til `main`.

Bakgrunn: Free Hit 1 er Simens eneste chip igjen og utløper etter R19. I R13 var R14 nesten like god FH-dato som R18
(`samarbeid/gw13/beslutning.md`, usikkerhet 4), men motoren kunne ikke regne Free Hit i runden som analyseres
(`samarbeid/modell/STATUS.md`, «Gjenstår» punkt 4).

Slik er det bygget (detaljer i `samarbeid/motor/README.md`, avsnittet «Free Hit nå», og `samarbeid/modell/fh-naa/rapport.md`):
- Står inneværende runde i `chips.FH`, regner motoren planen `A_FH<runde>`: eget Free Hit-lag for runden (`ny_tropp`, som ved
  FH senere, med heltallsforslagene for runden som ekstra frø), deretter tilbake til dagens tropp med samme salgsverdier, bank
  og gratisbytter som før runden. Gratisbyttene står uendret gjennom FH-runden, slik motoren alltid har regnet FH senere.
- Bare planen uten faste bytter nå kan ha Free Hit nå (`Motor.fh_valg`). A–D4 regnes på beste FH-runde alle planene kan bruke
  (`res['fh']`); `fh_beste` er beste i hele rutenettet.
- `A_FH<runde>` står som eget alternativ i `alternativer_felles.csv`, `ft_folsomhet.csv` og skadesimuleringen, med chipdatoer
  per alternativ (`Motor.chipdatoer`); F_FH<runde> i `alternativer.csv`; ny fil `kapteiner_fh_naa.csv`.
- Påstand: å legge inneværende runde til i `chips.FH` endrer ingen tall for de andre planene.
</task>

<steps>
1. Les diffen: `git diff 5b517af..HEAD -- samarbeid/motor` (motor.py, skadesim.py, kjor.py, tester/test_fh_naa.py,
   tester/test_oppsett.py, tester/syntetisk.py, README.md). Se etter feil i logikken, særlig: `bane` når `fh == g0`
   (ingen transact, tilstanden etterpå), `fh_valg`, `lag_maler`/`MALER_NAA` og frøene i `ny_tropp`, rutenettet og valget av
   `fh` i `standardanalyse`, F-radene og reserverunden ved kollisjon, `chipdatoer` (felles BB i inneværende runde),
   `faste_planer`/`ft_folsomhet`/`skadesim.simuler` med chipdatoer per alternativ, og `kjor.kontroller_oppsett`.
2. FPL-reglene: vurder om modellen av Free Hit nå er riktig (laget går tilbake ved neste frist til slik det var ved starten av
   runden; byttene i runden er midlertidige; budsjett = salgsverdier + bank). Si tydelig hva som er verifisert og hva som er
   antakelse. Motorens regel om gratisbytter gjennom en FH-runde (uendret, ingen +1) gjelder alle FH-runder og er ikke
   verifisert; vurder hvor mye den betyr for sammenligningen Free Hit nå mot Free Hit senere, men ikke endre den.
3. Kjør standardtestene: `cd samarbeid/motor && python -m pytest tester -q -p no:cacheprovider` (gw10-rådataene ligger i
   `samarbeid/gw10/data/element_summary/` i denne arbeidskopien). Vurder om de nye testene i `tester/test_fh_naa.py` tester det
   de sier, og om noe viktig mangler.
4. Prøvekjøringene i `samarbeid/modell/fh-naa/` (Claude kjørte dem; regn ikke hele motoren på nytt med skadesimulering):
   - `a-gw13-fh13/`: det offisielle R13-oppsettet med R13 lagt til i `chips.FH`. Kontroller at alle tall for de andre planene er
     like den offisielle kjøringen i `samarbeid/gw13/motor/` (samme filnavn), og at bare rader for Free Hit nå er nye.
   - `b-r14-fra-gw13/`: en R14-framskriving fra R13-dataene (troppen etter R13-byttene Bogle → Silva og Mbeumo → Barnes, 1
     gratisbytte, bank 1,5, FH 14–19). Gjenregn `A_FH14` uavhengig fra `planer.json` og `spillerpoeng.csv` (vekter × poeng per
     runde, begge poengsett, minus trekk), kontroller at Free Hit-laget er lovlig (2/5/5/3, maks tre per klubb, kostnad innenfor
     salgsverdi + bank med salgspris for egne spillere og nåpris for andre, `salgspriser.json` og `samarbeid/gw13/data/bootstrap.json`),
     at R15 starter fra dagens tropp med 1 gratisbytte, og om tallene er rimelige mot `A` og de andre FH-datoene.
5. Skriv `samarbeid/modell/codex/fh-naa-kontroll.md`: funn (F1, F2, … med alvorlighet og forslag til retting; ikke rett koden
   selv), svar på punkt 1–4, og dom på første linje under overskriften: «klar til bruk fra R14», «klar etter disse rettingene: …»
   eller «ikke klar». Skriv rapporten på nytt etter hvert punkt, så ingenting går tapt hvis du stopper.
</steps>

<action_safety>
Skriv bare i `samarbeid/modell/codex/` (kontrollskript som `fh_naa_*.py`, data og logger under
`samarbeid/modell/codex/motorkontroll-data/fh-naa/`). Ikke endre `samarbeid/motor/`, `src/`, `data/`, `samarbeid/gw*/`,
`samarbeid/modell/fh-naa/` eller andre filer, og ikke commit. Skriv aldri i hovedmappen
`/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/` (lese er greit). Ingen nettverk. Ingen endringer på FPL-kontoen.
Anaconda: `export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1`. Ikke to tunge jobber samtidig.
Trenger du en motorkjøring, bruk den syntetiske ligaen (`samarbeid/motor/tester/syntetisk.py`) eller `uten_skadesim=True`.
</action_safety>

<deliverables>
`samarbeid/modell/codex/fh-naa-kontroll.md` med dom, funn og svar på punkt 1–4. Eventuelle kontrollskript i samme mappe.
</deliverables>

<completeness_contract>
Må du stoppe før punkt 5, skriv i rapporten hvilket punkt du nådde og hva som gjenstår, og oppgi tidspunktet bruksgrensen
nullstilles hvis du får vite det.
</completeness_contract>
