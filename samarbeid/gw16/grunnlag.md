# Datagrunnlag runde 16, 2026/27

> **Nyhenting 19. des 2026 (ny økt).** Økten som startet analysen 17. des, stoppet kl. 12:04 UTC før motoren hadde regnet noe:
> motoren avviste de frosne inndataene fordi FPL i ettertid hadde rettet R15-xG for McBurnie (295: 0,90 → 0,96) og Pedro Porro
> (499: 0,41 → 0,34) etter botens kjøring 15. des. Codex-oppdraget ble avbrutt samtidig (ikke kvote: 17 % brukt); filene ligger i
> `codex/avbrutt_17des/`. 19. des 07:56 UTC er derfor `data/` hentet på nytt (samme kall som i steg 1; 331 `element_summary`, alle
> gyldige), og `motor/input/` er frosset på nytt fra botens kjøring 17. des 12:15 UTC (`c0bf5c9`, flettet inn i `main`). Inndatakontrollen
> består. Torsdagens uttak ligger i `data_17des/` (uten `element_summary`). Ingen motor- eller Codex-resultater var sett før nyhentingen.
> **Endret siden 17. des [API]:** Van Hecke frisk (a, 100 %), pris 5,3 → 5,2, salgspris 5,2 → 5,1; Justin d, 75 % («Knock»); Groß 6,3 → 6,4
> (salgspris uendret 6,0). Salgsverdi **100,4** + bank 0,1 = **100,5**. Bank (0,1), gratisbytter (1), chips og byttehistorikk er uendret;
> ingen nye bytter syns offentlig. Prisjusteringene 18. og 19. des er gjort; neste er 20. des 00:00 UTC, etter fristen.
> Tabellene under er fra 17. des; der de avviker, gjelder denne boksen og `data/salgspriser.json`.

Hentet fra det offentlige FPL-API-et 2026-12-17 11:57 UTC (`data/fetched_at.txt`, tidspunktet ved start av hentingen) av agenten
`fpl-datagrunnlag`. Analysen er startet automatisk torsdag 17. desember, ca. 47 timer før fristen. Simen har ikke gitt noen opplysninger
denne uken. Råfilene ligger i `data/` (fryst etter henting). Ingen innlogging er brukt, bare GET-kall.
`data/element_summary/` har 331 filer: alle spillerne med ≥ 300 minutter (hele egen tropp er med blant dem), alle HTTP 200, alle gyldig JSON
med `history`, `history_past` og `fixtures`. Alle filer er hentet 11:57–11:58 UTC.
Til steg 2 er `data/live_gw15.json` (faktiske poeng R15) og `data/picks_gw15.json` (laget i R15) hentet samtidig.

**Runde 15 er offisielt avsluttet.** I `bootstrap.json` har R15 `is_current` = true, `finished` = true og `data_checked` = true, og alle ti
R15-kamper har `finished` = true. Poengene fra R15 er endelige.

## Verifisert mot FPL-API

