# Datagrunnlag runde 13, 2026/27

Hentet fra det offentlige FPL-API-et 2026-11-30 07:42 UTC (`data/fetched_at.txt`, tidspunktet ved start av hentingen) av agenten
`fpl-datagrunnlag`. Det er en automatisk kjøring mandag 30. november, og Simen har ikke gitt noen opplysninger.
Råfilene ligger i `data/` (fryst etter henting). Ingen innlogging er brukt, bare GET-kall.
`data/element_summary/` har 297 filer: alle spillerne med ≥ 300 minutter (hele egen tropp er med blant dem). Alle filer er gyldig JSON
med `history`, `history_past` og `fixtures`.
`data/live_gw12.json` (faktiske poeng R12) og `data/picks_gw12.json` er hentet samtidig til evalueringen i steg 2.

**Runde 12 er ikke offisielt avsluttet.** I `bootstrap.json` har R12 `finished` = false og `data_checked` = false. Alle ti R12-kamper har
`finished_provisional` = true (90 minutter spilt), men `finished` = false. Bonus står i `live_gw12.json` for alle ti kampene (6 eller 7 per
kamp, 7 ved delt plass). Poengene fra R12 er derfor **foreløpige** og kan endres når runden sjekkes.

## Verifisert mot FPL-API

| Fakta | Verdi | Kilde |
|---|---|---|
| Sesong | 2026/27 | `bootstrap.json` → `game_config.settings.static_content_url` (`.../2026_27/`) |
| Siste spilte runde | 12, foreløpig (se over). R11 er `finished` og `data_checked` | `bootstrap.json` events, `fixtures.json` |
| Neste runde og frist | **Runde 13, tirsdag 2026-12-01 18:30 UTC (19:30 norsk tid, CET)**. Midtukerunde | `bootstrap.json` events (`is_next`) |
| Første og siste R13-kamp | COV–IPS tirsdag 1. des 20:00 UTC (21:00 norsk tid, 90 minutter etter fristen); åtte kamper onsdag 2. des 19:30/20:15 UTC; siste er TOT–FUL torsdag 3. des 20:00 UTC | `fixtures.json` |
| Senere frister (UTC; norsk tid = UTC + 1) | R14 lør 5. des 11:00, R15 lør 12. des 13:30, R16 lør 19. des 11:00, R17 lør 26. des 11:00, R18 tir 29. des 18:00, R19 fre 1. jan 2027 18:30, R20 tir 5. jan 18:00, R21 lør 16. jan 11:00 | `bootstrap.json` events |
| Prisjusteringer | **2026-12-01 00:00 UTC (01:00 norsk tid, natt til tirsdag): den eneste før R13-fristen.** 2. og 3. des 00:00 UTC er etter fristen | `game_config.settings.price_change_deadlines` |
| Lag | lifegivesyoulammens (7089878), **764 poeng** (foreløpig), rank **351 635** (fra 403 909 etter R11) | `entry.json` (`summary_overall_points`, `summary_overall_rank`) |
| R12 | **56 poeng** (foreløpig; `entry.json` `summary_event_points`), rundens rank 1 732 295. Ingen chip, ingen autobytter. Summen av egne spillere i `live_gw12.json` med kapteinen dobbelt er også 56 | `entry.json`, `picks_gw12.json`, `live_gw12.json` |
| Bank | **£0,1m** | `picks_gw12.json` entry_history.bank = 1 (også `entry.json` last_deadline_bank = 1) |
| Lagverdi | Markedsverdi nå £101,7m; salgsverdi £99,8m + bank = **£99,9m**. API `value` ved R12: 1015 = markedsverdi 101,4 ved R12 (rundepris i `element-summary`) + bank 0,1 (stemmer) | `salgspriser.json`, `entry_history.json` |
| Brukte chips | Triple Captain (R3), Wildcard (R9), Bench Boost (R11). Ingen i R12 | `entry_history.json` chips, `picks_gw12.json` active_chip = null |
| Tilgjengelige chips | **Bare Free Hit 1** (til og med R19). Andre sett (WC, FH, BB, TC) R20–R38 | `bootstrap.json` chips |
| Byttehistorikk | R3: 1, R4: 1, R5: 1, R6: 2, R7: 0, R8: 1, R9: 0 (wildcard), R10: 0, R11: 1, **R12: 2**. Ingen trekk noen runde | `entry_history.json`; `last_deadline_total_transfers` = 9 |
| Blanke/doble runder | **Ingen i R13–R38** slik oppsettet står nå: alle 380 kamper har runde, og alle 20 lag har én kamp i hver runde R13–R38. Ingen kamp har endret runde eller avspark siden gw12-hentingen (26. nov) | `fixtures.json` mot `gw12/data/fixtures.json` |
| Flagg i egen tropp | **Bogle (LEE): status `s`, «Suspended until 5 Dec», sjanse neste runde 0 %.** Femte gule kort i R12 (gule i R3, R5, R8, R11 og R12; nyheten lagt inn 28. nov 16:30 UTC). Utestengt i R13 (MCI borte). Alle andre 14 har status `a` og tom nyhet; Haaland, Isak, Van Hecke og Rudoni har `chance_of_playing_next_round` = 100 uten nyhet | `bootstrap.json`, `element_summary/330.json` |

