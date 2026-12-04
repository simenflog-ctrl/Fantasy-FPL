# Datagrunnlag runde 14, 2026/27

Hentet fra det offentlige FPL-API-et 2026-12-04 08:51 UTC (`data/fetched_at.txt`, tidspunktet ved start av hentingen) av agenten
`fpl-datagrunnlag`. Det er en automatisk kjøring fredag 4. desember, og Simen har ikke gitt noen opplysninger.
Råfilene ligger i `data/` (fryst etter henting). Ingen innlogging er brukt, bare GET-kall.
`data/element_summary/` har 308 filer: alle spillerne med ≥ 300 minutter (hele egen tropp er med blant dem). Alle filer er gyldig JSON
med `history`, `history_past` og `fixtures`.
`data/live_gw13.json` (faktiske poeng R13) og `data/picks_gw13.json` er hentet samtidig til evalueringen i steg 2. I tillegg er
`data/live_gw12_endelig.json` hentet for å kontrollere de foreløpige R12-tallene i kalibreringsloggen (se avvik).

**Runde 13 er ikke offisielt avsluttet.** I `bootstrap.json` har R13 `is_current` = true, `finished` = false og `data_checked` = false.
Alle ti R13-kamper har `finished_provisional` = true (90 minutter spilt), men `finished` = false. Bonus står i `fixtures.json` for alle
ti kampene. Poengene fra R13 er derfor **foreløpige** og kan endres når runden sjekkes. R12 er nå `finished` og `data_checked`.

## Verifisert mot FPL-API

| Fakta | Verdi | Kilde |
|---|---|---|
| Sesong | 2026/27 | `bootstrap.json` → `game_config.settings.static_content_url` (`.../2026_27/`) |
| Siste spilte runde | 13, foreløpig (se over). R12 er `finished` og `data_checked` | `bootstrap.json` events, `fixtures.json` |
| Neste runde og frist | **Runde 14, lørdag 2026-12-05 11:00 UTC (12:00 norsk tid, CET)** | `bootstrap.json` events (`is_next`) |
| Første og siste R14-kamp | CHE–LIV lørdag 5. des 12:30 UTC (13:30 norsk tid); fem kamper lørdag 15:00 UTC, NFO–BHA 17:30, BRE–MCI 20:00; søndag 6. des EVE–FUL og NEW–SUN 14:00, siste er TOT–ARS 16:30 UTC | `fixtures.json` |
| Senere frister (UTC; norsk tid = UTC + 1) | R15 lør 12. des 13:30, R16 lør 19. des 11:00, R17 lør 26. des 11:00, R18 tir 29. des 18:00, R19 fre 1. jan 2027 18:30, R20 tir 5. jan 18:00, R21 lør 16. jan 11:00 | `bootstrap.json` events |
| Prisjusteringer | **2026-12-05 00:00 UTC (01:00 norsk tid, natt til lørdag): den eneste før R14-fristen.** 6. og 7. des 00:00 UTC er etter fristen | `game_config.settings.price_change_deadlines` |
| Lag | lifegivesyoulammens (7089878), **830 poeng** (foreløpig), rank **163 349** (fra 357 893 etter R12) | `entry.json`, `entry_history.json` |
| R13 | **66 poeng** (foreløpig), rundens rank 144 778. Ingen chip, ingen autobytter, 8 poeng på benken. Summen av egne spillere i `live_gw13.json` med kapteinen dobbelt er også 66. `entry.json` og `entry_history.json` er enige denne gangen | `entry.json`, `picks_gw13.json`, `live_gw13.json` |
| Bank | **£1,5m** | `picks_gw13.json` entry_history.bank = 15 (også `entry.json` last_deadline_bank = 15) |
| Lagverdi | Markedsverdi nå £100,6m; salgsverdi £98,5m + bank = **£100,0m**. API `value` ved R13: 1020 = markedsverdi 100,5 ved R13 (rundepris i `element-summary`) + bank 1,5 (stemmer) | `salgspriser.json`, `entry_history.json` |
| Brukte chips | Triple Captain (R3), Wildcard (R9), Bench Boost (R11). Ingen i R13 | `entry_history.json` chips, `picks_gw13.json` active_chip = null |
| Tilgjengelige chips | **Bare Free Hit 1** (til og med R19). Andre sett (WC, FH, BB, TC) R20–R38 | `bootstrap.json` chips |
| Byttehistorikk | R3: 1, R4: 1, R5: 1, R6: 2, R7: 0, R8: 1, R9: 0 (wildcard), R10: 0, R11: 1, R12: 2, **R13: 2**. Ingen trekk noen runde | `entry_history.json`; `last_deadline_total_transfers` = 11 |
| Blanke/doble runder | **Ingen i R14–R38** slik oppsettet står nå: alle 380 kamper har runde, og alle 20 lag har nøyaktig én kamp i hver runde R14–R38. Ingen kamp har endret runde eller avspark siden gw13-hentingen (30. nov) | `fixtures.json` mot `gw13/data/fixtures.json` |
| Flagg i egen tropp | **Ingen.** Alle 15 har status `a` og tom nyhet. Van Hecke, Rudoni, Haaland og Isak har `chance_of_playing_next_round` = 100 uten nyhet (som forrige uke); de andre har null. Ingen har sjanse under 100 % | `bootstrap.json` |