| Fakta | Verdi | Kilde |
|---|---|---|
| Sesong | 2026/27 | `bootstrap.json` (uendret oppsett fra gw15) |
| Siste spilte runde | 15, ferdig og sjekket (`finished`, `data_checked`) | `bootstrap.json` events, `fixtures.json` |
| Neste runde og frist | **Runde 16, lørdag 2026-12-19 11:00 UTC (12:00 norsk tid, CET)** | `bootstrap.json` events (`is_next`) |
| Første og siste R16-kamp | Lørdag 19. des 12:30 UTC (13:30 norsk tid): BRE–NEW; 15:00 BOU–COV, LEE–FUL, MCI–HUL; 17:30 LIV–TOT. Søndag 20. des BHA–IPS, NFO–EVE og SUN–CRY 14:00, ARS–MUN 16:30. Siste er CHE–AVL mandag 21. des 20:00 UTC | `fixtures.json` |
| Senere frister (UTC; norsk tid = UTC + 1) | R17 lør 26. des 11:00, R18 tir 29. des 18:00, R19 fre 1. jan 2027 18:30, R20 tir 5. jan 18:00, R21 lør 16. jan 11:00, R22 lør 23. jan 13:30 (uendret) | `bootstrap.json` events |
| Prisjusteringer | **2026-12-18 og 12-19 kl. 00:00 UTC (01:00 norsk tid; natt til fredag og natt til lørdag), begge før fristen**, og 12-20 00:00 UTC (etter fristen) | `game_config.settings.price_change_deadlines` |
| Lag | lifegivesyoulammens (7089878), **959 poeng**, rank **115 670** (fra 91 064 etter R14). `entry.json` har `summary_overall_rank` 115 669, én plass fra `entry_history` | `entry.json`, `entry_history.json` |
| R15 | **62 poeng**, rundens rank 3 995 610. Én autobytte (Silva inn for Van Hecke, 0 min), 19 poeng på benken, 0 i trekk. Rundesnitt 55, høyeste 145 | `entry_history.json`, `picks_gw15.json`, `live_gw15.json`, `bootstrap.json` |
| Bytte i R15 | **Tavernier (68) → Gibbs-White (480)**, 11. des 09:37 UTC, ut 6,6, inn 8,0. `event_transfers` 1, kostnad 0 | `transfers.json`, `entry_history.json` |
| Bank i R16 | **£0,1m** (1,5 + 6,6 − 8,0) | `entry.json` `last_deadline_bank` = 1, `entry_history` R15 `bank` = 1 |
| Lagverdi | API `value` ved R15: 1023 = markedsverdi ved R15-fristen 102,2 (nåpris − `cost_change_event`) + bank 0,1 (stemmer). Nå: markedsverdi 102,4; salgsverdi 100,5 + bank 0,1 = **£100,6m** | `salgspriser.json`, `entry_history.json` |
| Brukte chips | Triple Captain (R3), Wildcard (R9), Bench Boost (R11), Free Hit (R14) | `entry_history.json` chips |
| Tilgjengelige chips | **Ingen i R16–R19** (første sett brukt, `stop_event` 19). Andre sett (WC, FH, BB, TC) fra R20 | `bootstrap.json` chips |
| Byttehistorikk | R3: 1, R4: 1, R5: 1, R6: 2, R7: 0, R8: 1, R9: 0 (wildcard), R10: 0, R11: 1, R12: 2, R13: 2, R14: 0 (Free Hit), **R15: 1**. Ingen trekk noen runde | `entry_history.json`; `last_deadline_total_transfers` = 12 |
| Blanke/doble runder | **Ingen i R16–R38** slik oppsettet står nå: alle 380 kamper har runde, og alle 20 lag har nøyaktig én kamp i hver runde. Ingen endring i runde eller avspark for noen kamp siden gw15-hentingen (8. des) | `fixtures.json` mot `gw15/data/fixtures.json` |
| Flagg i egen tropp | **Van Hecke (TOT): status `d`, 75 %, «Illness - 75% chance of playing»** (nyheten lagt inn 14. des 20:30 UTC; 0 min i R15). De andre 14 har status `a` og tom nyhet; Gibbs-White, Rudoni, Haaland og Isak har `chance_of_playing_next_round` = 100 uten nyhet, resten null | `bootstrap.json` |

### R15: hva Simen faktisk gjorde (kontroll mot `gw15/beslutning.md`)

| | Anbefalt (`gw15/beslutning.md`, `prognose_R15.json` plan `anbefalt`) | Faktisk (`picks_gw15.json`, `transfers.json`) |
|---|---|---|
| Bytte | Tavernier → Gibbs-White, 1 FT, bank 0,1 | **Samme**, 11. des 09:37 UTC; salg 6,6 og kjøp 8,0 som planlagt (prisene holdt seg gjennom justeringene 9.–11. des). Gjort etter justeringen 11. des 00:00, ikke «i kveld» 8. des som anbefalt, men uten kostnad |
| Ellever | Tzolakis; Gabriel, Van Hecke, De Cuyper; Ødegaard, Groß, Rudoni, Barnes, Gibbs-White; Isak, Haaland | **Samme** (picks viser Silva på plass 4 og Van Hecke på benken etter autobyttet) |
| Kaptein / vise | Haaland / Gibbs-White | **Haaland / Gibbs-White** |
| Benk | Trafford; 1 Barry, 2 Silva, 3 Justin | **Samme**; Barry ble hoppet over i autobyttet fordi elleveren trengte en tredje forsvarer |

**Alt som anbefalt.** Se `claude/evaluering-forrige.md`.

### Tropp i R16 (rekkefølge = `picks_gw15.json`, etter autobytte)

