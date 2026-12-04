# Beslutning runde 14 (2026/27)

Lag 7089878. Frist lørdag 5. des 11:00 UTC (12:00 norsk tid). Prisjustering natt til lørdag 00:00 UTC (01:00 norsk tid).
Skrevet av Claude 4. des etter to runder med Codex (`codex/kontroll.md`). Simen har ikke gitt opplysninger denne uken.

Tallpar er codex / repo_hybrid; blandingen er 50/50. Horisont R14–R19. Merking: **[verifisert]** = API-data 4. des 08:51 UTC,
**[modell]** = motorresultat, **[antakelse]** = Claudes eller Codex' antakelse.

## Handling nå

**Free Hit i R14.** Ingen permanente bytter; troppen og banken (1,5) kommer tilbake i R15. Ingen poengtrekk.

| | |
|---|---|
| Midlertidig ut (10) | Tzolakis, Gabriel, Van Hecke, De Cuyper, Justin, Groß, Rudoni, Ødegaard, Barry, Isak |
| Midlertidig inn (10) | Leno, Hill, Muharemović, Hall, O'Shea, Crooks, B.Fernandes, Gibbs-White, N.Jackson, Calvert-Lewin |
| Beholdes | Trafford, Silva, Tavernier, Barnes, Haaland |
| Ellever (3–4–3) | Trafford; Hill, Muharemović, Silva; Tavernier, B.Fernandes, Barnes, Gibbs-White; N.Jackson, Calvert-Lewin, Haaland |
| Kaptein / vise | **B.Fernandes** / Haaland |
| Benk | Leno (keeper); 1 Hall, 2 O'Shea, 3 Crooks |
| Budsjett | 100,0 = salgsverdi 98,5 + bank 1,5 **[verifisert]**; laget koster nøyaktig 100,0 (bank 0,0 under Free Hit) |

Kilde: `codex/fh_naa/planer.json` → `felles.planer.A_FH14.rows[0]` og `codex/fh14_handling.json`.

**Reserve hvis prisene stiger før Free Hit er gjort** (beste funne lag, `codex/runde2_beste_prisreserver.json`) **[modell]**:

| Mangler | Endring mot laget over | Ellever og benk | R14-tap |
|---|---|---|---|
| 0,1 (én spiller steg) | Behold Justin og Rudoni; ikke kjøp Muharemović og Crooks | Justin starter for Muharemović. Benk Leno; Hall, Rudoni, O'Shea | 0,02 / 0,01 |
| 0,2–0,4 (opptil alle fire) | Behold Rudoni og kjøp Thomas (COV, 4,0); ikke kjøp Hall og Crooks | Ellever uendret. Benk Leno; Rudoni, Thomas, O'Shea | 0,04 / 0,21 |

Kaptein B.Fernandes og vise Haaland i begge. Hill (+155 000 netto), Calvert-Lewin (+107 000), Gibbs-White (+95 000) og
Muharemović (+94 000) er mest utsatt for prisøkning **[verifisert]** (overgangstall i `data/bootstrap.json`).

**Uten Free Hit nå** (reserve hvis Simen ikke vil bruke chipen): Van Hecke → Muharemović (1 FT, bank 1,4), kaptein Haaland,
vise Tavernier, og Free Hit i R15. Gevinst mot rull +0,76 / +0,95 **[modell]** (`codex/behold_odegaard/alternativer_felles.csv`).

## Rullerende plan R14–R21 (alt etter R14 er foreløpig)

Fra `codex/behold_odegaard/planer.json` (A_FH14, 1 FT, Ødegaard holdt utenfor senere salg) **[modell]**:

| Runde | Handling | Kaptein |
|---|---|---|
| R14 | Free Hit (laget over) | B.Fernandes |
| R15 | Tilbake til egen tropp. Tavernier → Gibbs-White | Haaland |
| R16 | Van Hecke → Muharemović | Haaland |
| R17 | Spar | Haaland |
| R18 | Spar | Haaland |
| R19 | Muharemović → Jacquet | Haaland |
| R20 | Utenfor horisonten. Nytt chipsett (WC, FH, BB, TC) fra R20 | – |
| R21 | Utenfor horisonten | – |

Free Hit 1 er da brukt. Bench Boost, Wildcard og Triple Captain i første halvdel er brukt **[verifisert]**.

## Hvorfor

- **Beslutningsregelen** (RUTINE steg 5): i grenens tabell (`codex/fh_naa/alternativer_felles.csv`) har A_FH14 høyest blanding
  (389,69 mot B 388,64 og rull 387,47) og er bedre enn rull i begge poengsett. Da er X = R = A_FH14, og regelen krever ingen avveining.
  B (Ødegaard → Gibbs-White) stryker uansett på Ødegaard-regelen (+1,13 / +1,41 mot beste plan som beholder ham, krav > 3).
- **Fremfor å spare (rull, med Free Hit i R15):** +2,23 / +2,21 over horisonten; +2,16 / +6,05 i R14 alene **[modell]**.
  Med Ødegaard holdt utenfor senere salg: +2,25 / +2,91. Paret skadetest, 2 % nye fravær: +1,93 / +2,33, og Free Hit vinner i 93–97 %
  av de 200 verdenene (`codex/behold_skade_ft1_skadepar.csv`).
- **Fremfor beste vanlige bytte** (Van Hecke → Muharemović): +1,49 / +1,95; paret 2 %: +1,36 / +1,69 **[modell]**.
- **Med 2 gratisbytter** (mulig, ikke verifisert): Free Hit nå er fortsatt best blant planene som beholder Ødegaard, +0,97 / +0,48 mot
  beste vanlige plan. Free Hit-laget er det samme.
