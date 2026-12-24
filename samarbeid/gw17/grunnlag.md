# Datagrunnlag runde 17, 2026/27

Hentet fra det offentlige FPL-API-et 2026-12-24 06:40 UTC (`data/fetched_at.txt`, tidspunktet ved start av hentingen) av agenten
`fpl-datagrunnlag`. Analysen er startet automatisk torsdag 24. desember, ca. 52 timer før fristen. Simen har ikke gitt noen opplysninger
denne uken. Råfilene ligger i `data/` (fryst etter henting). Ingen innlogging er brukt, bare GET-kall.
`data/element_summary/` har 338 filer: alle spillerne med ≥ 300 minutter (hele egen tropp er med), alle HTTP 200 og gyldig JSON med
`history`, `history_past` og `fixtures`. Til steg 2 er `data/live_gw16.json` og `data/picks_gw16.json` hentet samtidig.

> **AVVIK som stopper motoren:** `data/derived/player_matches.csv` (botens kjøring 21. des 14:52 UTC, `70006c6`) mangler CHE–AVL, som ble
> spilt 21. des 20:00 UTC. 30 spillere i de to lagene feiler motorens inndatakontroll. Se «Avvik».

**Runde 16 er offisielt avsluttet** (`finished` og `data_checked` = true, alle ti kamper `finished`). Poengene fra R16 er endelige.

## Verifisert mot FPL-API

| Fakta | Verdi | Kilde |
|---|---|---|
| Sesong | 2026/27 | `bootstrap.json` |
| Siste spilte runde | 16, ferdig og sjekket | `bootstrap.json` events, `fixtures.json` |
| Neste runde og frist | **Runde 17, lørdag 2026-12-26 11:00 UTC (12:00 norsk tid, CET)** | `bootstrap.json` events (`is_next`) |
| R17-kampene (UTC) | Lør 26. des: AVL–LEE 12:30; EVE–SUN, FUL–BHA, IPS–BRE, TOT–BOU 15:00; HUL–LIV 17:30; NEW–MCI 20:00. Søn 27. des: COV–CHE 14:00, MUN–NFO 16:30, CRY–ARS 19:00 | `fixtures.json` |
| Senere frister (UTC; norsk tid = UTC + 1) | R18 tir 29. des 18:00, R19 fre 1. jan 2027 18:30, R20 tir 5. jan 18:00, R21 lør 16. jan 11:00, R22 lør 23. jan 13:30, R23 lør 30. jan 11:00 | `bootstrap.json` events |
| Prisjusteringer | **2026-12-25 og 12-26 kl. 00:00 UTC (01:00 norsk tid), begge før fristen**, og 12-27 00:00 UTC (etter fristen) | `game_config.settings.price_change_deadlines` |
| Lag | lifegivesyoulammens (7089878), **1051 poeng**, rank **103 339** (fra 115 670 etter R15) | `entry.json`, `entry_history.json` |
| R16 | **92 poeng**, rundens rank 1 241 253. Ingen autobytter, 10 poeng på benken, 0 i trekk. Rundesnitt 68, høyeste 155 | `entry_history.json`, `picks_gw16.json`, `bootstrap.json` |
| Bytte i R16 | **Van Hecke (112) → O'Nien (539)**, 19. des 08:22 UTC, ut 5,1, inn 3,9. Kostnad 0 | `transfers.json` |
| Bank i R17 | **£1,3m** (0,1 + 5,1 − 3,9) | `entry.json` `last_deadline_bank` = 13, `entry_history` R16 `bank` = 13 |
| Lagverdi | API `value` ved R16: 1024 = markedsverdi ved R16-fristen 101,1 (nåpris − `cost_change_event`) + bank 1,3 (stemmer). Nå: markedsverdi 101,5; salgsverdi 99,4 + bank 1,3 = **£100,7m** | `salgspriser.json`, `entry_history.json` |
| Brukte chips | Triple Captain (R3), Wildcard (R9), Bench Boost (R11), Free Hit (R14) | `entry_history.json` chips |
| Tilgjengelige chips | **Ingen i R17–R19.** Andre sett fra R20, se under | `bootstrap.json` chips |
| Byttehistorikk | R3: 1, R4: 1, R5: 1, R6: 2, R7: 0, R8: 1, R9: 0 (wildcard), R10: 0, R11: 1, R12: 2, R13: 2, R14: 0 (Free Hit), R15: 1, **R16: 1**. Ingen trekk noen runde | `entry_history.json`; `last_deadline_total_transfers` = 13 |
| Blanke/doble runder | **Ingen i R17–R38** slik oppsettet står nå: alle 380 kamper har runde, og alle 20 lag har nøyaktig én kamp i hver runde. Siden gw16-hentingen er 26 avspark i R24–R27 flyttet, alle innenfor samme runde | `fixtures.json` mot `gw16/data/fixtures.json` |
| Flagg i egen tropp | **Rudoni (COV): status `d`, 75 %, «Shoulder injury - 75% chance of playing»** (lagt inn 23. des 16:00 UTC; 63 min i R16). De andre 14 har status `a` og tom nyhet. Justin er tilbake på `a`, 100 % | `bootstrap.json` |

