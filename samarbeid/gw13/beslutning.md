# Beslutning runde 13 (2026/27)

Claude tok beslutningen 2026-11-30 ca. 20:20 UTC, etter analyse og to runder med Codex (modell `gpt-6-astra`; begge rundene ble
avbrutt av Codex' bruksgrense, se `oppgaver.md`). Prognosen er frosset i `prognose/prognose_R13.json`, med sjekksummer i
`prognose/SHA256SUMS`. Den skal ikke endres etter fristen tirsdag 1. desember 18:30 UTC (19:30 norsk tid).

Tallpar er codex / repo_hybrid. Alle forventede poeng er modellresultater fra ukemotoren (`motor/`, første uke med motoren), ikke
observasjoner. Automatisk kjøring; Simen har ikke gitt opplysninger denne uken. Repoets poengfiler er bygget lokalt med repoets egen
kode fordi GitHub-boten ikke hadde kjørt (reserveløsningen, se `oppgaver.md`).

## Handling nå

| | |
|---|---|
| Bytter | **Bogle → Silva (BOU) og Mbeumo → Barnes (NEW)** (2 gratisbytter) |
| Poengtrekk | 0 |
| Bank | £1,5m (salg 4,8 + 7,7, kjøp 5,1 + 6,0). Etter prisjusteringen i natt trolig £1,3m (Barnes kan stige, Mbeumo falle); byttene går uansett |
| Gratisbytter | Antatt 2 → 1 til R14. **Bare 1:** bare Mbeumo → Barnes. **3:** samme to bytter, 2 til R14 |
| Chips | Ingen. Free Hit 1: planleggingsdato **R18** (R14 nesten like god; vurderes før R14-fristen). Wildcard, Bench Boost og Triple Captain er brukt |

**Startellever (3-4-3):** Tzolakis; Gabriel, Van Hecke, Silva; Tavernier, Groß, Rudoni, Barnes; Barry, Isak, Haaland.
**Kaptein:** Haaland. **Visekaptein:** Tavernier.
**Benk:** Trafford (GK); 1. Ødegaard, 2. De Cuyper, 3. Justin.

Kilde: `motor/planer.json`, felles C, R13. Tzolakis (NFO hjemme) står foran Trafford (MCI borte). Etter byttene har ARS, BOU, BHA
og LEE to spillere hver.

## Rullerende plan R13–R20 (alt etter R13 er foreløpig)

| Runde | Frist (UTC) | Plan |
|---|---|---|
| R13 | 1. des 18:30 (midtuke) | Bogle → Silva, Mbeumo → Barnes. Kaptein Haaland, vise Tavernier. |
| R14 | 5. des 11:00 | *Foreløpig:* 1 gratisbytte. Motorens bane selger Ødegaard til Gibbs-White, men Ødegaard-regelen gjelder, og Gibbs-White er i en prisklasse begge poengsett overvurderer. Ny beregning. **Free Hit i R14 vurderes** (se usikkerhet 4). |
| R15 | 12. des 13:30 | *Foreløpig:* bytter etter ny beregning. |
| R16–R17 | 19. og 26. des | *Foreløpig:* gratisbytter etter behov. |
| R18 | 29. des 18:00 | *Foreløpig:* **Free Hit** (beste dato i rutenettet for denne planen). |
| R19 | 1. jan 18:30 | Siste runde Free Hit 1 kan brukes. Bygg mot nytt chipsett. |
| R20 | 5. jan 18:00 | Nytt sett: Wildcard, Free Hit, Bench Boost og Triple Captain. |

## Hvorfor

**Beslutningsregelen (RUTINE steg 5).** Tabellen er `motor/alternativer_felles.csv` fra kjøringen med `fh_start` 18 (alle planer på
FH18, 2 FT), med den parede skadetesten i `motor/parvise.csv`.

| Plan, minus A (spare) | R13 | R13–R19 nominelt | 1 % nye fravær | 2 % nye fravær | Blanding nominelt |
|---|---|---|---|---|---|
| **C: Bogle, Mbeumo → Silva, Barnes** | +1,86 / +1,76 | **+2,86 / +4,00** | +2,70 / +3,32 | +2,50 / +2,82 | 455,22 |
| Selg_Odegaard: Ødegaard, Mbeumo → Barnes, Gibbs-White | +1,56 / +1,95 | +2,55 / +4,19 | +2,40 / +3,54 | +2,25 / +3,13 | 455,16 |
| B: Ødegaard → Barnes | +0,85 / +0,70 | +1,85 / +2,94 | +1,71 / +2,31 | +1,57 / +1,89 | 454,18 |
| Mbeumo → Gibbs-White | +0,81 / +1,40 | +0,56 / +2,49 | +0,59 / +2,30 | +0,57 / +2,17 | 453,32 |
| Mbeumo → Barnes | +1,02 / +1,09 | +1,02 / +1,09 | +1,04 / +1,04 | +1,00 / +0,96 | 452,85 |
| Claude_P: Isak, Mbeumo → N.Jackson, Rogers | −0,38 / +1,96 | −4,39 / +4,11 | −4,37 / +3,81 | −4,46 / +3,54 | 451,65 |

- **X** (høyest blanding) er C, nominelt og ved 1 % nye fravær. Ved 2 % ligger Selg_Odegaard 0,03 over C. Den selger Ødegaard og
  faller på **Ødegaard-regelen** (salg bare ved mer enn ca. 3 poeng i begge poengsett mot beste plan som beholder ham; her −0,30 / +0,19
  nominelt). Blant planene regelen tillater, er C øverst i alle tre.
- **R** (beste plan som ikke er dårligere enn rull i noe poengsett) er også C. X = R, så C velges. Søkestøyen S trengs ikke; den er
  uansett gulvet 1,0, fordi C-totalene ikke faller når antall gratisbytter øker (`motor/ft_folsomhet.csv`).
- C slår A i 99 % av skadeverdenene ved 1 % og 94,5 % ved 2 % (mot A, ikke mot alle planer).

**Fremfor å spare.** C er positiv mot A i begge poengsett i alle vinduer: R13 alene, R13–R16, hele horisonten og med nye fravær.
Gevinsten avhenger ikke av motorens senere bytter: med fast tropp R13–R17, uten senere bytter, gir C +3,40 / +3,60 med motorens eksakte
autobytter og felles lagvalg (Codex, `codex/runde2_fast_tropp_total.csv`) og +2,41 / +2,43 i Claudes enkle kontroll uten autobytter.
Bogle er utestengt i R13, og Mbeumo har startet bare én av de to siste kampene (21 og 45 min). Silva ble solgt for Bogle i R12;
modellen har ham foran Bogle og Justin over horisonten, og Bogle-salget gir i tillegg R13-poeng.

**Fremfor wildcard.** Ikke tilgjengelig: Wildcard 1 ble brukt i R9, og det andre settet gjelder fra R20.

**Fremfor Mbeumo → Gibbs-White.** C er bedre i begge poengsett med motorens senere bytter (+2,29 / +1,51) og i skadetesten.
Codex' faste tropp-test går motsatt vei (Gibbs-White alene +1,77 i blandingen over C når troppen låses til R17), men hele forskjellen
ligger i repo-settet (+3,81; codex foretrekker C med 0,27). Gibbs-White (7,8) er i gruppen MID 7,5–9,9, som begge poengsett tydelig
overvurderer i prognoseevalueringen. Det byttet har dessuten null slingringsmonn i pris (salg 7,7 + bank 0,1 = 7,8).

**Ikke Claudes forslag P** (Isak → N.Jackson, Mbeumo → Rogers): negativ i codex-settet i alle vinduer (−4,39 over horisonten). Den grove
kontrollen i `claude/forslag.md` brukte repoets rå xP uten motorens minutter. Isaks lave rå repo-xP skyldes delvis lave repo-minutter.

**Ødegaard beholdes.** Ingen plan som selger ham passerer regelen: Selg_Odegaard −0,30 / +0,19 mot C; D3 med 3 FT +0,56 / +0,89 mot C.

**Kaptein Haaland, vise Tavernier.** Ekstrakopien er 6,22 / 8,00 for Haaland (blanding 7,11), mot Isak 5,85 og Tavernier 5,79
(`motor/kapteiner.csv`). Haaland spiller hjemme mot Leeds. Med de tydelige skjevhetene lagt til (Codex' følsomhetstest) står paret, og
Tavernier går forbi Isak som nest beste. Repo-settets overvurdering av Haaland fra gw12 er ikke lenger tydelig (−3,20, SE 1,94).

**Prognoseevalueringen** (R8–R12, fem runder, R12 foreløpig) har fem tydelige skjevheter: codex undervurderer MID < 5,0 (+0,63), MID
5,0–7,4 (+0,44) og FWD 5,0–7,4 (+0,70) og overvurderer MID 7,5–9,9 (−0,93); repo overvurderer MID 7,5–9,9 (−1,40). Brukt som uttalt
antakelse i to ting: valget ved bare ett gratisbytte (under) og en følsomhetstest av byttene. Lagt additivt til spillerpoengene på
motorens eierbaner blir C mot A +3,54 / +4,47 (`claude/kalibreringsfolsomhet.py`). Modellen er ikke endret.

## Forventning (modellresultater)

| | codex | repo_hybrid |
|---|---|---|
| R13, anbefalt ellever med kaptein, fast lag uten autobytter (frosset) | 57,1 | 63,7 |
| R13, rull (frosset) | 55,7 | 62,6 |
| R13, anbefalt minus rull (frosset) | +1,5 | +1,1 |
| R13–R15, anbefalt minus rull, **samme R13-ellever låst i tre runder** (frosset) | +2,4 | +0,3 |
| R13–R19, C mot A, motoren med senere bytter og FH18 | +2,9 | +4,0 |
| R13–R19, C mot A, 2 % nye fravær (200 parede verdener) | +2,5 | +2,8 |

Den låste tretrundersraden holder også Bogle utenfor i R14–R15 og er derfor lav i repo-settet. Gevinsten er realistisk 2–4 poeng over
sju runder, på størrelse med usikkerheten i modellene.

## Usikkerheter

1. **Gratisbytter:** antatt 2 (1–3 er mulig; wildcardregelen fra R9 er ikke verifisert). **Bare 1:** gjør bare Mbeumo → Barnes
   (bank £1,8m). Ellever da: Tzolakis; Gabriel, Van Hecke, De Cuyper; Tavernier, Groß, Rudoni, Barnes; Barry, Isak, Haaland.
   Benk: Trafford; Ødegaard, Justin, Bogle. Samme kaptein og vise. Mbeumo → Gibbs-White er like godt nominelt (0,05 i blandingen),
   men Barnes er bedre i begge poengsett med skjevhetene (−1,57 / −1,09 for Gibbs-White, `codex/runde2_bias_total.csv`) og tåler
   prisendringer. To bytter med −4 er dårligere (blanding 451,22). **3:** samme to bytter som med 2, og spar to til R14.
2. **Gevinsten bygger på oppfølging:** horisonttallene forutsetter at laget forbedres videre. Med helt fast tropp er Gibbs-White alene
   bedre i blandingen (se over). Forskjellene mellom de beste planene er under 1 poeng.
3. **Mbeumo:** status `a` uten nyhet; byttet ut etter 21 min i R11 og innbytter i R12 (en omtale med uklar dato sier taktisk benking). Uten Claudes
   minuttoverstyring er C fortsatt +2,42 / +3,64 mot A (`claude/sens_mbeumo_frisk/`). Det viser robusthet mot å fjerne overstyringen,
   ikke mot alle tenkelige scenarioer for en helt frisk Mbeumo.
4. **Free Hit-dato:** R18 er planleggingsdato. For denne troppen foretrekker codex R14 svakt og repo R18; C mot A med A på sin egen beste
   dato (R14) er +1,75 / +2,15. **Motoren kan ikke regne Free Hit i runden som analyseres.** Skal FH14 vurderes neste uke, må det bygges
   før R14-analysen (frist 5. des 11:00 UTC).
5. **Data:** repoets poengfiler er bygget lokalt (identiske API-tall, botens kode). R12 er ikke offisielt `data_checked`. Motorens
   lagstyrke bruker bare R1–R11, mens spillerdataene har med R12.
6. **Priser:** stigning for Barnes og fall for Mbeumo i natt gir bank £1,3m i stedet for £1,5m. Ingen konsekvens for R13.

## Før fristen (tirsdag 19:30 norsk tid)

- Sjekk antall gratisbytter i appen (se usikkerhet 1).
- Gjør byttene **helst i kveld før kl. 01:00 norsk tid** (prisjusteringen 1. des 00:00 UTC), så banken blir £1,5m. Det går også fint
  tirsdag (bank trolig £1,3m). Å vente gir mulighet til å reagere på tirsdagens nyheter om Barnes og Silva; begge er uten flagg nå.
- **Barnes meldt ute før byttet:** Bogle → Silva og Mbeumo → Manzambi (AVL, 6,2), bank £1,3m (Codex' søk: 428,14 / 480,42, +2,14 / +2,84
  mot A; `codex/runde2_barnes_ute_retur_R14_finale.csv`).
- **Silva meldt ute før byttet:** Bogle → Konsa (ARS, 4,9) og Mbeumo → Barnes, bank £1,7m (427,43 / 480,83;
  `codex/runde2_silva_ute_retur_R14_finale.csv`). Arsenal får da tre spillere.
- **Haaland tvilsom eller ute:** kaptein Tavernier, vise Isak.
- Sett laget tirsdag etter lagnyhetene. Første R13-kamp er 21:00 norsk tid, 90 minutter etter fristen.

## Uenighet mellom agentene og hva kritikken endret

- Claude foreslo P (Isak → N.Jackson, Mbeumo → Rogers) før motorens tall. Motoren og Codex viste at P er negativ i codex-settet. Forkastet.
- Codex anbefalte C allerede i første runde, etter å ha kjørt motoren på nytt med FH18. Claude kjørte den offisielle tabellen med
  `fh_start` 18 og skadesimulering, testet Mbeumo-antakelsen og skjevhetene, og var enig.
- **Kritikken endret valget ved 1 FT:** fra Mbeumo → Gibbs-White (Codex' første runde) til Mbeumo → Barnes. I runde 2 rettet Codex
  Claudes begrunnelse (FT2-banen er ikke bevis for FT1-valget), men den riktige FT1-kontrollen støttet Barnes enda tydeligere.
- Codex' innvendinger i runde 2, tatt inn over: «99 %» gjelder mot A; Mbeumo-testen er ikke bevis for alle frisk-scenarioer; gevinsten
  forutsetter oppfølging (fast tropp-testen); prisrisikoen er et argument for fleksibilitet, ikke et krav om å kjøpe før tirsdag.
- Codex' runde 2 ble avbrutt av bruksgrensen før reserveplanene var skrevet inn i `codex/kontroll.md`. Claude leste dem fra Codex'
  resultatfiler (`codex/runde2_*_ute_*_finale.csv`, `codex/runde2_reserve_oppfolging.log`).

Det er ingen gjenstående uenighet om handling, kaptein og vise.
