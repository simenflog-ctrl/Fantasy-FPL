# Datagrunnlag runde 15, 2026/27

Hentet fra det offentlige FPL-API-et 2026-12-08 13:21 UTC (`data/fetched_at.txt`, tidspunktet ved start av hentingen) av agenten
`fpl-datagrunnlag`. Analysen er startet tirsdag 8. desember, ca. 96 timer før fristen, slik Simen ba om. Simen har ikke gitt noen
opplysninger denne uken. Råfilene ligger i `data/` (fryst etter henting). Ingen innlogging er brukt, bare GET-kall.
`data/element_summary/` har 320 filer: alle spillerne med ≥ 300 minutter (hele egen tropp er med blant dem). Alle filer er gyldig JSON
med `history`, `history_past` og `fixtures`. Alle filer er hentet 13:21–13:22 UTC.
Til steg 2 er `data/live_gw14.json` (faktiske poeng R14), `data/picks_gw14.json` (Free Hit-laget) og `data/picks_gw13.json` (troppen som
gjelder i R15) hentet samtidig. I tillegg er `data/live_gw13_endelig.json` hentet for å kontrollere de foreløpige R13-tallene i
kalibreringsloggen (se avvik).

**Runde 14 er offisielt avsluttet.** I `bootstrap.json` har R14 `is_current` = true, `finished` = true og `data_checked` = true, og alle ti
R14-kamper har `finished` = true. R13 er også `finished` og `data_checked`. Poengene fra R14 er endelige.

**R14 ble spilt med Free Hit.** `picks_gw14.json` har `active_chip` = `freehit` og viser det midlertidige Free Hit-laget, ikke troppen i R15.
Troppen i R15 er troppen ved R13-fristen (`picks_gw13.json`), se under.

## Verifisert mot FPL-API

