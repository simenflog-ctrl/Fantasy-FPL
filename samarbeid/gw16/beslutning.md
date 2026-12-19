# Beslutning runde 16 (2026/27)

Lag 7089878. Frist **lørdag 19. des 11:00 UTC (12:00 norsk tid)**. Prisjusteringene 18. og 19. des er gjort; neste er 20. des 00:00 UTC,
etter fristen, så prisene står til fristen **[verifisert]**. Skrevet av Claude lørdag 19. des ca. 08:15 UTC. Analysen startet automatisk
17. des, men den økten stoppet før motoren hadde regnet (se `oppgaver.md`). Data er derfor hentet på nytt i dag 07:56 UTC, og analysen
er fullført med én Codex-runde (kontroll og kritikk samlet, `codex/kontroll.md`) og Claudes egne motorkjøringer (`claude/kritikk.md`).
Simen har ikke gitt opplysninger denne uken.

Tallpar er codex / repo_hybrid; blandingen er 50/50. Horisont R16–R19. Merking: **[verifisert]** = API-data 19. des 07:56 UTC,
**[empiri]** = offentlige historikker, **[modell]** = motorresultat, **[antakelse]** = Claudes eller Codex' antakelse.

## Handling nå

**Van Hecke → O'Nien.** Ett gratisbytte, ingen poengtrekk.

| | |
|---|---|
| Ut | Van Hecke (TOT, DEF), salgspris 5,1 (kjøpt 5,1, nå 5,2 etter prisfall) **[verifisert]**. Frisk igjen (a, 100 %) |
| Inn | O'Nien (SUN, DEF, id 539), 3,9, status a; 90 min i alle kampene R8–R15 **[verifisert]** |
| Gratisbytter | 1 **[empiri]** (Free Hit i R14 ga ikke +1; R15 brukte 1). Appen viser det riktige tallet |
| Poengtrekk | 0 |
| Bank | 0,1 + 5,1 − 3,9 = **1,3** |
| Ellever (4–4–2) | **Trafford**; Gabriel, De Cuyper, O'Nien, Silva; Ødegaard, Groß, Barnes, Gibbs-White; Isak, Haaland |
| Kaptein / vise | **Haaland** / De Cuyper |
| Benk | Tzolakis (keeper); 1 Justin, 2 Barry, 3 Rudoni |

Kilde: `claude/onien_skadesim/planer.json` → `felles.planer.Codex_ONien.rows[0]` **[modell]**. Trafford (LEE–FUL hjemme) starter foran
Tzolakis (MCI borte): 4,19 / 4,36 mot 3,72 / 3,25. Motoren velger elleveren med eksakte autobytter; O'Nien (startsannsynlighet 0,79) står i
elleveren med Justin og Barry bak seg, så en enkel rangering uten autobytter ville ha spilt Barry.

**Byttet kan gjøres når som helst før kl. 12:00 norsk tid.** Prisene ligger fast til etter fristen, og alle R16-kampene spilles etter fristen.

**Likeverdig alternativ: Van Hecke → Jacquet** (LIV, 5,2; bank 0,0), Claudes forslag fra før motortallene. Det er 0,06–0,09 svakere i
blandingen og like godt innenfor støyen. O'Nien-planens fordel ligger i pengene den frigjør til et bytte i R17. Med fast lag uten senere
bytter er Jacquet bedre (+4,4 / +2,6 over R16–R19). Velger Simen Jacquet, er elleveren den samme med Jacquet i O'Niens plass.

## Rullerende plan R16–R23 (alt etter R16 er foreløpig)

Fra `claude/onien_skadesim/planer.json` → `felles.planer.Codex_ONien` (1 FT, `behold: [15]`) **[modell]**:

| Runde (frist UTC) | Handling | Kaptein |
|---|---|---|
| R16 (lør 19. des 11:00) | Van Hecke → O'Nien (bank 1,3) | Haaland |
| R17 (lør 26. des 11:00) | Justin → Muharemović (bank 0,4) | Haaland |
| R18 (tir 29. des 18:00) | Spar | Haaland |
| R19 (fre 1. jan 18:30) | Rudoni, Silva → Gomez, Jacquet (2 gratisbytter, bank 0,3) | Haaland |
| R20 (tir 5. jan 18:00) | Utenfor horisonten. Nytt chipsett (WC, FH, BB, TC) fra R20 | – |
| R21 (lør 16. jan 11:00) | Utenfor horisonten | – |
| R22 (lør 23. jan 13:30) | Utenfor horisonten | – |
| R23 (lør 30. jan 11:00) | Utenfor horisonten | – |

Alle chips i første halvdel er brukt: TC R3, WC R9, BB R11, FH R14 **[verifisert]**. Wildcard- og Triple Captain-plan for andre halvdel
må lages før R20 (egen økt).

