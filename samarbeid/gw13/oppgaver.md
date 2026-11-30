# Oppgaveliste runde 13

Felles liste for Claude og Codex. Hver oppgave har én eier. Første uke med ukemotoren (`samarbeid/motor/`).

**Filansvar:** Claude skriver i `claude/`, `motor/oppsett.json`, `grunnlag.md`, `oppgaver.md`, `beslutning.md`, `prognose/` og
`samarbeid/kalibrering/`. Codex skriver bare i `codex/`. Motoren skriver resten av `motor/`. `data/` ble fryst etter hentingen 30. nov 07:42 UTC.

| # | Eier | Oppgave | Leveranse | Status |
|---|---|---|---|---|
| 0–1 | Claude (agenten fpl-datagrunnlag) | Data, lagstatus, salgspriser; evaluering av R12 (foreløpig) og prognoseevaluering | `grunnlag.md`, `data/`, `claude/evaluering-forrige.md`, `kalibrering/` | Ferdig |
| 2 | Claude | Nyheter og minuttoverstyringer | `claude/forutsetninger.md`, `claude/minutter_overstyring.csv` | Ferdig |
| 3 | Claude | Eget forslag før motorens tall | `claude/forslag.md` | Ferdig |
| 4 | Claude | Oppsett og frys av repoets poengfiler | `motor/oppsett.json`, `motor/input/` | Ferdig (reserveløsning: lokalt bygget, se merknad) |
| 5 | Codex | Motorkjøring og kontroll | `motor/`, `codex/kontroll.md` | Ferdig nesten helt (Codex stoppet på bruksgrensen ca. 11:08 UTC; motorkjøringen ble ferdig av seg selv) |
| 6 | Claude | Ny motorkjøring med `fh_start` 18, følsomhetstester og kritikk | `motor/`, `claude/kritikk.md` | Ferdig |
| 7 | Codex | Runde 2 | `codex/oppdrag-2.md` → `codex/kontroll.md` | Nesten ferdig (bruksgrensen 20:16 UTC; reserveplanene lest av Claude fra filene) |
| 8 | Claude | Beslutning og prognose | `beslutning.md`, `prognose/` | Ferdig |

## Merknader

- **Motoren stoppet ved inndatakontrollen** (`uke.kontroller_input`): repoets `data/processed/player_matches.csv` er fra botens kjøring
  28. nov 15:09 UTC og mangler søndagskampene i R12 (280 spillere avviker fra `bootstrap.json`, f.eks. Gabriel 990 mot 1080 min).
  Dette er ikke en motorfeil: inndataene er for gamle. Botens mandagskjøring (cron 06:00 UTC) hadde ikke startet 07:55 UTC.
  Claude venter på den, fletter den inn, sletter den første frysingen i `motor/input/` (laget 07:5x UTC samme morgen, aldri brukt)
  og fryser på nytt. Kommer ikke botdataene i tide, brukes reserveløsningen.
- **Reserveløsning brukt (10:58–11:10 UTC): poengfilene er bygget lokalt.** Boten hadde fortsatt ikke kjørt 10:58 UTC (siste kjøring
  28. nov 15:08 UTC; de siste kjøringene har startet 9–12 timer for sent). I en separat arbeidskopi av `main` (git worktree i Claudes
  kladdemappe, ikke i repoet) ble botens steg kjørt i samme rekkefølge som `.github/workflows/data.yml`: `src/fetch.py` (API 10:58:39 UTC),
  `build_matches.py`, `team_strength.py`, `minutes.py`, `expected_points.py`, `optimize.py`. Repoets `data/` er ikke endret.
  Kontroller: (1) det nye API-uttrekket er identisk med `data/bootstrap.json` (07:42 UTC) i minutter, poeng og pris for alle 675 spillere;
  (2) `player_matches.csv` summerer til bootstrap for alle spillere (0 avvik; inndatakontrollen består); (3) det lokale miljøet
  (Anaconda, pandas 1.2.4, mot `pandas>=2.2` i boten) gjenskaper botens `expected_points.csv` fra 28. nov-dataene med største avvik 1,5e-5
  (bare radrekkefølgen ved like verdier er annerledes). Den ubrukte frysingen fra 07:5x UTC er slettet, og de to lokalt bygde filene
  er kopiert til `motor/input/` (SHA-256 `expected_points.csv` f3a7bfb0…, `player_matches.csv` e0e6fb98…). `kjor.py --frys` ble ikke
  brukt fordi den kopierer fra repoets `data/derived/`, som ikke skal endres. `--bare-poeng` går nå gjennom.
  Kommer botens kjøring senere, flettes den inn på `main` som vanlig, men denne ukens frysing står.
