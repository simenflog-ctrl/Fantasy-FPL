<task>
Runde 2 for R14 (frist lørdag 5. des 11:00 UTC; prisjustering 5. des 00:00 UTC). Dette er en **ny tråd**: du husker ikke runde 1.
Du ble stoppet av bruksgrensen 09:04 UTC før `codex/kontroll.md` var ferdig. Alle motorkjøringene dine ble likevel ferdige
(status OK i `motor/`, `codex/fh_naa/`, `codex/behold_skade_ft1/`, `codex/behold_skade_ft2/`, `codex/behold_odegaard*/`, `codex/egne/`,
`codex/fh15/`). Ikke kjør dem på nytt.

Les først, hele (de er korte): `samarbeid/gw14/codex/oppdrag-1.md` (fakta og de ti punktene), din egen `samarbeid/gw14/codex/kontroll.md`
og `samarbeid/gw14/claude/kritikk.md`. Les ikke andre filer i sin helhet (se `<budget>`).

Claudes foreløpige beslutning er Free Hit i R14 (A_FH14) med kaptein B.Fernandes og vise Haaland. Kritiser den og test innvendingene med
motoren (main eller grenens arbeidskopi `.claude/worktrees/xenodochial-swartz-6de304/samarbeid/motor`), aldri med egne modellskript.
</task>

<budget>
Kvoten din tok slutt i både R13 og R14, fordi hvert oppdrag brukte over 2 millioner input-tokens: hele samtalen sendes på nytt i hvert
kall, og du leste ca. 220 000 tegn per oppdrag (mest motorkode og forrige ukes filer). Mål for denne runden: under 1 million.
- Ikke les motorkoden. Main-motoren er uendret siden commit `baa0ac8` og grenens siden `43d9963`, og du har kontrollert begge.
  Utdatafilene er beskrevet i `sed -n '70,95p' samarbeid/motor/README.md`, oppsettnøklene i
  `sed -n '21,47p' .claude/worktrees/xenodochial-swartz-6de304/samarbeid/motor/README.md`. Les kode bare når en kjøring feiler eller et
  tall ikke stemmer, og da bare den aktuelle funksjonen (`rg -n` og `sed -n`, høyst ca. 80 linjer).
- Dine egne skript i `codex/` kan brukes. Les bare de første linjene (`head -20`), ikke hele filene (`bygg_rapport.py` er 20 000 tegn).
- Ikke `cat` hele CSV-, JSON- eller MD-filer over ca. 60 linjer. Bruk `head -1` for kolonnene og et lite Python-utdrag som skriver bare
  radene og kolonnene som trengs. Hvert kall bør gi under ca. 8 000 tegn. Bruk de ferdige oppsummeringene (`codex/*_sammenligning.csv`,
  `codex/*_gjenregning_total.csv`, `codex/*_kaptein_folsomhet.csv`, `codex/samsvar.json`) før rådata.
- Egne kjøringer: legg oppsettet i `codex/<navn>/oppsett.json` (kopi av `codex/fh_naa/oppsett.json` med endringen) og kjør
  `python samarbeid/gw14/codex/kjor_variant.py <navn> --gren > samarbeid/gw14/codex/<navn>.log 2>&1; tail -n 5 samarbeid/gw14/codex/<navn>.log`
  (uten `--gren` for main-motoren).
- Samle kommandoer i ett kall, og vent på lange kjøringer med få, lange kall. Skriv `codex/kontroll.md` tidlig og oppdater den underveis.
</budget>

<required_checks>
1. Fullfør `codex/kontroll.md` for alle ti punktene i `codex/oppdrag-1.md`.
2. Svar på punkt 1–5 i `claude/kritikk.md`. For punkt 2 (prisstigning): kjør Free Hit nå med `bank` 1,4 og 1,1 i stedet for 1,5, som om
   én eller alle fire av Hill, Calvert-Lewin, Gibbs-White og Muharemović stiger 0,1 før Free Hit aktiveres. Oppgi beste FH14-lag, endringene
   mot A_FH14 og R14-poeng i begge poengsett. Skadesimuleringen trengs ikke i disse kjøringene.
3. Si tydelig om du er enig eller uenig i FH14 og i kapteinsvalget, med tallene som avgjør det.
</required_checks>

<action_safety>
Skriv bare i `samarbeid/gw14/codex/`. Ikke endre `samarbeid/motor/`, grenens arbeidskopi, `src/`, `data/`, `config/`, `tests/` eller andre
uker. Ikke commit. Ikke installer pakker. Bruk Anaconda: `export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1`.
</action_safety>

<deliverables>
`codex/kontroll.md` ferdig, med en egen seksjon «Runde 2» som svarer på kritikken. Øverst i den: en kort oppsummering (høyst ti linjer)
med enig eller uenig i FH14 og kapteinen, og tallene som avgjør det. Eventuelle kjøringer i undermapper av `codex/`.
</deliverables>

<completeness_contract>
Ferdig når kontroll.md dekker alle ti punktene og alle fem innvendingene, og hvert tall kan spores til en fil. Mangler noe, skriv hva og hvorfor.
</completeness_contract>
