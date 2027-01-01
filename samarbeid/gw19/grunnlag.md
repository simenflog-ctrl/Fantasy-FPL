# Datagrunnlag runde 19, 2026/27

Hentet fra det offentlige FPL-API-et 31. des 2026 10:26–10:59 UTC av Claude (`claude/hent_data.py`; agenten ble ikke brukt). 347 filer i
`data/element_summary/` (alle med ≥ 300 minutter). Simen har ikke gitt opplysninger. **Verifisert i API** der ikke annet står.

| Fakta | Verdi |
|---|---|
| Frist | **Runde 19, fredag 1. jan 2027 18:30 UTC (19:30 norsk tid)** |
| Senere frister (UTC) | R20 tir 5. jan 18:00, R21 lør 16. jan 11:00, R22 lør 23. jan 13:30 |
| Prisjusteringer | 1. jan 00:00 UTC er passert; neste 2. jan 00:00 UTC, etter fristen. Kontrollert etter justeringen: samme pris for troppen, Szoboszlai, Thiago og N. Jackson |
| R18 | 63 poeng, 21 på benken, snitt 56, høyeste 140. Alle ti kamper spilt, men runden var ikke `data_checked`: **foreløpig** |
| Totalt | 1170–1171 (API-et oppgir begge; `entry_history.json` / `entry.json`) |
| Bank | 3,9. Ingen bytter eller chip i R18 |
| Chips | TC R3, WC R9, BB R11, FH R14 er brukt. Nytt sett fra R20 |
| Blanke/doble runder | Ingen i R19–R38 |
| Regler | `scoring`, `rules` og `chips` like gw18 |

## Tropp (rekkefølge = `picks_gw18.json`)

| # | ID | Spiller | Lag | Pos | Kjøpt | Nå | Salg | Status | Gule | R19 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 385 | Trafford | LEE | GKP | 5.0 | 5.3 | 5.1 | a | 0 | EVE (h) |
| 2 | 4 | Gabriel | ARS | DEF | 7.9 | 8.4 | 8.1 | a | 3 | IPS (h) |
| 3 | 115 | De Cuyper | BHA | DEF | 5.3 | 5.9 | 5.6 | a | 4 | MUN (h) |
| 4 | 566 | Silva | BOU | DEF | 5.1 | 5.3 | 5.2 | a | 4 | AVL (h) |
| 5 | 453 | Barnes | NEW | MID | 6.0 | 6.8 | 6.4 | a | 1 | CHE (b) |
| 6 | 124 | Groß | BHA | MID | 5.7 | 6.4 | 6.0 | a | 4 | MUN (h) |
| 7 | 480 | Gibbs-White | NFO | MID | 8.0 | 7.9 | 7.9 | a | 0 | FUL (h) |
| 8 | 15 | Ødegaard | ARS | MID | 6.7 | 6.9 | 6.8 | a | 1 | IPS (h) |
| 9 | 411 | Haaland | MCI | FWD | 15.5 | 15.9 | 15.7 | a | 0 | TOT (h) |
| 10 | 346 | Calvert-Lewin | LEE | FWD | 6.5 | 6.6 | 6.5 | a | 3 | EVE (h) |
| 11 | 249 | Barry | EVE | FWD | 5.6 | 5.6 | 5.6 | a | 0 | LEE (b) |
| 12 | 572 | Tzolakis | HUL | GKP | 4.7 | 4.8 | 4.7 | a | 2 | SUN (b) |
| 13 | 183 | Rudoni | COV | MID | 4.9 | 5.0 | 4.9 | a | 1 | LIV (b) |
| 14 | 332 | Justin | LEE | DEF | 4.5 | 4.6 | 4.5 | a | 2 | EVE (h) |
| 15 | 539 | O'Nien | SUN | DEF | 3.9 | 3.9 | 3.9 | a | 4 | HUL (h) |

Salgsverdi 96,9 + bank 3,9 = 100,8. LEE har tre spillere og er full.

## Gratisbytter (beregnet, ikke verifisert)
R18: 1, ingen brukt → **R19: 2.** Appen viser riktig tall.

## Avvik og kontroller
- `gw17/prognose/SHA256SUMS` er OK. R18 har ingen frosset prognose og er ikke lagt inn i kalibreringsloggen.
- Poengfilene kommer fra botens uendrede kode i en isolert kopi, kjørt 31. des 15:42 UTC, etter alle 180 kamper. Botens egen kjøring samme dag
  (`0169eb8`) gir samme `player_matches.csv`. `expected_points.csv` avviker over 0,05 bare for Coyle og Milenković (nye flagg); høyst 0,004 for
  troppen og de undersøkte kjøpene. `--frys` er derfor ikke brukt.
- Bytter gjort etter R18-fristen syns ikke offentlig. Antatt ingen.
