<task>
Ny tråd. Kontroller uavhengig at ukemotoren regner **Wildcard (WC)** og **Triple Captain (TC)** riktig, før den tas i bruk i
ukeanalysen for runde 20 (starter mandag 4. januar 2027 kl. 07:40 norsk tid, frist 5. januar 18:00 UTC). Claude har bygget det på grenen
`wc-tc-r20` (denne arbeidskopien). Grenen er ikke flettet til `main`. Målet er å finne feil, ikke å bekrefte.
</task>

<facts>
- Fra runde 20 har laget et nytt chipsett: WC, FH, BB og TC, én av hver, gyldig R20-R38, høyst én chip per runde (FPL-API-et).
- WC: rundens bytter er frie og varige, budsjett = salgsverdi av egne + bank. FH: eget lag for én runde, deretter tilbake. En runde med
  WC eller FH gir ikke +1 gratisbytte; antallet står uendret til neste runde (sjekket empirisk 8. des). Ellers +1 per runde, høyst 5.
  TC: kapteinen teller tre ganger; visekapteinen arver hvis kapteinen ikke spiller. Bytter ut over gratisbyttene koster 4 poeng.
- BB og TC endrer ikke byttene i motoren, så én bane (`Motor.bane`) gir totalen for alle BB- og TC-runder. WC og FH endrer banen.
- WC nå er banens starttropp (`A_WC20`); WC senere bygges av `Motor.wc_tropp` inne i banen. `chips.Kalender` velger beste lovlige
  kombinasjon av de fire chipsene. «Ikke brukt» i horisonten er et eget alternativ for hver chip i `chipvalg.csv`.
- Poengformlene er uendret. Oppsett uten WC og TC gir byte-like filer mot `main` (commit fa8168b) i fire kjøringer (Claudes kontroll).
- Prøvekjøring av R20 på gw19-dataene: `samarbeid/modell/wc-tc/r20-fra-gw19/`. Troppen er gw19-troppen med Rudoni (183) byttet ut med
  Szoboszlai (368), 2 gratisbytter, bank 1,9. Salgspriser: `salgspriser.json` i samme mappe. Nåpris, posisjon og klubb:
  `samarbeid/gw19/data/bootstrap.json`. `planer.json` -> `felles` -> `planer` har per runde tropp, permanent, elleve, benk
  [keeper, 1, 2, 3], kaptein, visekaptein, vekter, tc_vekter, bb_vekter, poeng [codex, repo_hybrid], bank, FT_for, FT_etter, trekk.
  Kjøringen er fra commit 12201e6. Etterpå er bare alternativet `<A-D4>_uten_WC` (Wildcard spart) lagt til i `kjor.py`, så det mangler
  i filene. Alternativet `Claude_Jackson` er feilmerket: spiller 138 er Kostoulas. Ingen av delene er funn.
</facts>

<budget>
- Mål: under 1 million input-tokens. Hvert kall bør gi under ca. 8 000 tegn. Det finnes ingen `AGENTS.md`; ikke let etter den, og ikke
  list hele mapper. Ikke `cat` CSV- eller JSON-filer; bruk korte Python-utdrag som skriver bare det du trenger.
- Koden du skal lese, er diffen mot `main`, én fil om gangen: `git diff fa8168b..HEAD -- samarbeid/motor/motor.py` (og `chips.py`,
  `kjor.py`, `skadesim.py`, `lag.py`). Les ikke resten av motoren; den er uendret og kontrollert av deg i november og desember.
- Skriv rapporten etter hvert punkt, så ingenting går tapt hvis du stopper.
</budget>

<required_checks>
1. Regnskap fra filene, uten å importere motoren: for `A`, `felles_beste` (se `kontroll.json`) og `A_WC20` i prøvekjøringen, spill
   planen runde for runde: lovlig tropp (2/5/5/3, maks tre per klubb), budsjett og bank i tideler, gratisbytter (uendret gjennom WC og FH),
   trekk, og poeng = sum(vekt x spillerpoeng) - trekk, med `bb_vekter` i BB-runden og `tc_vekter` i TC-runden. Sammenlign med
   `alternativer_felles.csv` i begge poengsett. Toleranse 0,0005 (spillerpoeng.csv er avrundet til seks desimaler).
2. Les diffen og let etter logiske feil, særlig: `bane` når `wc == g0` og når WC kommer senere (gratisbytter, trekk, salgsverdier, hva
   byttepolitikken ser før runden), `wc_tropp`/`tilpass`/`lag_wc_maler`, `velg_bb_tc`, `total`, `alternativ`; i `chips.py`: `beste_par`, `beste`,
   `handlinger_for`, `datoer`, `chipvalg`; i `kjor.py`: `kontroller_oppsett`, `kontroller_chipdatoer`, `kontroller_brukte_chips`.
3. Er sammenligningen «WC nå» mot «WC senere» rettferdig (samme byttepolitikk, samme datoer for de andre chipsene, like god
   leting etter tropp)? Hva må leseren vite for ikke å misforstå `chipvalg.csv`?
4. Prøv å få den til å regne feil på den syntetiske ligaen (`samarbeid/motor/tester/syntetisk.py`, H = 4): bare én ledig runde for to
   chips, bare WC nå igjen, TC sammen med trekk, `felles_chip` med null, egne alternativer med `chips`.
5. Skriv dommen.
</required_checks>

<action_safety>
Skriv bare i `samarbeid/modell/codex/` (rapporten og skript som `wc_tc_*.py`, logger under `motorkontroll-data/wc-tc/`). Ikke endre
`samarbeid/motor/`, `src/`, `data/`, `samarbeid/gw*/` eller andre filer, og ikke commit. Skriv aldri i hovedmappen
`/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/`. Ingen nettverk. Ingen endringer på FPL-kontoen.
Anaconda: `export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1`. Ikke kjør hele motoren på ekte data
(13 minutter); bruk den syntetiske ligaen.
</action_safety>

<deliverables>
`samarbeid/modell/codex/wc-tc-kontroll.md`: dom på første linje under overskriften («klar til bruk fra R20», «klar etter disse rettingene: …»
eller «ikke klar»), funn F1, F2, … med alvorlighet, reproduksjon og forslag til retting (ikke rett koden selv), og svar på punkt 1-4.
</deliverables>

<completeness_contract>
Må du stoppe, skriv hvilket punkt du nådde, hva som gjenstår, og når bruksgrensen nullstilles hvis du får vite det.
</completeness_contract>
