# Beslutning runde 15 (2026/27)

Lag 7089878. Frist lørdag 12. des 13:30 UTC (14:30 norsk tid). Prisjusteringer 9., 10. og 11. des 00:00 UTC (01:00 norsk tid), og
trolig også 12. des 00:00 UTC **[antakelse]**. Skrevet av Claude tirsdag 8. des (analysen startet ca. 96 timer før
fristen) etter tre runder med Codex (`codex/kontroll.md`; runde 3 kontrollerte denne filen). Simen har ikke gitt opplysninger denne
uken. Pressekonferansene kommer trolig torsdag–fredag **[antakelse]**: se «Før fristen».

Tallpar er codex / repo_hybrid; blandingen er 50/50. Horisont R15–R19. Merking: **[verifisert]** = API-data 8. des 13:21 UTC,
**[empiri]** = offentlige historikker, **[modell]** = motorresultat, **[antakelse]** = Claudes eller Codex' antakelse.

## Handling nå

**Tavernier → Gibbs-White.** Ett gratisbytte, ingen poengtrekk.

| | |
|---|---|
| Ut | Tavernier (BOU, MID), salgspris 6,6 (kjøpt 6,2, nå 7,0) **[verifisert]** |
| Inn | Gibbs-White (NFO, MID), 8,0 **[verifisert]** |
| Gratisbytter | 1 **[empiri]**: Free Hit eller Wildcard ga ikke +1 i noen av 13 avgjørende tilfeller (10 FH, 3 WC; `claude/gratisbytter_etter_chip.log`) |
| Poengtrekk | 0 |
| Bank | 1,5 + 6,6 − 8,0 = **0,1** |
| Ellever (3–5–2) | Tzolakis; Gabriel, Van Hecke, De Cuyper; Ødegaard, Groß, Rudoni, Barnes, Gibbs-White; Isak, Haaland |
| Kaptein / vise | **Haaland** / Gibbs-White |
| Benk | Trafford (keeper); 1 Barry, 2 Silva, 3 Justin |

Kilde: `motor/alternativer_felles.csv` og `motor/planer.json` → `felles.planer.Claude_P.rows[0]` **[modell]**.

**Gjør byttet i kveld, før 01:00 norsk tid**, hvis det ikke kommer nyheter om Gibbs-White før det. Gibbs-White har steget én gang
denne runden og har +87 505 i netto overganger; Tavernier har −52 454, og et prisfall til 6,9 senker salgsprisen hans til 6,5
**[verifisert]**. Byttet koster 1,4 av banken på 1,5: marginen tåler å krympe med 0,1 én gang (Gibbs-White 8,1 *eller* Tavernier 6,9),
men ikke begge. Et nytt Tavernier-fall til 6,8 gir fortsatt salg 6,5. At tidlig kjøp lønner seg, bygger på en antakelse om
sannsynligheter; se punkt 1 i «Før fristen».

## Rullerende plan R15–R22 (alt etter R15 er foreløpig)

Fra `motor/planer.json` → `felles.planer.Claude_P` (1 FT, Ødegaard holdt utenfor senere salg med `behold: [15]`) **[modell]**:

| Runde (frist UTC) | Handling | Kaptein |
|---|---|---|
| R15 (lør 12. des 13:30) | Tavernier → Gibbs-White (bank 0,1) | Haaland |
| R16 (lør 19. des 11:00) | Van Hecke → Muharemović (bank 0,0) | Haaland |
| R17 (lør 26. des 11:00) | Spar | Haaland |
| R18 (tir 29. des 18:00) | Spar | Haaland |
| R19 (fre 1. jan 18:30) | Justin, Trafford → Konsa, Roefs (2 av 3 gratisbytter, bank 0,0) | Haaland |
| R20 (tir 5. jan 18:00) | Utenfor horisonten. Nytt chipsett (WC, FH, BB, TC) fra R20 | – |
| R21 (lør 16. jan 11:00) | Utenfor horisonten | – |
| R22 (lør 23. jan 13:30) | Utenfor horisonten | – |

Alle chips i første halvdel er brukt: TC R3, WC R9, BB R11, FH R14 (bekreftet i `entry_history` og `picks_gw14.json`:
`active_chip` = `freehit`) **[verifisert]**.
R16-byttet krever bank ≥ 0,1 før byttet og avhenger av prisene da.

## Hvorfor