### R13: hva Simen faktisk gjorde (kontroll mot `gw13/beslutning.md`)

Simen har ikke sagt noe om R13. Kontrollert i offentlige data:

| | Anbefalt (`gw13/beslutning.md`) | Faktisk (`picks_gw13.json`, `transfers.json`) |
|---|---|---|
| Bytter | Bogle → Silva, Mbeumo → Barnes (2 gratisbytter) | **Bogle → Silva** (salg 4,8, kjøp 5,1) og **Mbeumo → Barnes** (salg 7,7, kjøp 6,0), gjort 30. nov 17:53 UTC, **før** prisjusteringen 1. des 00:00 UTC. event_transfers 2, kostnad 0. Ingen andre nye rader i `transfers.json` |
| Chip | Ingen | Ingen |
| Ellever | Tzolakis; Gabriel, Van Hecke, Silva; Tavernier, Groß, Rudoni, Barnes; Barry, Isak, Haaland (3-4-3) | **Samme** (annen rekkefølge på midtbanen i `picks`) |
| Kaptein / visekaptein | Haaland / Tavernier | **Haaland / Isak** |
| Benk | Trafford; 1. Ødegaard, 2. De Cuyper, 3. Justin | **Trafford; 1. De Cuyper, 2. Ødegaard, 3. Justin** |
| Bank | £1,5m | £1,5m |

**Bytter, ellever og kaptein som anbefalt.** Avvik bare i visekaptein (Isak for Tavernier) og rekkefølgen på benken (De Cuyper foran
Ødegaard). Ingen av avvikene påvirket poengene: Haaland spilte, og ingen i elleveren hadde 0 minutter. Resultatet er 66, det samme som
den anbefalte planen (se `claude/evaluering-forrige.md`).

Bankkontroll: 0,1 + 4,8 + 7,7 − 5,1 − 6,0 = **1,5**, som API-et. `element_out_cost` i `transfers.json` (Bogle 48, Mbeumo 77) er lik
salgsprisene i `gw13/data/salgspriser.json`.

### Tropp etter runde 13 (rekkefølge = `picks_gw13.json`)

| # | Spiller | Lag | Pos | Kjøpt | Nå | Salg | Status | R14-kamp | R15-kamp |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Tzolakis | HUL | GKP | 4.7 | 4.7 | 4.7 | a | BOU (b) | TOT (h) |
| 2 | Gabriel | ARS | DEF | 7.9 | 8.1 | 8.0 | a | TOT (b) | BOU (h) |
| 3 | Van Hecke | TOT | DEF | 5.1 | 5.3 | 5.2 | a | ARS (h) | HUL (b) |
| 4 | Silva | BOU | DEF | 5.1 | 5.2 | 5.1 | a | HUL (h) | ARS (b) |
| 5 | Barnes | NEW | MID | 6.0 | 6.2 | 6.1 | a | SUN (h) | IPS (b) |
| 6 | Groß | BHA | MID | 5.7 | 6.4 | 6.0 | a | NFO (b) | EVE (h) |
| 7 | Tavernier (V anbefalt) | BOU | MID | 6.2 | 6.9 | 6.5 | a | HUL (h) | ARS (b) |
| 8 | Rudoni | COV | MID | 4.9 | 5.0 | 4.9 | a | MUN (b) | AVL (h) |
| 9 | Haaland (C) | MCI | FWD | 15.5 | 15.7 | 15.6 | a | BRE (b) | CHE (h) |
| 10 | Barry | EVE | FWD | 5.6 | 5.7 | 5.6 | a | FUL (h) | BHA (b) |
| 11 | Isak (V) | LIV | FWD | 9.1 | 9.5 | 9.3 | a | CHE (b) | LEE (h) |
| 12 | Trafford | LEE | GKP | 5.0 | 5.1 | 5.0 | a | IPS (h) | LIV (b) |
| 13 | De Cuyper | BHA | DEF | 5.3 | 5.6 | 5.4 | a | NFO (b) | EVE (h) |
| 14 | Ødegaard | ARS | MID | 6.7 | 6.6 | 6.6 | a | TOT (b) | BOU (h) |
| 15 | Justin | LEE | DEF | 4.5 | 4.6 | 4.5 | a | IPS (h) | LIV (b) |