- **Codex nådde bruksgrensen ca. 11:08 UTC** («try again at 5:00 PM», lokal tid = 16:00 UTC), etter å ha startet motoren og skrevet en
  nesten ferdig `codex/kontroll.md`. Motorkjøringen (startet av Codex 11:00 UTC) gikk videre og ble ferdig 12:09 UTC med status OK.
  Den tok 4133 s, mye lenger enn ventet (ca. 15 min): to Codex-kjøringer gikk samtidig, og maskinen var trolig i dvale en stund.
- **Ny motorkjøring med `fh_start` 18** (rutinen, steg 4): rutenettets beste FH var R18, ikke R15. Claude endret `motor/oppsett.json`
  (`fh_start` 18, Codex' alternativer lagt til) og kjørte motoren på nytt i `motor/`. Første kjøring er kopiert uendret til
  `claude/motor_fh15/`. Ett forsøk stoppet på «Ikke råd til byttene» fordi Claude hadde lagt inn Bogle → Silva alene (0,2 for dyrt):
  en feil i Claudes oppsett, ikke i motoren; alternativet ble fjernet og motoren kjørt på nytt.
- **Motorpunkter til etter fristen** (rettes i egen økt på egen gren, ikke nå; funnet av Codex): (1) lagstyrken bruker bare kamper med
  `finished` (R1–R11), mens spillerdataene tar med R12, som bare er `finished_provisional`; (2) kjøpsuniverset slipper inn tvilsomme
  spillere med p_start 0,35–0,5 (Yirenkyi 0,43), mens rutinen krever ≥ 0,5 for benkespillere; (3) byttepolitikken håndhever ikke
  Ødegaard-regelen i senere runder (C-banen selger ham i R14 og kjøper ham tilbake i R16).

## Logg (UTC), 30. nov

- 07:41: Den planlagte oppgaven starter analysen. Fristen for R13 er 1. des 18:30 UTC (ca. 35 t). R12 er spilt, men ikke `finished`.
  `main` var ren; botens data fra 28. nov flettet inn uten konflikter. Codex-oppsettet er klart (`setup --json`).
- 07:42–07:48: Agenten fpl-datagrunnlag henter data og evaluerer R12 (foreløpig). Simen fulgte byttene, men valgte kaptein Haaland (+7).
  56 poeng, rank 351 635. Bogle utestengt i R13.
- 07:49: `forutsetninger.md`, `minutter_overstyring.csv` og `forslag.md` (Claude_P: Isak → N.Jackson, Mbeumo → Rogers) før motorens tall.
- 07:5x: `motor/oppsett.json`; frysing; `--bare-poeng` stopper på inndatakontrollen (se merknad).
- 10:58: Ny økt tar over. Boten har ikke kjørt; reserveløsningen brukes (se merknad). `codex/oppdrag-1.md` oppdatert med opphavet til `motor/input/`.
- 10:59: Codex startet med `codex/oppdrag-1.md` (`task --fresh --write`, modell fra `config.toml`). Motoren startet 11:00.
- ca. 11:08: Codex stoppet på bruksgrensen. Kontrollen dekker alle ni punktene foreløpig; skadesimuleringene var ikke lest.
- 12:09: Første motorkjøring ferdig (`fh_start` 15, status OK). Kopiert til `claude/motor_fh15/`.
- 12:12: Fersk `bootstrap-static` (bare til prissjekk, ikke fryst): ingen nye flagg siden 07:42.
- 12:13–12:30: Ny motorkjøring med `fh_start` 18 i `motor/` (`claude/motorkjoring_fh18.log`), følsomhet for Mbeumo
  (`claude/sens_mbeumo_frisk/`) og kalibreringsskjevheter (`claude/kalibreringsfolsomhet.py`), `claude/kritikk.md` og `codex/oppdrag-2.md`.
- 12:25: Ny motorkjøring ferdig (`fh_start` 18, status OK, 700 s, skadesimulering kjørt). Søkets valg C = Bogle, Mbeumo → Barnes, Silva.
- 12:25–17:48: Venter på Codex' kvote. Ventetimeren (`caffeinate -t`, satt til 16:00 UTC) gikk ikke av: maskinen sov, og tiden i dvale
  telles ikke. Claude oppdaget det først da Simen spurte om status 17:48 UTC. Lærdom: vent på klokkeslett, ikke på varighet.
- 17:49: Et kall til `codex-companion task --help` startet ved en feil en ny Codex-tråd med «--help» som oppdrag (skrivebeskyttet,
  ingen endringer). Kvoten var tilbake. Fordi den tråden nå er den siste, ble runde 2 gitt med `task --fresh` i stedet for
  `--resume-last`; `oppdrag-2.md` ber Codex lese sin egen `codex/kontroll.md` først (rutinens reserve).
- 17:50: Codex startet med `codex/oppdrag-2.md` (`task --fresh --write`).
- 17:50–20:16: Codex' runde 2. Punkt 1–6 og 8 skrevet inn i `codex/kontroll.md`; reservesøkene (punkt 7) ble ferdige, men Codex nådde
  bruksgrensen igjen 20:16 UTC («try again at 11:49 PM») før de var skrevet inn. Claude leste resultatene fra
  `codex/runde2_*_ute_*_finale.csv`. Maskinen ser ut til å ha sovet underveis.
- 20:20: Beslutning: Bogle → Silva, Mbeumo → Barnes; kaptein Haaland, vise Tavernier. Prognosen frosset (`prognose/prognose_R13.json`,
  `SHA256SUMS` med `motor/spillerpoeng.csv` og de lokalt bygde inndatafilene; `shasum -c` OK). Ingen tredje runde: Codex er ute til
  22:49 UTC, og Simen bør få svaret før prisjusteringen 1. des 00:00 UTC.

- 20:25: **Botens kjøring kom** (commit a7b46d3, API hentet 30. nov 18:57 UTC), etter at prognosen var frosset. Kontroll mot de lokalt
  bygde filene: `player_matches.csv` er identisk (samme SHA-256); `expected_points.csv` avviker bare for tre spillere med nye flagg etter
  07:42 UTC (Le Fée ute til 13. des, Mazraoui syk 50 %, Alderete syk 75 %), ingen av dem i troppen eller blant kandidatene. R12 er nå
  `finished` og `data_checked`, og ingen R12-poeng eller -minutter er endret fra uttrekket 07:42 (de foreløpige kalibreringsradene
  stemmer). Botens data flettes inn på `main` i samme push; frysingen står.

## Til neste uke

- **Free Hit i inneværende runde er ikke bygget i motoren.** R14 er nesten like god FH-dato som R18 for denne troppen. Skal FH14
  vurderes, må det bygges (egen økt, egen gren, testene skal bestå) før R14-analysen; fristen er lørdag 5. des 11:00 UTC.
- Motorpunktene i merknadene (lagstyrkevinduet, kjøpsuniversets terskel, Ødegaard-regelen i senere bytter).
- Ventetimeren: vent på klokkeslett, ikke på varighet (`caffeinate -t` teller ikke tid i dvale).
- Kalibrering: R12-radene bygger på uttrekket 07:42; kontrollert mot det offisielle (`data_checked`) 18:57: ingen endringer.