- **Beslutningsregelen** (RUTINE steg 5): høyest blanding har B (Ødegaard → Gibbs-White, 327,14), men B stryker på Ødegaard-regelen:
  +1,73 / −0,87 mot beste plan som beholder ham (krav > 3 i begge sett). Blant de tillatte har Claude_P høyest blanding (326,71) og er
  bedre enn rull i begge poengsett. Da er X = R = Claude_P; S = 1,00 (P faller 0,56 / 0,65 med 2 FT), og regelen krever ingen avveining.
- **Fremfor å spare (rull):** +0,58 / +2,24 over horisonten, og hele gevinsten kommer i R15. Rull gjør samme bytte i R16 (med
  Muharemović samtidig), så banene er like fra R16 **[modell]**. Tavernier har Arsenal borte i R15; Gibbs-White har Sunderland borte.
  Paret skadetest (200 felles verdener): 1 % nye fravær +0,48 / +2,21, 2 % +0,43 / +2,15; P slår rull i 92 % / 98,5 % av verdenene
  ved 2 % (`motor/skadesim.csv`, `motor/parvise.csv`).
- **Med de tydelige skjevhetene** (R8–R14, 7 runder, `samarbeid/kalibrering/oversikt.md`) som uttalt antakelse: codex undervurderer
  keepere under 5,0 (+0,81), midtbane under 5,0 (+0,54) og midtbane 5,0–7,4 (+0,32); repo undervurderer keepere under 5,0 (+0,66) og
  overvurderer midtbane 7,5–9,9 (−1,07, gjelder Gibbs-White). Med faste baner blir P − rull **+0,55 / +1,11** (blanding 0,83).
  Repo-gevinsten halveres, men begge fortegn står (Codex, `codex/kontroll.md` punkt 8) **[modell, uttalt antakelse]**.
  Gibbs-White selv har fått 35 poeng i R8–R14 mot forventet 28,7 / 33,6. Det kan bety at klasseskjevheten treffer ham mindre, men
  sju runder er for lite til å si det **[antakelse]** (`claude/kritikk.md`).
- **Fremfor andre bytter:** Tavernier → Wirtz 325,00 og Isak → Evanilson 324,32 i blanding; begge er dårligere enn P i begge sett.
  Planer med poengtrekk (C, D3, D4) selger Ødegaard og taper mot rull **[modell]**.
- **Wildcard:** ikke tilgjengelig før R20. Ingen chips er igjen i første halvdel.
- **Kaptein:** Haaland, vise Gibbs-White: kapteinsbidrag 6,56 / 8,40, mot 6,58 / 8,37 med rull (Haaland / De Cuyper). Nest beste
  kaptein er Gibbs-White (4,60 / 5,92 i egne poeng; 5,24 / 6,73 med Haaland som vise). Visevalget er nesten likt: Gibbs-White foran
  De Cuyper med 0,0045 poeng. Med alle skjevhetene flytter visen til Tzolakis, foran Groß med 0,010; også det er lite, og vi følger
  den uendrede modellen. Kapteinsvalget står i alle variantene.

## Forventning (modellresultater)

| Plan | R15 | R15–R19 |
|---|---|---|
| **Tavernier → Gibbs-White (Claude_P)** | **60,70 / 69,69** | **305,10 / 348,32** |
| Rull | 60,11 / 67,45 | 304,51 / 346,08 |
| Ødegaard → Gibbs-White (B, stoppet av Ødegaard-regelen) | 60,91 / 69,09 | 306,83 / 347,45 |
| Tavernier → Wirtz | 60,11 / 68,47 | 303,70 / 346,30 |
| Isak → Evanilson | 59,10 / 66,57 | 301,78 / 346,87 |

Forventet gevinst: ca. +1,4 poeng i blandingen mot å spare, alt i R15.

Frosset prognose (`prognose/prognose_R15.json`, fast ellever og kaptein, uten autobytter): anbefalt **57,79 / 66,90** i R15,
rull 57,53 / 65,05, Ødegaard-salg 58,17 / 66,49. Gevinst mot rull i R15: **+0,26 / +1,85**; R15–R17 med samme ellever +0,83 / +4,73.

## Usikkerheter

- **Liten gevinst.** 0,6 / 2,2 poeng er innenfor modellusikkerheten. Begge poengsett, skadetestene og skjevhetstesten peker likevel
  samme vei.
- **Nyheter etter 8. des 13:21 UTC er ikke med.** Hele troppen og Gibbs-White har status «a» uten nyheter i dataene **[verifisert]**,
  men pressekonferansene kommer torsdag–fredag.