| # | ID | Spiller | Lag | Pos | Kjøpt | Nå | Salg | Status | R16-kamp | R17-kamp |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 572 | Tzolakis | HUL | GKP | 4.7 | 4.7 | 4.7 | a | MCI (b) | LIV (h) |
| 2 | 4 | Gabriel | ARS | DEF | 7.9 | 8.3 | 8.1 | a | MUN (h) | CRY (b) |
| 3 | 115 | De Cuyper | BHA | DEF | 5.3 | 5.7 | 5.5 | a | IPS (h) | FUL (b) |
| 4 | 566 | Silva | BOU | DEF | 5.1 | 5.2 | 5.1 | a | COV (h) | TOT (b) |
| 5 | 453 | Barnes | NEW | MID | 6.0 | 6.5 | 6.2 | a | BRE (b) | MCI (h) |
| 6 | 15 | Ødegaard | ARS | MID | 6.7 | 6.7 | 6.7 | a | MUN (h) | CRY (b) |
| 7 | 480 | Gibbs-White | NFO | MID | 8.0 | 8.0 | 8.0 | a | EVE (h) | MUN (b) |
| 8 | 183 | Rudoni | COV | MID | 4.9 | 5.1 | 5.0 | a | BOU (b) | CHE (h) |
| 9 | 124 | Groß | BHA | MID | 5.7 | 6.3 | 6.0 | a | IPS (h) | FUL (b) |
| 10 | 411 | Haaland | MCI | FWD | 15.5 | 15.8 | 15.6 | a | HUL (h) | NEW (b) |
| 11 | 379 | Isak | LIV | FWD | 9.1 | 9.3 | 9.2 | a | TOT (h) | HUL (b) |
| 12 | 385 | Trafford | LEE | GKP | 5.0 | 5.2 | 5.1 | a | FUL (h) | AVL (b) |
| 13 | 249 | Barry | EVE | FWD | 5.6 | 5.7 | 5.6 | a | NFO (b) | SUN (h) |
| 14 | 112 | Van Hecke | TOT | DEF | 5.1 | 5.3 | 5.2 | **d (75 %)** | LIV (b) | BOU (h) |
| 15 | 332 | Justin | LEE | DEF | 4.5 | 4.6 | 4.5 | a | FUL (h) | AVL (b) |

**Salgsverdi 100,5 + bank 0,1 = 100,6.**

Lagbegrensning: to hver fra ARS (Gabriel, Ødegaard), BHA (De Cuyper, Groß) og LEE (Trafford, Justin); én fra HUL, BOU, NEW, NFO, COV,
MCI, LIV, EVE og TOT. Ingen klubb er full.
Alle 15 har én kamp i R16 og R17. Egne spillere møter hverandre i R16 i BOU–COV (Silva mot Rudoni), MCI–HUL (Haaland mot Tzolakis),
LIV–TOT (Isak mot Van Hecke) og NFO–EVE (Gibbs-White mot Barry).
Minutter i R15 (fakta, ikke vurdert her): Van Hecke 0, Barry 62, Barnes 75, Isak 79; de andre 11 spilte 90.

Kjøpspris: Gibbs-White 8,0 fra `transfers.json` (R15). De 14 andre har samme kjøpspris som i `gw15/data/salgspriser.json` (siste
`element_in_cost` utenom Free Hit-radene i R14; Haaland R1-pris fra `element-summary`). Salgspris = kjøpspris + halvparten av økningen,
rundet ned til 0,1; ved prisfall er salgspris lik nåpris. Tabellen står i `data/salgspriser.json` (samme format som gw15; `posisjon_gw15`
er plassen i `picks_gw15.json`, `pris_ved_r15` prisen ved R15-fristen, `napris_gw15` og `salgspris_gw15` fra gw15-hentingen).

Prisendringer siden gw15-hentingen (8. des 13:21 UTC): Gabriel 8,2 → 8,3, Barnes 6,4 → 6,5, Ødegaard 6,6 → 6,7, Groß 6,4 → 6,3,
Isak 9,4 → 9,3. Ifølge `cost_change_event` kom alle fem etter R15-fristen. Salgspris: Gabriel 8,0 → 8,1 og Ødegaard 6,6 → 6,7;
de andre uendret (Barnes og Groß fordi halve endringen rundes ned, Isak 9,2 fortsatt over kjøpspris). Tavernier (solgt) er nå 6,9.
Netto overganger (`transfers_in_event` − `transfers_out_event`, fakta; antatt telt siden R15-fristen): Ødegaard +236 542, Groß +97 702,
Haaland +62 955, Gabriel +61 468, De Cuyper +57 456, Trafford +56 653, Silva +32 485, Justin +14 377, Tzolakis +8 247;
Isak −243 771, Van Hecke −201 304, Barnes −43 794, Gibbs-White −26 857, Barry −23 393, Rudoni −15 133.