**Salgsverdi 98,5 + bank 1,5 = 100,0.**

Lagbegrensning: to hver fra ARS (Gabriel, Ødegaard), BOU (Silva, Tavernier), BHA (Groß, De Cuyper) og LEE (Trafford, Justin);
én fra HUL, TOT, NEW, COV, MCI, EVE og LIV. Ingen klubb er full.
Alle 15 har én kamp i R14 og R15. Egne spillere møter hverandre i R14 i BOU–HUL (Silva og Tavernier mot Tzolakis) og TOT–ARS
(Van Hecke mot Gabriel og Ødegaard), og i R15 i ARS–BOU (Gabriel og Ødegaard mot Silva og Tavernier) og TOT–HUL (Van Hecke mot Tzolakis).
Minutter i R13 under 60 (fakta, ikke vurdert her): Tavernier 28, Van Hecke 45, Justin 45 (benk). API-et har ingen flagg eller nyhet
på noen av dem. Vurderingen hører til `claude/forutsetninger.md`.

Kjøpspris er utledet på nytt fra rådataene: siste `element_in_cost` i `transfers.json` (Silva og Barnes R13, Justin R12, Van Hecke R11,
ti fra R9, Tavernier R8, Groß R5) og R1-pris i `element-summary` for Haaland, som har vært i troppen siden R1. De tretten som også var i
troppen forrige uke, har samme kjøpspris som i `gw13/data/salgspriser.json`.
Salgspris = kjøpspris + halvparten av økningen, rundet ned til 0,1; ved prisfall er salgspris lik nåpris. Tabellen står i `data/salgspriser.json`.

Prisendringer siden gw13-hentingen (30. nov): Silva 5,1 → 5,2 og Barnes 6,0 → 6,2 (begge etter kjøpet), Tavernier 6,8 → 6,9,
Isak 9,4 → 9,5, Ødegaard 6,7 → 6,6. Salgspris: Isak +0,1 (9,2 → 9,3), Ødegaard −0,1 (6,7 → 6,6), Barnes 6,1 og Silva 5,1 (ny);
Tavernier uendret 6,5 (halve økningen 0,35 rundes ned). Salgsverdien er 98,5
(R13: 99,8 − Bogle 4,8 − Mbeumo 7,7 + Silva 5,1 + Barnes 6,0 = 98,4; så Barnes +0,1, Isak +0,1, Ødegaard −0,1 = 98,5).

## Regler (fra `game_config`, ikke fra hukommelse)

Uendret fra gw13 (`game_config.scoring` og `game_config.rules` er identiske med `gw13/data/bootstrap.json`).

- 15 spillere, 11 på banen, maks 3 per klubb, budsjett 100,0.
- Gratisbytter: maks 5 lagret (`max_extra_free_transfers: 4`); ekstra bytter koster 4 poeng (standard; ikke i API-et).
- Salgsgebyr 50 % av prisstigning (`rules.transfers_sell_on_fee: 0.5`).
- Chips: FH1 må brukes innen R19. TC1, WC1 og BB1 er brukt.
- Poeng 2026/27: mål GKP 10, DEF 6, MID 5, FWD 4; assist 3; nullet GKP/DEF 4, MID 1; −1 per 2 innslupne (GKP/DEF); 1 per 3 redninger;
  straffe redd 5, bom −2; gult −1, rødt −3, selvmål −2; defensive contribution 2 poeng (DEF, MID, FWD); spilletid 1 / 2 (60+ min).
- Kjent avvik (fra gw08): `config/scoring.yaml` sier keepermål = 6, API-et sier 10.

## Gratisbytter (beregnet, ikke verifisert)