- **Prisrisiko.** Bank 0,1 etter byttet. Krymper marginen med 0,1 før byttet, taper P 0,96 i blandingen i Codex' bankproxy (bank
  1,5 → 1,4: R16-byttet går ikke lenger opp, og senere baner endres). Det er ikke en fast pris per prisendring; neste krymping gjør
  P ufinansierbar.
- **Gratisbytter.** API-et viser ikke antallet direkte. 1 FT er utledet empirisk: byttemodellen stemte for alle 800 kontrollerte
  managere i rundene før første chip, og i alle 13 tilfeller som kunne skille etter en chip (10 Free Hit, 3 Wildcard) kom det ikke +1.
  Mange tilfeller etter chip kunne ikke skille **[empiri]**. Viser appen 2: se «Før fristen».
- **Søket er avgrenset.** P ga lavere total med 2 FT enn med 1 (−0,56 / −0,65). Et ekstra gratisbytte kan ikke gjøre planen dårligere,
  så søket valgte en svakere fremtidig bane (rull R16–R18 i stedet for Muharemović i R16). Det er en observert søkesvakhet, ikke en
  øvre grense for søkefeil.
- Horisonten slutter i R19; motoren verdsetter ikke laget, banken eller gratisbyttene etter det.

## Før fristen

**Prisjusteringer:** 9., 10. og 11. des kl. 01:00 norsk tid, trolig også 12. des kl. 01:00 (natt til lørdag).

1. **Byttet (helst i kveld før 01:00).** Kjøper vi tidlig og Gibbs-White senere meldes ute, taper vi 0,11 i blandingen ved én rundes
   fravær og 0,62 ved tre, mot beste handling med samme kunnskap. Venter vi og marginen krymper med 0,1, taper vi 0,96 **[modell]**.
   Tidlig kjøp lønner seg når sannsynligheten for den krympingen før vi ellers ville kjøpt er større enn ca. 0,11 × p1 + 0,64 × p3,
   der p1 og p3 er sannsynlighetene for at han meldes ute én runde eller R15–R17 (Codex, runde 2 punkt 4). Vi antar at krympingen er
   minst like sannsynlig som et nytt fravær, siden Gibbs-White allerede har steget og har stor netto innstrømming **[antakelse]**.
   Derfor tidlig.
2. **Gibbs-White (NFO) meldt ute før byttet er gjort:**
   - ute bare R15 → **ikke bytt, rull** (P − rull −0,13 / −0,09 i dette tilfellet; ingen tillatt undersøkt handling slår rull);
   - ute R15–R17 → **Justin → Mukiele** (SUN, 5,3; bank 0,7) i stedet, +0,79 / +2,17 mot rull. Lengre fravær er ikke testet og
     krever ny vurdering.
   Kilde: `codex/gw_ute15/`, `codex/gw_ute15_17/` (stresstest med faktor 0) **[modell]**.
3. **Gibbs-White meldt ute etter at byttet er gjort:** behold ham. Sett Barry inn i elleveren, De Cuyper som vise og Gibbs-White sist
   på benken (testbanen i `codex/gw_ute15*/planer.json`). Et nytt bytte før samme frist koster 4 poeng, siden gratisbyttet er brukt.
   Tapet mot beste handling med full informasjon er 0,13 / 0,09 (én runde) eller 0,76 / 0,48 (tre runder); et ekstra bytte med
   poengtrekk er ikke testet.
4. **Har prisene gjort byttet ufinansierbart** (for eksempel Gibbs-White 8,1 og Tavernier ned til 6,9): **Trafford → Verbruggen**
   (BHA keeper, 4,8) er beste ettbytte som beholder Ødegaard. Med startbank 1,3 gir det +0,94 / +5,64 mot rull med samme bank, men
   nesten alt kommer fra senere byttebaner, så robustheten er begrenset. Det er bedre enn rull i begge sett, så
   beslutningsregelen velger det. Bank 1,3 er en proxy; faktiske nye enkeltpriser er ikke testet.
5. **Haaland (MCI) bekreftet ute:** kaptein Gibbs-White, vise De Cuyper (utledet fra `motor/kapteiner.csv`). Er han bare tvilsom,
   behold ham som kaptein: spiller han ikke, tar visen (Gibbs-White) over. Ingen terskel for tvil er testet.
6. **Andre i elleveren meldt ute:** bytt inn i lovlig formasjon (minst tre forsvarere): for en forsvarer Silva, så Justin; for en
   midtbane- eller angrepsspiller Barry; keeper Trafford for Tzolakis. Benkrekkefølgen Barry, Silva, Justin gjelder autobyttene.