- **Wildcard:** ikke tilgjengelig før R20.
- **Hvorfor nå og ikke R15–R19:** rutenettet i grenen gir R14 som beste Free Hit-runde i begge poengsett **[modell]**. Det er ingen
  blanke eller doble runder i horisonten som taler for å vente **[verifisert]**.
- **Kaptein:** B.Fernandes med Haaland som vise gir 5,67 / 8,41 i kapteinsbidrag (blanding 7,04), mot 5,97 / 7,90 (6,94) omvendt.
  Repo foretrekker Fernandes, codex Haaland. Med den tydelige skjevheten «repo overvurderer topp ti med 1,22» (6 runder) faller
  marginen fra 0,10 til 0,06, men valget står **[modell, uttalt antakelse]**. Dette er nesten likt: Haaland som kaptein koster ca. 0,1.

## Forventning (modellresultater)

| Plan | R14 | R14–R19 |
|---|---|---|
| **Free Hit nå (A_FH14)** | **61,66 / 72,79** | **367,84 / 411,53** |
| Rull (Free Hit i R15) | 59,50 / 66,74 | 365,61 / 409,32 |
| Van Hecke → Muharemović | – | 366,37 / 410,28 |

Forventet gevinst: ca. +2 poeng over R14–R19 mot å spare, nesten alt i R14.

Frosset prognose (`prognose/prognose_R14.json`, fast ellever og kaptein, uten autobytter): Free Hit nå **58,34 / 68,88**,
rull 56,90 / 63,86, Van Hecke → Muharemović 57,40 / 64,56. Gevinst mot rull i R14: **+1,44 / +5,02**.

## Usikkerheter

- **Grenens kode er ikke flettet.** Free Hit nå regnes bare av grenen `claude/xenodochial-swartz-6de304` (kontrollert av Codex 1. des).
  Codex' samsvarskontroll viser byte-like spillerpoeng, minutter, lagstyrke og planer mot `main` for alt annet (`codex/samsvar.json`).
- **Liten gevinst.** To poeng over seks runder er innenfor modellusikkerheten, men begge poengsett og skadetestene peker samme vei.
- **Gratisbytter etter Free Hit** **[antakelse]**: motoren antar at R15 har samme antall som før (ingen +1). Et ekstra bytte kan ikke gjøre
  planen dårligere, men gir ingen bonus i tallene.
- **Søket er avgrenset.** Codex fant et nesten like godt og 0,2 billigere lag som standardsøket ikke fant (−0,014 i blandingen).
- **Nyheter etter 4. des 08:51 UTC** er ikke med. Van Hecke og Justin har faktor 0,95 i R14 etter bytte ved pause **[antakelse]**;
  det påvirker bare reserveplanen og senere runder.
- Horisonten slutter i R19; motoren verdsetter ikke laget, banken eller gratisbyttene etter det.

## Før fristen

1. **Gjør Free Hit-byttene før 01:00 natt til lørdag**, så laget over koster nøyaktig 100,0. Codex regner tapet ved å vente som lite
   (høyst ca. 0,2), så det er en fordel, ikke et krav. Etter 01:00: se reservetabellen.
2. **Sjekk lagnyhetene** for elleveren lørdag formiddag. Innenfor Free Hit kan laget endres gratis frem til fristen kl. 12:00
   (nye kjøp til dagens pris).
3. Free Hit kan trolig ikke angres etter at den er bekreftet **[antakelse, ikke verifisert her]**.
4. Sjekk at appen viser 100,0 i budsjett, og at kaptein er B.Fernandes og vise Haaland.

## Uenighet mellom agentene og hva kritikken endret

- **Codex er enig** i Free Hit nå og i B.Fernandes/Haaland.
- **Prisrisiko:** Claude ville gjøre byttene før prisjusteringen fordi laget har null i margin. Codex regnet reserver og fant at tapet er
  høyst ca. 0,2. Anbefalingen står, men er nedgradert fra «nødvendig» til «lønner seg litt».
- **Kapteinen:** Claude skrev at topp-ti-skjevheten rammer begge kandidatene likt. Codex rettet det (visens sjanse til å overta er ulik);
  marginen faller til 0,06, valget står.
- **Uten Free Hit:** Codex ville heller spare enn å ta Van Hecke → Muharemović (gevinst under ett poeng). Beslutningsregelen velger
  byttet fordi det er bedre enn rull i begge poengsett; det står som reserve.
- **Gratisbytte etter Free Hit:** Claude skrev at +1 ville gjøre Free Hit nå bedre. Codex presiserte at det ikke kan gjøre planen
  dårligere, men at en relativ fordel ikke er bevist.
- **Benken:** Codex' motortest fant ingen tropp som slår basislaget; den beste billigere benken brukes som reserve 1.
- Claudes egne forslag (Barry/Isak → Evanilson, Barry → Calvert-Lewin) taper mot rull i codex-settet og er forkastet.

## Hvem gjorde hva

- **Claude:** datagrunnlag og R13-evaluering (agenten `fpl-datagrunnlag`), antakelser, eget forslag før motortallene, oppsett,
  frysing av repoets poengfiler, kritikk, beslutning og prognose.
- **Codex:** motorkjøringene (main og grenen), kontrollen av alle ti punkter, egne alternativer, skadetester, prisreserver og benktest.
  Oppdrag 1 stoppet på bruksgrensen; oppdrag 2 gikk i ny tråd og ble ferdig (1,85 mill. tokens).