| Fakta | Verdi | Kilde |
|---|---|---|
| Sesong | 2026/27 | `bootstrap.json` → `game_config.settings.static_content_url` (`.../2026_27/`) |
| Siste spilte runde | 14, ferdig og sjekket (`finished`, `data_checked`). R13 er også sjekket | `bootstrap.json` events, `fixtures.json` |
| Neste runde og frist | **Runde 15, lørdag 2026-12-12 13:30 UTC (14:30 norsk tid, CET)** | `bootstrap.json` events (`is_next`) |
| Første og siste R15-kamp | Lørdag 12. des 15:00 UTC (16:00 norsk tid): FUL–BRE, IPS–NEW, LIV–LEE; MCI–CHE 17:30. Søndag 13. des ARS–BOU, BHA–EVE og SUN–NFO 14:00, COV–AVL 16:30, CRY–MUN 19:00. Siste er HUL–TOT mandag 14. des 20:00 UTC | `fixtures.json` |
| Senere frister (UTC; norsk tid = UTC + 1) | R16 lør 19. des 11:00, R17 lør 26. des 11:00, R18 tir 29. des 18:00, R19 fre 1. jan 2027 18:30, R20 tir 5. jan 18:00, R21 lør 16. jan 11:00, R22 lør 23. jan 13:30 | `bootstrap.json` events |
| Prisjusteringer | **2026-12-09, 12-10 og 12-11 kl. 00:00 UTC (01:00 norsk tid; natt til onsdag, torsdag og fredag).** Listen har alltid bare de tre neste (rullerende i alle ukene gw08–gw15). En justering **12. des 00:00 UTC (01:00 natt til lørdag, før fristen 14:30)** står ikke i listen ennå, men følger trolig samme mønster **[antakelse]** | `game_config.settings.price_change_deadlines` |
| Lag | lifegivesyoulammens (7089878), **897 poeng**, rank **91 064** (fra 182 758 etter R13, endelig) | `entry.json`, `entry_history.json` |
| R14 | **67 poeng**, Free Hit, rundens rank 800 328. Ingen autobytter, 11 poeng på benken, 0 i trekk. Summen av Free Hit-lagets spillere i `live_gw14.json` med kapteinen dobbelt er også 67. Rundesnitt 48, høyeste 122 | `entry_history.json`, `picks_gw14.json`, `live_gw14.json`, `bootstrap.json` |
| Bank i R15 | **£1,5m** (begrunnelse under) | `entry.json`, `entry_history.json`, `picks_gw14.json`, `transfers.json` |
| Lagverdi (R15-troppen) | Markedsverdi nå £101,3m; salgsverdi £98,9m + bank 1,5 = **£100,4m**. API `value` ved R14: 1025 = markedsverdi av R15-troppen ved R14-fristen 101,0 + bank 1,5 (stemmer) | `salgspriser.json`, `entry_history.json` |
| Brukte chips | Triple Captain (R3), Wildcard (R9), Bench Boost (R11), **Free Hit (R14**, registrert 4. des 14:34 UTC) | `entry_history.json` chips, `picks_gw14.json` active_chip = `freehit` |
| Tilgjengelige chips | **Ingen i R15–R19** (hele første sett er brukt). Andre sett (WC, FH, BB, TC) gjelder R20–R38 | `bootstrap.json` chips (første sett `stop_event` 19, andre sett `start_event` 20) |
| Byttehistorikk | R3: 1, R4: 1, R5: 1, R6: 2, R7: 0, R8: 1, R9: 0 (wildcard), R10: 0, R11: 1, R12: 2, R13: 2, **R14: 0 (Free Hit)**. Ingen trekk noen runde | `entry_history.json`; `last_deadline_total_transfers` = 11 (uendret fra R13; Free Hit-byttene telles ikke) |
| Blanke/doble runder | **Ingen i R15–R38** slik oppsettet står nå: alle 380 kamper har runde, og alle 20 lag har nøyaktig én kamp i hver runde. Eneste endring siden gw14-hentingen (4. des): MUN–COV i R14 flyttet fra 15:00 til 16:35 UTC 5. des (spilt) | `fixtures.json` mot `gw14/data/fixtures.json` |
| Flagg i egen tropp | **Ingen.** Alle 15 har status `a` og tom nyhet. Van Hecke, Rudoni, Haaland og Isak har `chance_of_playing_next_round` = 100 uten nyhet (som før); de andre har null. Ingen har sjanse under 100 % | `bootstrap.json` |

### R14: Free Hit, hva Simen faktisk gjorde (kontroll mot `gw14/beslutning.md`)

Simen har ikke sagt noe om R14. Kontrollert i offentlige data:

| | Anbefalt (`gw14/beslutning.md`, `prognose_R14.json` plan `anbefalt`) | Faktisk (`picks_gw14.json`, `transfers.json`, `entry_history.json`) |
|---|---|---|
| Chip | Free Hit | **Free Hit** (chip registrert 4. des 14:34 UTC) |
| Midlertidig ut (10) | Tzolakis, Gabriel, Van Hecke, De Cuyper, Justin, Groß, Rudoni, Ødegaard, Barry, Isak | **Samme**, alle ti i `transfers.json` (event 14) 4. des 14:50 UTC, **før** prisjusteringen 5. des 00:00 UTC |
| Midlertidig inn (10) | Leno, Hill, Muharemović, Hall, O'Shea, Crooks, B.Fernandes, Gibbs-White, N.Jackson, Calvert-Lewin | **Samme** |
| Ellever | Trafford; Hill, Muharemović, Silva; Tavernier, B.Fernandes, Barnes, Gibbs-White; N.Jackson, Calvert-Lewin, Haaland (3-4-3) | **Samme** (annen rekkefølge innenfor midtbane og angrep i `picks`) |
| Kaptein / visekaptein | B.Fernandes / Haaland | **B.Fernandes / Haaland** |
| Benk | Leno; 1 Hall, 2 O'Shea, 3 Crooks | **Samme rekkefølge** |
| Budsjett | 100,0, bank 0,0 under Free Hit | Inn 61,7 − ut 60,2 = 1,5: banken 1,5 ble brukt opp, laget kostet 100,0. `event_transfers` 0, kostnad 0 |