## Regler (fra `game_config`, ikke fra hukommelse)

Uendret fra gw15 (`game_config.scoring` og `game_config.rules` er identiske med `gw15/data/bootstrap.json`).

- 15 spillere, 11 på banen, maks 3 per klubb, budsjett 100,0.
- Gratisbytter: maks 5 lagret (`max_extra_free_transfers: 4`); ekstra bytter koster 4 poeng (standard; ikke i API-et).
- Salgsgebyr 50 % av prisstigning (`rules.transfers_sell_on_fee: 0.5`).
- Chips: hele første sett er brukt (TC R3, WC R9, BB R11, FH R14). Andre sett (WC, FH, BB, TC) kan brukes fra R20.
- Poeng 2026/27: mål GKP 10, DEF 6, MID 5, FWD 4; assist 3; nullet GKP/DEF 4, MID 1; −1 per 2 innslupne (GKP/DEF); 1 per 3 redninger;
  straffe redd 5, bom −2; gult −1, rødt −3, selvmål −2; defensive contribution 2 poeng (DEF, MID, FWD); spilletid 1 / 2 (60+ min).
- Kjent avvik (fra gw08): `config/scoring.yaml` sier keepermål = 6, API-et sier 10.

## Gratisbytter (beregnet, ikke verifisert)

Fra `entry_history.json` (+1 per runde, maks 5, minus brukte; chipruker gir ikke +1, empirisk kontrollert i
`gw15/claude/gratisbytter_etter_chip.py`): … R13 2 → R14 1 (Free Hit, ingen brukt, ingen +1) → R15 1 (1 brukt, ingen trekk) →
**R16: 1 gratisbytte.** Hadde R15 likevel hatt 2 (hvis chipregelen ikke gjaldt), ville R16 hatt 2. Det offentlige API-et oppgir ikke
antallet; Simen ser riktig tall i appen under «Transfers».

## Gitt av Simen, ikke kontrollerbart offentlig

| Opplysning | Status |
|---|---|
| Hva Simen gjorde i R15 | Ikke opplyst. Offentlig kontroll: som anbefalt (bytte, ellever, kaptein, vise, benkrekkefølge) |
| Bytter etter R15-fristen | Ingen opplyst. Offentlige data viser laget ved R15-fristen; bytter gjort etter det, før R16-fristen, syns ikke |
| Antall gratisbytter | Ikke opplyst. 1 etter beregningen over |

## Antakelser (ikke verifisert)

- Gratisbytter i R16 = 1 (beregnet; chipregelen er empirisk avklart i gw15).
- Straffen for ekstra bytter er 4 poeng (ikke i API-et).
- Ingen nye doble/blanke runder før R19. Ingen er lagt inn i `fixtures.json` nå; cupkamper kan likevel flytte ligakamper senere.
- Skadevurdering utover API-flaggene (Van Hecke) er ikke gjort her; den hører til `claude/forutsetninger.md`.

## Avvik

- **Ingen feil.** Sjekksummene i `gw15/prognose/SHA256SUMS` er OK (6 av 6). Prognosen ble frosset 2026-12-08 15:47 UTC og committet
  20:20 UTC (`3b61e34`), før fristen 12. des 13:30 UTC.
- Bank, verdi og salgspriser går opp: `value` 1023 = 102,2 + 0,1, og utsalgsprisen for Tavernier i `transfers.json` (6,6) er lik
  salgsprisen i `gw15/data/salgspriser.json`.
- `entry.json` og `entry_history.json` er uenige med én plass om samlet rank (115 669 / 115 670). Ubetydelig.
- **Kalibreringsloggen:** R15 er lagt inn med `oppdater.py` (uendret skript), 287 rader. `i_tropp` og `kaptein` bygger på `picks_gw15.json`.
- Merknad: `curl`-løkken for `element-summary` ga 331 svar med HTTP 200. Kalibreringsskriptet er kjørt med `~/opt/anaconda3/bin/python3`.