7. **Viser appen 2 gratisbytter** (ikke ventet): ta også **Trafford → Verbruggen**, bank 0,4. Beste plan som beholder Ødegaard med 2 FT:
   304,80 / 349,01 mot 304,54 / 347,67 for bare P (+0,25 / +1,34) og 304,77 / 346,23 for rull (+0,03 / +2,78; codex-marginen er
   ikke robust, og ingen skadetest er kjørt for FT2-planene) (`codex/ft2_beste/alternativer_felles.csv`) **[modell]**. Claudes variant
   P + Van Hecke → Muharemović ga 304,96 / 347,74.
8. Sjekk i appen: bank 0,1 (0,4 med 2 FT), kaptein Haaland, vise Gibbs-White, benkrekkefølge Barry, Silva, Justin, og Trafford
   (Verbruggen med 2 FT) som keeper på benken.

## Uenighet mellom agentene og hva kritikken endret

- **Codex er enig** i Tavernier → Gibbs-White og i Haaland / Gibbs-White, og betinget enig i å bytte tidlig (runde 2 punkt 4).
- **Topp-ti-skjevheten:** Claudes forslag (`claude/forslag.md`) brukte den eldre «repo overvurderer topp ti med 1,22». Den er ikke lenger
  tydelig. Codex brukte de gjeldende skjevhetene; den relevante er repo-overvurderingen av midtbane 7,5–9,9, som halverer repo-gevinsten
  men ikke snur den.
- **Tidspunktet:** Claude spurte om nyhetsrisikoen taler for å vente til etter pressekonferansene. Codex' stresstest gir et lite tap
  (0,11–0,62) mot 0,96 for første krymping av marginen. I runde 3 påpekte Codex at det ikke gir noen forventning uten sannsynligheter;
  anbefalingen om å bytte tidlig står nå som betinget av en uttalt antakelse (punkt 1), med unntakene i punkt 2–3.
- **Reserve ved prisfall:** Claude ville rulle. Codex fant Trafford → Verbruggen positivt i begge sett ved bank 1,3; det er reserven,
  med forbehold om at gevinsten ligger i senere baner. Claudes «rull er akseptabelt hvis tiden er knapp» er fjernet etter runde 3:
  regelen velger Verbruggen-byttet.
- **Visekaptein:** Codex viste at visevalget er nesten likt og flyttes av skjevhetene; Gibbs-White står fordi forskjellen er 0,0045.
- **Runde 3 (kontroll av denne filen)** fant én avrundingsfeil (+0,26 → +0,25 med 2 FT) og ba om presiseringer som er tatt inn:
  sannsynlighetsantakelsen bak tidlig kjøp, at 0,96 ikke er en fast pris per prisendring, lovlig formasjon ved innbytte, kapteinsbytte
  bare ved bekreftet Haaland-fravær, fravær utover R17 ikke testet, eksakte overgangstall og 10 FH + 3 WC i FT-empirien. Øvrige tall
  stemte (`codex/kontroll.md`, «Runde 3»).
- Claudes egne alternativer (Wirtz, Evanilson) tapte mot P i begge sett og er forkastet.

## Hvem gjorde hva

- **Claude:** fletting av Free Hit nå-grenen (`c34cb8d`), empirisk kontroll av gratisbytter etter chip, datagrunnlag og R14-evaluering
  (agenten `fpl-datagrunnlag`), antakelser, eget forslag før motortallene, oppsett, frysing av repoets poengfiler, kritikk,
  oppsummering av Codex' FT2-kjøring, beslutning og prognose.
- **Codex:** motorkjøringen, kontrollen av alle punkter i oppdrag 1 (gjenregning, toppspillere, kjøpsunivers, skadetest,
  beslutningsregel, prisrisiko, kaptein og skjevheter), i oppdrag 2 nyhetsrisiko, reserve ved bank 1,3 og FT2-kjøringene, og i
  oppdrag 3 FT2- og tidspunktsvurderingen og kontrollen av denne filen. Oppdrag 1 brukte 0,91 mill. input-tokens (18 kall). Oppdrag 2
  stoppet på bruksgrensen etter 0,45 mill. (14 kall) med FT2-kjøringene ferdige, men ikke skrevet inn; Claude leste dem fra
  `codex/ft2/` og `codex/ft2_beste/`. Oppdrag 3 gikk i ny tråd etter at kvoten kom tilbake (0,56 mill., 8 kall, ingen kjøringer).