**Alt som anbefalt.** Utsalgsprisene (`element_out_cost`) i de ti R14-radene er lik salgsprisene i `gw14/data/salgspriser.json`, og
innkjøpsprisene er lik `now_cost` i `gw14/data/bootstrap.json` (ingen prisendring mellom 4. des 08:51 og 14:50 UTC). Ingen autobytter
(alle i elleveren spilte; lavest N.Jackson 59 min). Resultatet er 67 (se `claude/evaluering-forrige.md`).
Repoets egen kopi `data/raw/picks_gw14.json` (bot, 7. des) har samme chip, picks, kaptein og bank som denne hentingen.

**`transfers.json`:** 32 rader. De 22 radene fra R3–R13 er identiske med `gw14/data/transfers.json`; de ti nye er nøyaktig Free Hit-byttene
i R14 (event 14). **Ingen andre bytter.** Free Hit-radene er midlertidige og er ikke brukt til kjøpspriser.

### Bank i R15 (begrunnelse)

| Kilde | Viser for R14 |
|---|---|
| `entry.json` | `last_deadline_bank` = 15, `last_deadline_value` = 1025, `last_deadline_total_transfers` = 11 |
| `entry_history.json` (R14) | `bank` = 15, `value` = 1025, `event_transfers` = 0, `event_transfers_cost` = 0 |
| `picks_gw14.json` (`entry_history`) | `bank` = 15, `value` = 1025 |

Alle tre viser bank **1,5**, selv om Free Hit-laget brukte hele banken (bank 0,0 i R14, se over). API-ets bank og verdi for R14 beskriver
altså den permanente troppen, ikke Free Hit-laget: verdien 102,5 = markedsverdien av R13-troppen ved R14-fristen (101,0; nåpris minus
`cost_change_event`, lik R14-rundeprisene i `element-summary`) + 1,5. Free Hit-laget var verdt 101,2 ved fristen og ville gitt 101,2.
**Banken i R15 er 1,5**: Free Hit er midlertidig, troppen og banken går tilbake til tilstanden ved R13-fristen (bank 1,5 i `picks_gw13.json`),
og det er ingen permanente bytter siden. Motoren leser samme tall (`entry.json` `last_deadline_bank`).

### Tropp i R15 = tropp ved R13-fristen (rekkefølge = `picks_gw13.json`)

`picks_gw13.json` er hentet på nytt og har nøyaktig samme picks som `gw14/data/picks_gw13.json`. De 15 er de samme (i samme rekkefølge) som
i `gw14/data/salgspriser.json`.

| # | Spiller | Lag | Pos | Kjøpt | Nå | Salg | Status | R15-kamp | R16-kamp |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tzolakis | HUL | GKP | 4.7 | 4.7 | 4.7 | a | TOT (h) | MCI (b) |
| 2 | Gabriel | ARS | DEF | 7.9 | 8.2 | 8.0 | a | BOU (h) | MUN (h) |
| 3 | Van Hecke | TOT | DEF | 5.1 | 5.3 | 5.2 | a | HUL (b) | LIV (b) |
| 4 | Silva | BOU | DEF | 5.1 | 5.2 | 5.1 | a | ARS (b) | COV (h) |
| 5 | Barnes | NEW | MID | 6.0 | 6.4 | 6.2 | a | IPS (b) | BRE (b) |
| 6 | Groß | BHA | MID | 5.7 | 6.4 | 6.0 | a | EVE (h) | IPS (h) |
| 7 | Tavernier | BOU | MID | 6.2 | 7.0 | 6.6 | a | ARS (b) | COV (h) |
| 8 | Rudoni | COV | MID | 4.9 | 5.1 | 5.0 | a | AVL (h) | BOU (b) |
| 9 | Haaland | MCI | FWD | 15.5 | 15.8 | 15.6 | a | CHE (h) | HUL (h) |
| 10 | Barry | EVE | FWD | 5.6 | 5.7 | 5.6 | a | BHA (b) | NFO (b) |
| 11 | Isak | LIV | FWD | 9.1 | 9.4 | 9.2 | a | LEE (h) | TOT (h) |
| 12 | Trafford | LEE | GKP | 5.0 | 5.2 | 5.1 | a | LIV (b) | FUL (h) |
| 13 | De Cuyper | BHA | DEF | 5.3 | 5.7 | 5.5 | a | EVE (h) | IPS (h) |
| 14 | Ødegaard | ARS | MID | 6.7 | 6.6 | 6.6 | a | BOU (h) | MUN (h) |
| 15 | Justin | LEE | DEF | 4.5 | 4.6 | 4.5 | a | LIV (b) | FUL (h) |

