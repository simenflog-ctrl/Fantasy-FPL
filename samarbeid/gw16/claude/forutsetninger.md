# Forutsetninger runde 16 (Claude)

Skrevet 2026-12-17 ca. 12:02 UTC, før motorens og Codex' resultater er sett. Analysen ble startet automatisk av den planlagte oppgaven
torsdag 17. des, ca. 47 timer før fristen (lørdag 19. des 11:00 UTC, 12:00 norsk tid). Simen har ikke gitt opplysninger denne uken.
Pressekonferansene kommer trolig torsdag–fredag **[antakelse]**; lagnyhetene her er de som står i API-et torsdag kl. 11:57 UTC.

Kildeklasser: **[API]** = `data/bootstrap.json` m.fl. (hentet 17. des 11:57 UTC); **[antakelse]** = Claudes vurdering.

## Egen tropp

| Spiller | R16 | Status og kilde | Antatt |
|---|---|---|---|
| Tzolakis | MCI (b) | a, 90 min R15 [API] | Ingen overstyring |
| Trafford | FUL (h) | a [API] | Ingen overstyring |
| Gabriel | MUN (h) | a, 90 min [API] | Ingen overstyring |
| De Cuyper | IPS (h) | a, 90 min [API] | Ingen overstyring |
| Silva | COV (h) | a, 90 min (autobytte inn i R15) [API] | Ingen overstyring |
| Van Hecke | LIV (b) | **d, 75 %, «Illness»** (lagt inn 14. des), 0 min i R15 [API] | Ingen overstyring: motoren bruker API-ets 75 % |
| Justin | FUL (h) | a [API] | Ingen overstyring |
| Barnes | BRE (b) | a, 75 min [API] | Ingen overstyring |
| Ødegaard | MUN (h) | a, 90 min [API] | Ingen overstyring. Ødegaard-regelen gjelder (`behold: [15]`) |
| Gibbs-White | EVE (h) | a, 100 %, 90 min [API] | Ingen overstyring |
| Rudoni | BOU (b) | a, 90 min [API] | Ingen overstyring |
| Groß | IPS (h) | a, 90 min [API] | Ingen overstyring |
| Haaland | HUL (h) | a, 100 % [API] | Ingen overstyring |
| Isak | TOT (h) | a, 100 %, 79 min [API] | Ingen overstyring. Netto −244 000 overganger; mulig prisfall natt til fredag eller lørdag |
| Barry | NFO (b) | a, 62 min [API] | Ingen overstyring |

`claude/minutter_overstyring.csv` har ingen rader (bare kolonnelinjen).

## Andre nyheter som påvirker kjøpsuniverset [API]

João Pedro (CHE, i, ukjent), Saka (ARS, i, ventet tilbake 27. des), Virgil (LIV, d 50 %), Cunha (MUN, d 75 %), Ajer (BRE, d 75 %).
Motoren tar flaggene fra API-et; ingen overstyring.

## Kampprogram og belastning

- Ingen blanke eller doble runder i R16–R19 [API]. Horisont R16–R19 (motoren stopper ved chipvinduet; nytt chipsett fra R20).
- Julerundene R17 (26. des), R18 (29. des) og R19 (1. jan) kommer tett. Ingen lagfaktor for rotasjon [antakelse].

## Gratisbytter, bank og priser

- **1 gratisbytte** (beregnet i `grunnlag.md`; chipregelen er empirisk avklart i gw15). Bank **£0,1m** [API].
- Ingen chips før R20.
- Prisjusteringer 18. og 19. des 00:00 UTC (01:00 norsk tid), begge før fristen [API]. Van Hecke har −201 000 netto: et fall til 5,2
  gir salgspris 5,1 (fra 5,2), og da går et bytte til en spiller på 5,3 ikke lenger opp.

## Oppdatering 19. des (ny økt, før motorens tall er lest)

Økten 17. des stoppet før motoren hadde kjørt (se `grunnlag.md`, «Nyhenting 19. des»). Data er hentet på nytt 19. des 07:56 UTC
(`data/`; torsdagens uttak ligger i `data_17des/`). Endringer i lagnyhetene siden 17. des **[API]**:

| Spiller | 17. des | 19. des | Antatt |
|---|---|---|---|
| Van Hecke (TOT) | d, 75 %, «Illness» | **a, 100 %, ingen nyhet** | Ingen overstyring: frisk. Pris 5,3 → 5,2, salgspris 5,2 → 5,1 |
| Justin (LEE) | a | **d, 75 %, «Knock»** (lagt inn 17. des 15:30 UTC) | Ingen overstyring: motoren bruker 75 %. Han er siste forsvarer på benken |

Alle de andre 13 i troppen er uendret (status `a`). Prisjusteringene 18. og 19. des er gjort; neste er 20. des 00:00 UTC, etter fristen,
så prisene nå er prisene ved fristen **[API]**. `claude/minutter_overstyring.csv` har fortsatt ingen rader.
Pressekonferansene før R16 er holdt, men innholdet er ikke kontrollert utover API-flaggene **[antakelse: flaggene fanger de viktigste nyhetene]**.

Andre flaggendringer siden 17. des (spillere med ≥ 600 min) **[API]**: Lindelöf (AVL) ute (i, 0 %); Giles og McBurnie (HUL) ute (i, 0 %);
Mitchell (CRY) 25 %; Virgil (LIV) 50 → 25 %; Gudmundsson og Calvert-Lewin (LEE) 75 %; Martinez (MUN) 25 → 50 %; E. Le Fée (SUN)
0 → 50 %; Isidor (SUN) 50 → 75 %; Ajer (BRE), Caicedo (CHE) og Tonali (TOT) friske (100 %). Motoren tar flaggene fra API-et.
