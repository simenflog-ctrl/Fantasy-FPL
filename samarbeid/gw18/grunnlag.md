# Datagrunnlag runde 18, 2026/27

Hentet fra det offentlige FPL-API-et 29. des 2026 01:48 UTC (`data/fetched_at.txt`), etter siste prisjustering før fristen. Agenten
`fpl-datagrunnlag` hentet første versjon 28. des 11:53 UTC, men stoppet da maskinen gikk i dvale. Claude hentet alt på nytt, kontrollerte det
og skrev denne filen. `data/element_summary/` har 340 filer: alle spillere med ≥ 300 minutter. Simen har ikke gitt opplysninger.

**Runde 17 er offisielt avsluttet** (`finished` og `data_checked` = true). Poengene er endelige.

## Verifisert mot FPL-API

| Fakta | Verdi | Kilde |
|---|---|---|
| Neste runde og frist | **Runde 18, tirsdag 29. des 18:00 UTC (19:00 norsk tid)** | `bootstrap.json` |
| Senere frister (UTC) | R19 fre 1. jan 18:30, R20 tir 5. jan 18:00, R21 lør 16. jan 11:00, R22 lør 23. jan 13:30, R23 lør 30. jan 11:00 | `bootstrap.json` |
| Prisjusteringer | Neste 30. des 00:00 UTC, **etter fristen**. Ingen før den | `price_change_deadlines` |
| Lag | 1108 poeng, rank 161,563 (103 339 etter R16) | `entry.json` |
| R17 | **57 poeng**, 15 på benken, ingen autobytter, 0 i trekk. Rundesnitt 60, høyeste 136 | `picks_gw17.json` |
| Bytte i R17 | Isak → Calvert-Lewin, 25. des 11:01 UTC, ut 9,1, inn 6,5 | `transfers.json` |
| Bank | **3,9** (1,3 + 9,1 − 6,5) | `entry.json` |
| Chips | Første sett er brukt (TC R3, WC R9, BB R11, FH R14). Nytt sett av hver fra **R20** | `entry_history.json`, `bootstrap.json` |
| Blanke/doble runder | Ingen i R18–R38 | `fixtures.json` |
| Flagg i egen tropp | Ingen; alle 15 har status `a` | `bootstrap.json` |
| Regler | `scoring`, `rules` og `chips` identiske med gw17 (se `gw17/grunnlag.md`) | `bootstrap.json` |

### Tropp i R18 (rekkefølge = `picks_gw17.json`)

| # | ID | Spiller | Lag | Pos | Kjøpt | Nå | Salg | Status | Gule | R18 | R19 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 385 | Trafford | LEE | GKP | 5.0 | 5.2 | 5.1 | a | 0 | HUL (b) | EVE (h) |
| 2 | 4 | Gabriel | ARS | DEF | 7.9 | 8.4 | 8.1 | a | 3 | FUL (b) | IPS (h) |
| 3 | 115 | De Cuyper | BHA | DEF | 5.3 | 5.8 | 5.5 | a | 4 | TOT (b) | MUN (h) |
| 4 | 566 | Silva | BOU | DEF | 5.1 | 5.3 | 5.2 | a | 4 | CRY (b) | AVL (h) |
| 5 | 453 | Barnes | NEW | MID | 6.0 | 6.7 | 6.3 | a | 1 | NFO (h) | CHE (b) |
| 6 | 124 | Groß | BHA | MID | 5.7 | 6.4 | 6.0 | a | 4 | TOT (b) | MUN (h) |
| 7 | 480 | Gibbs-White | NFO | MID | 8.0 | 7.9 | 7.9 | a | 0 | NEW (b) | FUL (h) |
| 8 | 15 | Ødegaard | ARS | MID | 6.7 | 6.8 | 6.7 | a | 1 | FUL (b) | IPS (h) |
| 9 | 411 | Haaland | MCI | FWD | 15.5 | 15.9 | 15.7 | a | 0 | EVE (b) | TOT (h) |
| 10 | 346 | Calvert-Lewin | LEE | FWD | 6.5 | 6.5 | 6.5 | a | 3 | HUL (b) | EVE (h) |
| 11 | 249 | Barry | EVE | FWD | 5.6 | 5.7 | 5.6 | a | 0 | MCI (h) | LEE (b) |
| 12 | 572 | Tzolakis | HUL | GKP | 4.7 | 4.7 | 4.7 | a | 2 | LEE (h) | SUN (b) |
| 13 | 183 | Rudoni | COV | MID | 4.9 | 5.0 | 4.9 | a | 1 | BRE (h) | LIV (b) |
| 14 | 332 | Justin | LEE | DEF | 4.5 | 4.6 | 4.5 | a | 2 | HUL (b) | EVE (h) |
| 15 | 539 | O'Nien | SUN | DEF | 3.9 | 3.9 | 3.9 | a | 3 | MUN (b) | HUL (h) |

Markedsverdi 98.8. **Salgsverdi 96.6 + bank 3,9 = 100.5.** Salgspris = kjøpspris + halve økningen rundet ned til 0,1; ved prisfall lik nåpris.
Klubber: LEE har tre (Trafford, Justin, Calvert-Lewin) og er **full**. ARS og BHA har to hver.

## Gratisbytter (beregnet, ikke verifisert)

R17: 1 (1 brukt) → **R18: 1 gratisbytte.** API-et oppgir ikke tallet; appen viser det.

## Ikke kontrollerbart / antakelser

- Bytter gjort etter R17-fristen syns ikke offentlig. Antatt ingen.
- Straffen for ekstra bytter er 4 poeng (ikke i API-et).

## Avvik og kontroller

- `gw17/prognose/SHA256SUMS`: alle seks OK.
- Element-summary-minuttene stemmer med bootstrap for alle 340 filer (kontrollert 28. des; R17-poengene er uendret etterpå).
- Botens filer fra 28. des 16:12 UTC (`8e79533`) er etter alle R17-kampene. De er frosset i `motor/input/`. Claudes isolerte kjøring av samme
  kode 28. des ga identisk `player_matches.csv`.