### Chipvinduer (`bootstrap.json` chips, uendret fra gw16)

| Chip | Første sett (runder) | Status | Andre sett (runder) | Status |
|---|---|---|---|---|
| Wildcard | 2–19 | Brukt R9 | **20–38** | Tilgjengelig fra R20 |
| Free Hit | 2–19 | Brukt R14 | **20–38** | Tilgjengelig fra R20 |
| Bench Boost | 1–19 | Brukt R11 | **20–38** | Tilgjengelig fra R20 |
| Triple Captain | 1–19 | Brukt R3 | **20–38** | Tilgjengelig fra R20 |

Én av hver (`number` = 1) i hvert sett. R20-fristen er tirsdag 5. januar 2027 18:00 UTC (19:00 norsk tid).

### R16: hva Simen faktisk gjorde (kontroll mot `gw16/beslutning.md`)

| | Anbefalt (`prognose_R16.json` plan `anbefalt`) | Faktisk (`picks_gw16.json`, `transfers.json`) |
|---|---|---|
| Bytte | Van Hecke → O'Nien, 1 FT, bank 1,3 | **Samme** |
| Ellever | Trafford; Gabriel, De Cuyper, O'Nien, Silva; Ødegaard, Groß, Barnes, Gibbs-White; Isak, Haaland | **Samme** |
| Kaptein / vise | Haaland / De Cuyper | Haaland / **Groß** (avvik; uten betydning, Haaland spilte 90 min) |
| Benk | Tzolakis; 1 Justin, 2 Barry, 3 Rudoni | **Samme** |

### Tropp i R17 (rekkefølge = `picks_gw16.json`)

| # | ID | Spiller | Lag | Pos | Kjøpt | Nå | Salg | Status | R17-kamp | R18-kamp |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 385 | Trafford | LEE | GKP | 5.0 | 5.2 | 5.1 | a | AVL (b) | HUL (b) |
| 2 | 4 | Gabriel | ARS | DEF | 7.9 | 8.3 | 8.1 | a | CRY (b) | FUL (b) |
| 3 | 539 | O'Nien | SUN | DEF | 3.9 | 3.9 | 3.9 | a | EVE (b) | MUN (b) |
| 4 | 115 | De Cuyper | BHA | DEF | 5.3 | 5.8 | 5.5 | a | FUL (b) | TOT (b) |
| 5 | 566 | Silva | BOU | DEF | 5.1 | 5.3 | 5.2 | a | TOT (b) | CRY (b) |
| 6 | 453 | Barnes | NEW | MID | 6.0 | 6.6 | 6.3 | a | MCI (h) | NFO (h) |
| 7 | 124 | Groß | BHA | MID | 5.7 | 6.4 | 6.0 | a | FUL (b) | TOT (b) |
| 8 | 480 | Gibbs-White | NFO | MID | 8.0 | 8.0 | 8.0 | a | MUN (b) | NEW (b) |
| 9 | 15 | Ødegaard | ARS | MID | 6.7 | 6.8 | 6.7 | a | CRY (b) | FUL (b) |
| 10 | 411 | Haaland | MCI | FWD | 15.5 | 15.9 | 15.7 | a | NEW (b) | EVE (b) |
| 11 | 379 | Isak | LIV | FWD | 9.1 | 9.2 | 9.1 | a | HUL (b) | AVL (b) |
| 12 | 572 | Tzolakis | HUL | GKP | 4.7 | 4.7 | 4.7 | a | LIV (h) | LEE (h) |
| 13 | 332 | Justin | LEE | DEF | 4.5 | 4.6 | 4.5 | a | AVL (b) | HUL (b) |
| 14 | 249 | Barry | EVE | FWD | 5.6 | 5.7 | 5.6 | a | SUN (h) | MCI (h) |
| 15 | 183 | Rudoni | COV | MID | 4.9 | 5.1 | 5.0 | **d (75 %)** | CHE (h) | BRE (h) |

