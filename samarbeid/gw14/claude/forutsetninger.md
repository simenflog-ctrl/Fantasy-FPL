# Forutsetninger runde 14 (Claude)

Skrevet 2026-12-04 ca. 09:00 UTC, før motorens og Codex' resultater er sett. Automatisk kjøring fredag morgen; Simen har ikke gitt
opplysninger. Nettsøk etter R14-nyheter for 2026/27 ga bare treff fra tidligere sesonger, så alle nyheter er fra API-et.

Kildeklasser: **[API]** = `data/bootstrap.json`, `data/live_gw13.json`, `element_summary/` (hentet 4. des 08:51 UTC);
**[antakelse]** = Claudes vurdering.

## Egen tropp

| Spiller | R14 | Status og kilde | Antatt |
|---|---|---|---|
| Tzolakis | BOU (b) | a, 90 min R9–R13 [API] | Ingen overstyring |
| Trafford | IPS (h) | a, 90 min [API] | Ingen overstyring |
| Gabriel | TOT (b) | a, 90 min [API] | Ingen overstyring |
| **Van Hecke** | ARS (h) | a, ingen nyhet [API]. **Byttet ut ved pause i R13** (45 min) etter 90 min R9–R12 | **R14 faktor 0,95** [antakelse: mulig smell] |
| Silva | HUL (h) | a, 90 min [API] | Ingen overstyring |
| De Cuyper | NFO (b) | a, 69 min R13 [API] | Ingen overstyring |
| **Justin** | IPS (h) | a, ingen nyhet [API]. **Byttet ut ved pause i R13** (45 min) | **R14 faktor 0,95** [antakelse] |
| Barnes | SUN (h) | a, 90 min, 15 poeng R13 [API] | Ingen overstyring |
| Groß | NFO (b) | a, 90 min [API] | Ingen overstyring |
| **Tavernier** | HUL (h) | a [API]. **Innbytter i R13** (28 min, midtukerunde) etter 90 min R9–R12 | Ingen overstyring: trolig rotasjon i midtukerunden [antakelse]; motorens vektede starter fanger allerede R13 |
| Rudoni | MUN (b) | a, 90 min [API] | Ingen overstyring |
| Ødegaard | TOT (b) | a, 90 min R13 [API] | Ingen overstyring. Ødegaard-regelen (salg bare ved > 3 poeng i begge poengsett) gjelder |
| Haaland | BRE (b) | a, 100 % [API] | Ingen overstyring |
| Barry | FUL (h) | a, 81 min [API] | Ingen overstyring |
| Isak | CHE (b) | a, 100 % [API] | Ingen overstyring |

## Belastning og kampprogram

- R14 er en helgerunde (lør 5.–søn 6. des), fire dager etter midtukerunden R13. Ingen lagfaktor for rotasjon er lagt inn [antakelse].
- Ingen blanke eller doble runder i R14–R38 [API].
- Egne spillere møter hverandre: BOU–HUL (Silva, Tavernier mot Tzolakis) og TOT–ARS (Van Hecke mot Gabriel, Ødegaard) i R14;
  ARS–BOU og TOT–HUL i R15.

## Gratisbytter og bank

Antatt **1** gratisbytte (2 hvis wildcardrunden R9 ga +1; `grunnlag.md`). Bank £1,5m [API]. Ingen bytter etter R13-fristen er opplyst.

## Free Hit

Free Hit 1 kan brukes R14–R19. `main`-motoren kan ikke regne Free Hit i inneværende runde. Grenen `claude/xenodochial-swartz-6de304`
har det bygget og kontrollert av Codex 1. des, men er ikke flettet (venter på Simens ja). FH14 regnes derfor bare som
**tilleggsberegning** med grenens motor i dens egen arbeidskopi, mot ukens data, og merkes slik [antakelse om at grenens kode er riktig;
84/84 tester bestått 1. des].