### R12: hva Simen faktisk gjorde (kontroll mot `gw12/beslutning.md`)

Simen har ikke sagt noe om R12. Kontrollert i offentlige data:

| | Anbefalt (`gw12/beslutning.md`) | Faktisk (`picks_gw12.json`, `transfers.json`) |
|---|---|---|
| Bytter | Dasilva → Justin, Silva → Bogle (2 gratisbytter) | **Dasilva → Justin** (4,0 → 4,5) og **Silva → Bogle** (5,0 → 4,8), gjort 27. nov 07:46 UTC, etter prisjusteringen kl. 00:00 UTC (Bogle var ikke steget). event_transfers 2, kostnad 0. Ingen andre nye rader i `transfers.json` |
| Chip | Ingen | Ingen |
| Ellever | Trafford; Gabriel, De Cuyper, Bogle, Justin; Tavernier, Groß, Mbeumo; Barry, Isak, Haaland (4-3-3) | **Samme** |
| Kaptein / visekaptein | De Cuyper / Haaland | **Haaland / Isak** |
| Benk | Tzolakis; Ødegaard, Van Hecke, Rudoni | **Samme, samme rekkefølge** |
| Bank | £0,1m | £0,1m |

**Bytter, ellever og benk som anbefalt. Avvik i kaptein og visekaptein:** Haaland (9 poeng) i stedet for De Cuyper (2). Avviket ga
+7 poeng: 56 mot 49 for den anbefalte planen (se `claude/evaluering-forrige.md`).

### Tropp etter runde 12 (rekkefølge = `picks_gw12.json`)

| # | Spiller | Lag | Pos | Kjøpt | Nå | Salg | Status | R13-kamp | R14-kamp |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Trafford | LEE | GKP | 5.0 | 5.1 | 5.0 | a | MCI (b) | IPS (h) |
| 2 | Gabriel | ARS | DEF | 7.9 | 8.1 | 8.0 | a | BRE (b) | TOT (b) |
| 3 | De Cuyper | BHA | DEF | 5.3 | 5.6 | 5.4 | a | BOU (b) | NFO (b) |
| 4 | Bogle | LEE | DEF | 4.8 | 4.9 | 4.8 | **s (0 %)** | MCI (b), utestengt | IPS (h) |
| 5 | Justin | LEE | DEF | 4.5 | 4.6 | 4.5 | a | MCI (b) | IPS (h) |
| 6 | Mbeumo | MUN | MID | 8.0 | 7.7 | 7.7 | a | NEW (b) | COV (h) |
| 7 | Groß | BHA | MID | 5.7 | 6.4 | 6.0 | a | BOU (b) | NFO (b) |
| 8 | Tavernier | BOU | MID | 6.2 | 6.8 | 6.5 | a | BHA (h) | HUL (h) |
| 9 | Haaland (C) | MCI | FWD | 15.5 | 15.7 | 15.6 | a | LEE (h) | BRE (b) |
| 10 | Barry | EVE | FWD | 5.6 | 5.7 | 5.6 | a | AVL (b) | FUL (h) |
| 11 | Isak (V) | LIV | FWD | 9.1 | 9.4 | 9.2 | a | SUN (h) | CHE (b) |
| 12 | Tzolakis | HUL | GKP | 4.7 | 4.7 | 4.7 | a | NFO (h) | BOU (b) |
| 13 | Ødegaard | ARS | MID | 6.7 | 6.7 | 6.7 | a | BRE (b) | TOT (b) |
| 14 | Van Hecke | TOT | DEF | 5.1 | 5.3 | 5.2 | a | FUL (h) | ARS (h) |
| 15 | Rudoni | COV | MID | 4.9 | 5.0 | 4.9 | a | IPS (h) | MUN (b) |