**Salgsverdi 99,4 + bank 1,3 = 100,7.**

Lagbegrensning: to hver fra ARS (Gabriel, Ødegaard), BHA (De Cuyper, Groß) og LEE (Trafford, Justin); én fra SUN, BOU, NEW, NFO, MCI,
LIV, HUL, EVE og COV. Ingen klubb er full. Alle 15 har én kamp i R17 og R18.
Egne spillere møter hverandre i R17 i NEW–MCI (Barnes mot Haaland), HUL–LIV (Tzolakis mot Isak) og EVE–SUN (Barry mot O'Nien).
Minutter i R16 (fakta, ikke vurdert her): Justin 61, Rudoni 63, Isak 76, Ødegaard 82, De Cuyper 86; de andre ti spilte 90.

Kjøpspris: siste `element_in_cost` i `transfers.json` utenom Free Hit-radene i R14; Haaland R1-pris fra `element-summary`. De 14 som var
i troppen i gw16, har samme kjøpspris som i `gw16/data/salgspriser.json`. Salgspris = kjøpspris + halvparten av økningen, rundet ned til
0,1; ved prisfall er salgspris lik nåpris. Feltene i `data/salgspriser.json` er som i gw16, med rundetallene flyttet én runde
(`posisjon_gw16`, `pris_ved_r16`, `salgspris_gw16` og `napris_gw16` fra nyhentingen 19. des; de to siste er `null` for O'Nien).

Prisendringer siden 19. des (alle etter R16-fristen ifølge `cost_change_event`): De Cuyper 5,7 → 5,8, Silva 5,2 → 5,3, Barnes 6,5 → 6,6,
Ødegaard 6,7 → 6,8, Haaland 15,8 → 15,9, Isak 9,3 → 9,2. Salgspris: Silva 5,1 → 5,2, Barnes 6,2 → 6,3, Haaland 15,6 → 15,7,
Isak 9,2 → 9,1; De Cuyper og Ødegaard uendret (halve økningen rundes ned).
Netto overganger (`transfers_in_event` − `transfers_out_event`; antatt telt siden R16-fristen): Barnes +212 969, De Cuyper +103 888,
Ødegaard +73 292, Gabriel +62 725, Haaland +42 998, Groß +41 656, Trafford +37 274, Silva +33 566, Tzolakis +24 110, Justin +6 474,
O'Nien +3 579; Isak −230 824, Gibbs-White −91 127, Rudoni −39 170, Barry −421.

## Regler (fra `game_config`)

`game_config.scoring`, `game_config.rules` og `chips` er identiske med `gw16/data/bootstrap.json`.

- 15 spillere, 11 på banen, maks 3 per klubb, budsjett 100,0.
- Gratisbytter: maks 5 lagret (`max_extra_free_transfers: 4`); ekstra bytter koster 4 poeng (standard; ikke i API-et).
- Salgsgebyr 50 % av prisstigning (`rules.transfers_sell_on_fee: 0.5`).
- Poeng 2026/27: mål GKP 10, DEF 6, MID 5, FWD 4; assist 3; nullet GKP/DEF 4, MID 1; −1 per 2 innslupne (GKP/DEF); 1 per 3 redninger;
  straffe redd 5, bom −2; gult −1, rødt −3, selvmål −2; defensive contribution 2 poeng (DEF, MID, FWD); spilletid 1 / 2 (60+ min).
- Kjent avvik (fra gw08): `config/scoring.yaml` sier keepermål = 6, API-et sier 10.

## Gratisbytter (beregnet, ikke verifisert)

Fra `entry_history.json` (+1 per runde, maks 5, minus brukte; chipruker gir ikke +1, se `gw15/claude/gratisbytter_etter_chip.py`):
R14 1 (Free Hit, ingen +1) → R15 1 (1 brukt) → R16 1 (1 brukt) → **R17: 1 gratisbytte.** Det offentlige API-et oppgir ikke antallet;
Simen ser riktig tall i appen. (Hadde chipregelen ikke gjaldt, ville tallet vært 2.)

## Gitt av Simen, ikke kontrollerbart offentlig

| Opplysning | Status |
|---|---|
| Hva Simen gjorde i R16 | Ikke opplyst. Offentlig kontroll: som anbefalt, bortsett fra visekaptein Groß |
| Bytter etter R16-fristen | Ingen opplyst. Bytter gjort etter R16-fristen, før R17-fristen, syns ikke offentlig |
| Antall gratisbytter | Ikke opplyst. 1 etter beregningen over |

## Antakelser (ikke verifisert)

- Gratisbytter i R17 = 1 (beregnet).
- Straffen for ekstra bytter er 4 poeng (ikke i API-et).
- Ingen bytter er gjort i appen etter R16-fristen.
- Ingen nye doble/blanke runder er lagt inn i `fixtures.json`; cupkamper kan likevel flytte ligakamper senere.
- Skadevurdering utover API-flaggene (Rudoni) er ikke gjort her; den hører til `claude/forutsetninger.md`.

## Avvik

- **`data/derived/player_matches.csv` er ufullstendig for R16.** Boten kjørte 21. des 14:52 UTC, før CHE–AVL (21. des 20:00 UTC). Filen har
  686 rader for R16 og alle ti kampene, men radene for CHE og AVL har 0 minutter. Med samme kontroll som `kontroller_input` i
  `samarbeid/motor/uke.py` (minutter like, sesong-xG innenfor 0,05) feiler **30 spillere: 16 i AVL og 14 i CHE**, ingen i andre lag.
  Motoren vil stoppe med «player_matches.csv stemmer ikke med bootstrap». Ingen i egen tropp er berørt, men blant andre N. Jackson (166, AVL)
  er det. For de 18 andre lagene stemmer minutter, starter, poeng, xG og xA nøyaktig, både for R16 (mot `live_gw16.json`) og for sesongen
  (mot `bootstrap.json`). Ikke reparert.
- **Følge:** `data/derived/expected_points.csv` og `minutes.csv` er fra samme kjøring og bygger heller ikke på CHE–AVL (eller på
  skadenyheter etter 21. des, som Rudoni). `team_ratings.csv` og `fixture_projections.csv` ble ikke endret i den kjøringen; de er sist
  endret 17. des (`c0bf5c9`), altså før R16.
- **Ingen nyere botkjøring finnes:** `git ls-remote origin main` ga `70006c6` ved hentingen, lik lokal `main`. Boten er satt opp mandag,
  torsdag og lørdag 06:00 UTC, men de siste kjøringene kom flere timer senere (17. des 12:15, 21. des 14:52). Dagens kjøring var ikke
  kommet da dette ble skrevet.
- Sjekksummene i `gw16/prognose/SHA256SUMS` er OK (6 av 6). Prognosen ble frosset 2026-12-19 08:11 UTC og committet 08:14 UTC (`901a077`),
  før fristen 11:00 UTC.
- Bank, verdi og salgspriser går opp: `value` 1024 = 101,1 + 1,3, og utsalgsprisen for Van Hecke (5,1) er lik salgsprisen i
  `gw16/data/salgspriser.json`.
- **Kalibreringsloggen:** R16 er lagt inn med `oppdater.py` (uendret skript), 291 rader.