**Salgsverdi 98,9 + bank 1,5 = 100,4.**

Lagbegrensning: to hver fra ARS (Gabriel, Ødegaard), BOU (Silva, Tavernier), BHA (Groß, De Cuyper) og LEE (Trafford, Justin);
én fra HUL, TOT, NEW, COV, MCI, EVE og LIV. Ingen klubb er full.
Alle 15 har én kamp i R15 og R16. Egne spillere møter hverandre i R15 i LIV–LEE (Isak mot Trafford og Justin), ARS–BOU (Gabriel og Ødegaard
mot Silva og Tavernier), BHA–EVE (Groß og De Cuyper mot Barry) og HUL–TOT (Tzolakis mot Van Hecke); i R16 i BOU–COV (Silva og Tavernier mot
Rudoni), MCI–HUL (Haaland mot Tzolakis) og LIV–TOT (Isak mot Van Hecke).
Minutter i R14 (fakta, ikke vurdert her): alle 15 spilte minst 60 (lavest Ødegaard 61, Isak 63, De Cuyper 67, Tavernier 75, Justin 75).
API-et har ingen flagg eller nyhet på noen av dem. Vurderingen hører til `claude/forutsetninger.md`.

Kjøpspris er utledet på nytt fra rådataene: siste `element_in_cost` i `transfers.json` utenom Free Hit-radene i R14 (Silva og Barnes R13,
Justin R12, Van Hecke R11, ti fra R9, Tavernier R8, Groß R5) og R1-pris i `element-summary` for Haaland, som har vært i troppen siden R1.
Alle 15 har samme kjøpspris som i `gw14/data/salgspriser.json`. At Free Hit ikke endrer kjøpsprisene, er standard FPL-regel og ikke synlig i
API-et **[antakelse]**; bank og verdi i API-et for R14 (over) beskriver uansett den permanente troppen.
Salgspris = kjøpspris + halvparten av økningen, rundet ned til 0,1; ved prisfall er salgspris lik nåpris. Tabellen står i `data/salgspriser.json`
(samme format som gw14; `posisjon_gw13` er plassen i `picks_gw13.json`, `pris_ved_r14` prisen ved R14-fristen).

Prisendringer siden gw14-hentingen (4. des 08:51 UTC): Gabriel 8,1 → 8,2, Barnes 6,2 → 6,4, Tavernier 6,9 → 7,0, Rudoni 5,0 → 5,1,
Haaland 15,7 → 15,8, Isak 9,5 → 9,4, Trafford 5,1 → 5,2, De Cuyper 5,6 → 5,7. Ifølge `cost_change_event` kom Gabriel, Tavernier,
Trafford og Barnes' første økning ved prisjusteringen 5. des 00:00 UTC, før R14-fristen, og Barnes' andre økning, Rudoni, Haaland, Isak og
De Cuyper etter fristen. Salgspris: Barnes, Tavernier, Rudoni, Trafford og De Cuyper +0,1, Isak −0,1; Gabriel (8,0) og Haaland
(15,6) uendret fordi halve økningen rundes ned. Salgsverdien er 98,9 (R14-analysen: 98,5; +0,5 − 0,1).
Netto overganger (`transfers_in_event` − `transfers_out_event`, fakta; antatt telt siden R14-fristen): Barnes +199 000, Rudoni +48 000,
Gabriel +41 000, Haaland +40 000, De Cuyper +36 000, Barry +30 000, Van Hecke +16 000, Tzolakis +13 000; Isak −53 000, Tavernier −52 000,
Ødegaard −30 000, Groß −20 000, Trafford −13 000, Justin −4 000, Silva −3 000.