Lagbegrensning: **LEE er full (3: Trafford, Bogle, Justin).** To hver fra ARS og BHA; én fra MUN, BOU, MCI, EVE, LIV, HUL, TOT og COV.
Alle 15 har én kamp i R13 og R14. Egne spillere møter hverandre i R13 i MCI–LEE (Haaland mot Trafford, Bogle og Justin) og BOU–BHA
(Tavernier mot De Cuyper og Groß), og i R14 i TOT–ARS (Van Hecke mot Gabriel og Ødegaard).
Med Bogle utestengt har troppen fire friske forsvarere i R13 (Gabriel, De Cuyper, Justin, Van Hecke). Minutter i R12 under 60:
Mbeumo 45, Ødegaard 57 (benk). Vurderingen hører til `claude/forutsetninger.md`.

Kjøpspris er utledet på nytt fra rådataene: siste `element_in_cost` i `transfers.json` (Bogle og Justin R12, Van Hecke R11, ti fra R9,
Tavernier R8, Groß R5) og R1-pris i `element-summary` for Haaland og Mbeumo, som har vært i troppen siden R1. De tretten som også var i
troppen forrige uke, har samme kjøpspris som i `gw12/data/salgspriser.json`.
Salgspris = kjøpspris + halvparten av økningen, rundet ned til 0,1; ved prisfall er salgspris lik nåpris. Tabellen står i `data/salgspriser.json`.

Prisendringer siden gw12-hentingen (26. nov): De Cuyper 5,5 → 5,6, Groß 6,3 → 6,4, Van Hecke 5,2 → 5,3, Bogle 4,8 → 4,9 og
Justin 4,5 → 4,6 (begge etter kjøpet), Mbeumo 7,8 → 7,7, Haaland 15,8 → 15,7. Salgspris: Mbeumo −0,1 (7,8 → 7,7), Van Hecke +0,1
(5,1 → 5,2); de andre er uendret (De Cuyper 5,4 og Groß 6,0 står fordi halve økningen rundes ned). Salgsverdien er 99,8
(R12: 99,5 − Silva 5,0 − Dasilva 4,0 + Bogle 4,8 + Justin 4,5 = 99,8 før prisendringene; Mbeumo −0,1 og Van Hecke +0,1 går opp i opp).

## Regler (fra `game_config`, ikke fra hukommelse)

Uendret fra gw12 (`game_config.scoring` og `game_config.rules` er identiske med `gw12/data/bootstrap.json`).

- 15 spillere, 11 på banen, maks 3 per klubb, budsjett 100,0.
- Gratisbytter: maks 5 lagret (`max_extra_free_transfers: 4`); ekstra bytter koster 4 poeng (standard; ikke i API-et).
- Salgsgebyr 50 % av prisstigning (`rules.transfers_sell_on_fee: 0.5`).
- Chips: FH1 må brukes innen R19. TC1, WC1 og BB1 er brukt.
- Poeng 2026/27: mål GKP 10, DEF 6, MID 5, FWD 4; assist 3; nullet GKP/DEF 4, MID 1; −1 per 2 innslupne (GKP/DEF); 1 per 3 redninger;
  straffe redd 5, bom −2; gult −1, rødt −3, selvmål −2; defensive contribution 2 poeng (DEF, MID, FWD); spilletid 1 / 2 (60+ min).
- Kjent avvik (fra gw08): `config/scoring.yaml` sier keepermål = 6, API-et sier 10.

## Gratisbytter (beregnet, ikke verifisert)