Fra `entry_history.json` (+1 per runde, maks 5, minus brukte): R2 1 → R3 2 → R4 2 → R5 2 → R6 2 → R7 1 → R8 2 → R9 2 (wildcard) →
R10 2 (antatt) → R11 3 (antatt) → R12 3 (antatt) → R13 2 (antatt) → **R14 1 (antatt)**. I R13 ble to gratisbytter brukt
(event_transfers 2, kostnad 0): 2 − 2 + 1 = 1.

- **Antakelse: 1 gratisbytte i R14.** Usikkerheten fra wildcarden i R9 går fortsatt videre: hadde Simen 3 i R13 (wildcardrunden ga +1),
  har han **2** nå. At to bytter i R13 kostet 0 poeng, utelukker at han hadde 1 i R13; den lave grenen fra gw13 (nullstilling) er dermed
  utelukket, og **1 er minimum**. Det offentlige API-et oppgir ikke antallet. Simen ser riktig tall i appen under «Transfers».

## Gitt av Simen, ikke kontrollerbart offentlig

| Opplysning | Status |
|---|---|
| Hva Simen gjorde i R13 | Ikke opplyst (automatisk kjøring). Offentlig kontroll: bytter, ellever og kaptein som anbefalt; visekaptein Isak og benkrekkefølge De Cuyper–Ødegaard avviker (se over) |
| Bytter etter R13-fristen | Ingen opplyst. Offentlige data viser laget ved R13-fristen; bytter gjort etter det, før R14-fristen, syns ikke |
| Antall gratisbytter | Ikke opplyst. Antatt 1 (se over) |

## Antakelser (ikke verifisert)

- Gratisbytter i R14 = 1 (eventuelt 2 avhengig av wildcardregelen).
- Straffen for ekstra bytter er 4 poeng (ikke i API-et).
- R13-poengene i `live_gw13.json` er endelige nok til evaluering; de kan endres litt når runden får `data_checked`.
  (R12-poengene endret seg ikke ved den offisielle sjekken, se avvik.)
- Ingen nye doble/blanke runder før R19. Ingen er lagt inn i `fixtures.json` nå; cupkamper kan likevel flytte ligakamper senere.
- Skadevurdering utover API-flaggene er ikke gjort her; den hører til `claude/forutsetninger.md`.

## Avvik

- **R13 er ikke offisielt ferdig** (`finished` og `data_checked` = false; alle kamper `finished_provisional`). Evalueringen er merket
  FORELØPIG. Bonus er med for alle ti kampene.
- **R13 er lagt inn i `samarbeid/kalibrering/logg.csv`** (276 rader) fordi alle R13-kamper er ferdigspilt (`finished_provisional`), etter
  hovedagentens instruks og som med R12 i gw13. `oppdater.py` krever ikke ferdig runde og nekter bare en runde som allerede finnes; endres
  poeng ved den offisielle sjekken, blir R13-radene stående med de foreløpige tallene til noen bevisst retter dem.
- **R12-kontroll:** endelig `event/12/live/` (`data/live_gw12_endelig.json`) er identisk med den foreløpige `gw13/data/live_gw12.json`
  i poeng og minutter for alle spillere. R12-radene i kalibreringsloggen er dermed riktige.
- **Utdaterte tall løst:** forrige uke viste `entry_history.json` utdaterte R12-tall (19 poeng). Nå er R12 = 56 og R13 = 66 i begge
  endepunktene. `bootstrap.json` har R13 `average_entry_score` = 39 og `highest_score` = 111 (runden er ikke sjekket).
- Sjekksummene i `gw13/prognose/SHA256SUMS` er OK (6 av 6). Prognosen ble frosset 2026-11-30 20:18 UTC og committet 20:21 UTC
  (`4a0e05d`), før fristen 1. des 18:30 UTC.
- Avvik fra anbefalingen i R13: visekaptein Isak (anbefalt Tavernier) og benkrekkefølge. Ingen poengeffekt.
- Merknad: `curl`-løkken for `element-summary` feilet første gang fordi zsh ikke deler ord i variabelen (samme som forrige uke); kjørt på
  nytt i `bash`. `fetched_at.txt` er fra starten av hentingen (08:51:03 UTC); alle filer er hentet 08:51–ca. 08:55 UTC.
- Merknad: kalibreringsskriptet trenger pandas; det ble kjørt med `~/opt/anaconda3/bin/python3` som forrige uke. Skriptet er ikke endret.