## Regler (fra `game_config`, ikke fra hukommelse)

Uendret fra gw14 (`game_config.scoring` og `game_config.rules` er identiske med `gw14/data/bootstrap.json`).

- 15 spillere, 11 på banen, maks 3 per klubb, budsjett 100,0.
- Gratisbytter: maks 5 lagret (`max_extra_free_transfers: 4`); ekstra bytter koster 4 poeng (standard; ikke i API-et).
- Salgsgebyr 50 % av prisstigning (`rules.transfers_sell_on_fee: 0.5`).
- Chips: hele første sett er brukt (TC R3, WC R9, BB R11, FH R14). Andre sett (WC, FH, BB, TC) kan brukes fra R20.
- Poeng 2026/27: mål GKP 10, DEF 6, MID 5, FWD 4; assist 3; nullet GKP/DEF 4, MID 1; −1 per 2 innslupne (GKP/DEF); 1 per 3 redninger;
  straffe redd 5, bom −2; gult −1, rødt −3, selvmål −2; defensive contribution 2 poeng (DEF, MID, FWD); spilletid 1 / 2 (60+ min).
- Kjent avvik (fra gw08): `config/scoring.yaml` sier keepermål = 6, API-et sier 10.

## Gratisbytter (beregnet, ikke verifisert)

Fra `entry_history.json` (+1 per runde, maks 5, minus brukte): R2 1 → R3 2 → R4 2 → R5 2 → R6 2 → R7 1 → R8 2 → R9 2 (wildcard) →
R10 2 (antatt) → R11 3 (antatt) → R12 3 (antatt) → R13 2 (antatt) → R14 1 (antatt; 2 hvis wildcardrunden R9 ga +1) → **R15: se grenene**.
R14 var en Free Hit-runde: `event_transfers` = 0, `event_transfers_cost` = 0 og `last_deadline_total_transfers` uendret 11, så Free Hit-byttene
brukte ingen gratisbytter. Om ukas +1 kommer etter en chipruke, er ikke avklart:

| Regel | Gratisbytter i R14 | Gratisbytter i R15 |
|---|---|---|
| Ingen +1 etter chipruker (verken wildcard eller Free Hit) | 1 | **1** |
| +1 etter Free Hit, men ikke etter wildcard | 1 | **2** |
| +1 etter wildcard, men ikke etter Free Hit | 2 | **2** |
| +1 etter begge | 2 | **3** |

- **1 er minimum, 3 er maksimum.** Fra gw14: to bytter uten trekk i R13 utelukker at R13 hadde 1, så R14 hadde minst 1; Free Hit brukte
  ingen. Det offentlige API-et oppgir ikke antallet. Simen ser riktig tall i appen under «Transfers».
- **Konklusjon (Claude, 8. des): 1 gratisbytte i R15.** Regelen er sjekket empirisk i offentlige historikker for 800 managere
  (`claude/gratisbytter_etter_chip.py` og `.log`; topp 300 og to utvalg lenger ned i den samlede ligaen). Byttemodellen over (+1 per runde,
  maks 5, trekk når byttene overstiger) stemte med faktisk trekk for alle 800 i alle runder før første chip. I alle 13 tilfeller der
  runden etter en chip kunne skille (10 Free Hit, 3 Wildcard), kom det **ikke** +1 etter chipruken: trekket i neste runde stemte bare med
  «gratisbyttene står uendret» (f.eks. to bytter med trekk 4 etter én i chipruken). Ingen tilfeller støttet +1. Det gjelder også
  wildcardrunden R9, så R14 hadde 1 og **R15 har 1** (første rad i tabellen). Simen kan bekrefte tallet i appen.