Fra `entry_history.json` (+1 per runde, maks 5, minus brukte): R2 1 → R3 2 → R4 2 → R5 2 → R6 2 → R7 1 → R8 2 → R9 2 (wildcard) →
R10 2 (antatt) → R11 3 (antatt) → R12 3 (antatt) → **R13 2 (antatt)**. I R12 ble to gratisbytter brukt (event_transfers 2, kostnad 0):
3 − 2 + 1 = 2.

- **Antakelse: 2 gratisbytter i R13.** Usikkerheten fra wildcarden i R9 er ikke løst og går videre: **3** hvis wildcardrunden ga +1,
  **1** hvis lagrede bytter ble nullstilt. Det offentlige API-et oppgir ikke antallet. Simen ser riktig tall i appen under «Transfers».
  At to bytter i R12 kostet 0 poeng, utelukker at han hadde færre enn 2 i R12, altså er 0 i R13 utelukket (1 var allerede minimum).

## Gitt av Simen, ikke kontrollerbart offentlig

| Opplysning | Status |
|---|---|
| Hva Simen gjorde i R12 | Ikke opplyst (automatisk kjøring). Offentlig kontroll: bytter, ellever og benk som anbefalt; kaptein Haaland og visekaptein Isak i stedet for De Cuyper og Haaland (se over) |
| Bytter etter R12-fristen | Ingen opplyst. Offentlige data viser laget ved R12-fristen; bytter gjort etter det, før R13-fristen, syns ikke |
| Antall gratisbytter | Ikke opplyst. Antatt 2 (se over) |

## Antakelser (ikke verifisert)

- Gratisbytter i R13 = 2 (1–3 avhengig av wildcardregelen).
- Straffen for ekstra bytter er 4 poeng (ikke i API-et).
- R12-poengene i `live_gw12.json` er endelige nok til evaluering; de kan endres litt når runden får `data_checked`.
- Ingen nye doble/blanke runder før R19. Ingen er lagt inn i `fixtures.json` nå; cupkamper kan likevel flytte ligakamper senere.
- Skadevurdering utover API-flaggene er ikke gjort her; den hører til `claude/forutsetninger.md`.

## Avvik

- **R12 er ikke offisielt ferdig** (`finished` og `data_checked` = false; alle kamper `finished_provisional`). Evalueringen er merket
  FORELØPIG. Bonus er med for alle ti kampene.
- **R12 er lagt inn i `samarbeid/kalibrering/logg.csv`** fordi alle R12-kamper er ferdigspilt (`finished_provisional`), etter hovedagentens
  instruks. Skriptet nekter å legge inn en runde på nytt; endres poeng ved den offisielle sjekken, blir R12-radene stående med de
  foreløpige tallene til noen bevisst retter dem.
- **Utdaterte R12-tall i to endepunkter:** `entry_history.json` (og `picks_gw12.json` entry_history) sier R12 = 19 poeng, totalt 727 og
  rank 375 588, mens `entry.json` sier 56 poeng, totalt 764 og rank 351 635. Summen av egne spillere i `live_gw12.json` er 56, så
  `entry.json` er brukt. Også `bootstrap.json` events har R12 `average_entry_score` = 11, som ser ut til å være et mellomstand-tall.
- Sjekksummene i `gw12/prognose/SHA256SUMS` er OK (4 av 4). Prognosen ble frosset 2026-11-26 08:48 UTC og committet 09:10 UTC, før
  fristen 27. nov 18:30 UTC. Eneste usporede innhold i gw12 er `codex/checkpoints/`, som ikke inngår i prognosen.
- Avvik fra anbefalingen i R12: kaptein Haaland og visekaptein Isak (anbefalt De Cuyper og Haaland). +7 poeng.
- Bogle, kjøpt i R12, er utestengt i R13 (femte gule kort i R12). Han hadde fire gule før R12.
- Dasilva, som ble solgt fordi en forhåndsomtale meldte ham skadet, spilte 90 minutter i R12 (0 poeng).
- Merknad: `curl`-løkken feilet første gang fordi zsh ikke deler ord i `set -- $p`; kjørt på nytt i `bash`. `fetched_at.txt` er skrevet
  på nytt ved den vellykkede hentingen (07:42:48 UTC).
- Merknad: kalibreringsskriptet trenger pandas; det ble kjørt med `~/opt/anaconda3/bin/python3` som forrige uke. Skriptet er ikke endret.