## Hvorfor

- **Beslutningsregelen** (RUTINE steg 5): X = høyest blanding = **Isak → N. Jackson** (B, 241,38 / 283,00; blanding 262,19).
  R = beste plan som ikke er dårligere enn rull i noe poengsett = **Van Hecke → O'Nien** (243,19 / 279,85; 261,52). X − R = −1,81 / +3,15:
  poengsettene er uenige om fortegnet, og blandingsfordelen 0,67 (0,58 og 0,53 i den parede skadetesten ved 1 % og 2 %) er under
  søkestøyen S = 1,0 (B faller 0,16 i codex med 2 FT; O'Nien er uendret). **Regelen velger R.** Forventningstapet mot X er 0,5–0,7 i blandingen.
- **O'Nien fremfor Jacquet:** O'Nien ble funnet av Codex etter motorkjøringen. Med paret skadetest (Claudes kjøring med O'Nien som ekstra
  alternativ) har O'Nien høyest blanding blant de trygge planene både deterministisk og ved begge skaderater, men bare med 0,06–0,09.
  Codex anbefalte Jacquet på hovedtabellen og skrev at regelen gir O'Nien når O'Nien tas med. Vi følger regelen mekanisk, som R15-kritikken
  ba om, og oppgir Jacquet som likeverdig.
- **Fremfor å spare (rull):** +0,31 / +0,96 over horisonten, men −0,19 / +0,43 i R16 **[modell]**. Paret skadetest (200 felles verdener):
  1 % +0,21 / +0,80, O'Nien slår rull i 92 % av verdenene (blanding); 2 % +0,03 / +0,68, 83,5 % (`claude/onien_skadesim/parvise.csv`).
  Gevinsten er liten; codex-marginen ved 2 % er nesten null.
- **Fremfor Isak-salg (B, Evanilson):** se regelen. Med fast lag (prognosefilen) er Isak → N. Jackson −2,8 / +1,0 mot anbefalt.
- **Wildcard:** ikke tilgjengelig før R20.
- **Kaptein:** Haaland (6,33 / 8,04; kapteinsbidrag med vise 6,62 / 8,37). Nest beste kaptein Gibbs-White (5,00 / 6,14). Vise De Cuyper og
  Groß er nesten like (0,0008); Groß kommer 0,009 foran med skjevheten for midtbane 5,0–7,4, men vi følger den uendrede modellen som i R15.
- **Ødegaard beholdes:** ingen Ødegaard-salg er i nærheten (Codex testet tre: alle dårligere enn rull i begge sett).

## Forventning (modellresultater, R16–R19)

| Plan | R16 | R16–R19 | Blanding |
|---|---|---|---|
| **Van Hecke → O'Nien (anbefalt)** | **62,84 / 72,19** | **243,19 / 279,85** | **261,52** |
| Van Hecke → Jacquet (Claudes P) | 63,24 / 71,94 | 243,18 / 279,74 | 261,46 |
| Rull | 63,03 / 71,76 | 242,89 / 278,89 | 260,89 |
| Isak → N. Jackson (B = X) | 62,58 / 72,29 | 241,38 / 283,00 | 262,19 |
| Isak → Evanilson | 62,81 / 72,32 | 241,71 / 281,49 | 261,60 |
| Rudoni, Isak → Tavernier, N. Jackson (C, −4) | 59,50 / 69,30 | 238,76 / 279,83 | 259,30 |

Plantotalene tar med motorens senere bytter og forventede autobytter. Forventet gevinst mot å spare: ca. **+0,6 i blandingen** over fire runder.

Frosset prognose (`prognose/prognose_R16.json`, fast ellever og kaptein i alle fire runder, ingen autobytter, ingen senere bytter):
anbefalt **59,36 / 68,43** i R16 og 224,06 / 258,80 i R16–R19; rull 59,06 / 67,67 og 223,68 / 256,98; Jacquet 60,23 / 68,69 og
228,50 / 261,43; Isak-salg 58,69 / 68,27 og 221,29 / 259,82.

## Usikkerheter

- **Svært liten gevinst.** Alle de trygge byttene ligger innenfor ca. ett poeng av rull over fire runder; O'Nien og Jacquet er like.
- **Skjevhetene peker mot Isak → N. Jackson.** Med de tydelige codex-skjevhetene som uttalt antakelse (R8–R15, åtte runder: FWD 5,0–7,4 +0,62,
  ny denne uken; MID 5,0–7,4 +0,36; MID < 5,0 +0,47) blir B bedre enn Jacquet i begge poengsett (+0,85 / +3,26, Codex' etterregning på faste
  baner). Vi bruker det ikke til å overstyre regelen: Isaks klasse (FWD 7,5–9,9) har skjevhet +0,04 med SE 1,01 (n = 16), så den relative
  skjevheten mellom Jackson og Isak er ikke kjent **[antakelse]**. Holder skjevheten seg, er Isak-salget den neste kandidaten.
- **Van Heckes minutter.** Motoren gir ham 0,79 i startsannsynlighet etter sykdommen. Som sikker starter (0,95) er salget fortsatt ikke
  dårligere enn rull (O'Nien +0,15 / +0,81, Codex).
- **O'Niens plass.** 0,79 i startsannsynlighet; han har startet åtte strake, men var ute av laget R2–R6 **[verifisert]**.
- **Justin (75 %, «Knock»)** står først på benken; spiller han ikke, hoppes han over i autobyttet.
- **Nyheter:** API-flaggene per 07:56 UTC i dag er med. Pressekonferansene er ikke lest utover flaggene **[antakelse]**.
- Horisonten slutter i R19; motoren verdsetter ikke laget, banken eller gratisbyttene etter det, og Wildcard fra R20 er ikke regnet.

## Før fristen (kl. 12:00 norsk tid)

1. **Sjekk gratisbytter i appen.** Ventet: 1. **Viser appen 2** (ikke ventet): motorens beste er da **Rudoni, Isak → Tavernier, N. Jackson**
   (bank 0,3; 242,76 / 283,83, blanding 263,30 mot O'Nien 261,52). Den er −0,17 mot rull i codex, så regelen sammenligner den med O'Nien:
   −0,43 / +3,98, blandingsfordel 1,78. Det er over S = 1,0 hvis S ikke øker med FT 3; S for FT 3 og skadetest er ikke regnet **[modell, foreløpig]**.
2. **Gjør byttet** Van Hecke → O'Nien. Kontroller at banken blir 1,3.
3. **Sett laget:** Trafford i mål (ikke Tzolakis), 4–4–2 som over, kaptein Haaland, vise De Cuyper, benkrekkefølge Justin, Barry, Rudoni.
4. **Haaland bekreftet ute** (ikke ventet, 100 %): kaptein De Cuyper eller Groß (5,48 / 6,17 og 5,28 / 6,35). Er han bare tvilsom, behold ham som kaptein.
5. **Ny skadenyhet for en i elleveren før fristen:** bytt inn fra benken i lovlig formasjon (minst tre forsvarere): Justin for en forsvarer
   hvis han er klar, ellers Barry for en midtbane- eller angrepsspiller.

## Uenighet mellom agentene og hva kritikken endret

- **Codex er enig** i at regelen velger et trygt Van Hecke-salg fremfor Isak → N. Jackson, og i Haaland som kaptein. Codex anbefalte Jacquet
  på hovedtabellen, men fant O'Nien og skrev at regelen gir O'Nien når den tas med. Claude kjørte den parede skadetesten som manglet; O'Nien
  holdt seg øverst blant de trygge planene. Det endret anbefalingen fra Jacquet til O'Nien.
- **Codex rettet banktallene** i Claudes tillegg (Isak → N. Jackson gir 2,2, Isak → Evanilson 2,5).
- **Skjevhetene:** Codex viste at de snur Isak-salget til positivt i codex og påpekte at de ikke er en tillatt automatisk korreksjon. Claude
  bruker dem ikke til å overstyre regelen (begrunnelse under «Usikkerheter»).
- **Van Heckes minutter:** Claude mistenket at salget skyldtes gamle sykdomsminutter. Begge kjøringene viser at det ikke snur fortegnet.
- **Visekaptein:** De Cuyper (modellen) fremfor Claudes Groß; forskjellen er ubetydelig.

## Hvem gjorde hva

- **17. des (økten som stoppet):** Claude og agenten `fpl-datagrunnlag`: datagrunnlag, R15-evaluering, kalibrering med R15, første
  forutsetninger og forslag, oppsett og frysing. Codex' første oppdrag ble avbrutt da økten stoppet (motoren stoppet på inndatakontrollen).
- **19. des:** Claude: diagnose, nyhenting av data og salgspriser, ny frysing fra botens data 17. des, tillegg i forutsetninger og forslag
  (før motortallene), motorkjøringen, Van Hecke-følsomheten, paret skadetest med O'Nien, kritikk, beslutning og prognose.
  **Codex** (oppdrag 1, 0,69 mill. input-tokens, 13 kall): kontroll av alle ni punktene, gjenregning, egne motorkjøringer
  (`codex/utvidet/`: O'Nien, Verbruggen, Elvedi, tre Ødegaard-salg; `codex/van_hecke_frisk/`) og etterregningen med skjevhetene.