## Gitt av Simen, ikke kontrollerbart offentlig

| Opplysning | Status |
|---|---|
| Hva Simen gjorde i R14 | Ikke opplyst. Offentlig kontroll: Free Hit nøyaktig som anbefalt (lag, kaptein, vise, benkrekkefølge), gjort før prisjusteringen |
| Bytter etter R14-fristen | Ingen opplyst. Offentlige data viser laget ved R14-fristen (Free Hit-laget); permanente bytter gjort etter det, før R15-fristen, syns ikke |
| Antall gratisbytter | Ikke opplyst. 1 etter Claudes kontroll av regelen (se over) |

## Antakelser (ikke verifisert)

- Gratisbytter i R15 = 1 (empirisk avklart av Claude, se over; ikke synlig i API-et for vårt lag).
- Troppen går etter Free Hit tilbake til troppen ved R13-fristen med samme kjøpspriser (standard regel; bank og verdi i API-et støtter det).
- Straffen for ekstra bytter er 4 poeng (ikke i API-et).
- Det kommer trolig en prisjustering 12. des 00:00 UTC (01:00 natt til lørdag), før fristen; den står ikke i listen ennå.
- Ingen nye doble/blanke runder før R19. Ingen er lagt inn i `fixtures.json` nå; cupkamper kan likevel flytte ligakamper senere.
- Skadevurdering utover API-flaggene er ikke gjort her; den hører til `claude/forutsetninger.md`.

## Avvik

- **Ingen feil.** Sjekksummene i `gw14/prognose/SHA256SUMS` er OK (7 av 7). Prognosen ble frosset 2026-12-04 14:18 UTC og committet 14:19 UTC
  (`fb21838`), før fristen 5. des 11:00 UTC. `motor/spillerpoeng.csv` og `codex/fh_naa/spillerpoeng.csv` har samme sjekksum.
- **`picks_gw14.json` er Free Hit-laget** (forventet). Motorens kontroll av starttroppen (`kontroller_starttropp` i `samarbeid/motor/kjor.py`)
  hopper over runden når forrige runde var Free Hit; troppen i `data/salgspriser.json` er derfor kontrollert her mot `picks_gw13.json`
  (samme 15) og banken mot `entry.json` (1,5).
- **API-ets bank og verdi for R14 (1,5 / 102,5) er den permanente troppens**, ikke Free Hit-lagets (bank 0,0, verdi 101,2). Ikke en feil,
  men betyr at `bank` i `picks_gw14.json` ikke viser hva Free Hit-laget hadde i banken.
- **R13-kontroll:** endelig `event/13/live/` (`data/live_gw13_endelig.json`) har samme poeng og minutter for alle 677 spillere som den foreløpige
  `gw14/data/live_gw13.json` (bare ICT-feltene er fylt inn). R13-radene i kalibreringsloggen (276) er dermed riktige. R13-poengene til laget
  er uendret (66, totalt 830), men rankene ble justert ved sjekken: rundens rank 144 778 → 243 839, samlet 163 349 → 182 758.
- **Kalibreringsloggen:** R14 er lagt inn med `oppdater.py` (uendret skript). `i_tropp` og `kaptein` følger skriptets vanlige logikk og bygger
  på `picks_gw14.json`, altså **Free Hit-laget** (15 spillere, kaptein B.Fernandes), ikke R15-troppen.
- Prisjusteringslisten har bare 9.–11. des (se over).
- Merknad: `curl`-løkken for `element-summary` er kjørt i `bash` og ga 320 svar med HTTP 200. Kalibreringsskriptet trenger pandas og er kjørt
  med `~/opt/anaconda3/bin/python3`.
