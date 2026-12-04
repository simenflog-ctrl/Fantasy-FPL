# Codex-kontroll R14, 2026/27

**Enig i FH14**, men med liten margin: +1,485 / +1,953 mot beste tillatte ordinære plan med 1 FT; +0,965 / +0,479 med 2 FT (punkt 7).
Med Ødegaard beholdt er FH14-totalen 367,033 / 411,146 ved 1 FT; rå A_FH14 gir 367,837 / 411,534 (punkt 7 og 9).
Paret skadetest, 2 % og 1 FT: +1,357 / +1,692 mot beste ordinære plan (`behold_skade_ft1_skadepar.csv`).
**Enig i B.Fernandes kaptein, Haaland vise**: +0,104 i blandingen, bare +0,063 etter topp-ti-stress (`runde2_kaptein.json`).
Beste funne prisreserver gir R14 **61,643 / 72,778** ved bank 1,4 og **61,615 / 72,580** ved bank 1,1 (`runde2_beste_prisreserver.json`).
Sterkere benk kan koste bare 0,014 blandingspoeng; nøyaktig lag er mindre robust enn FH-valget (`benk_motor_resultat.json`).
Horisonten stopper ved R19; søkestøy, usikker FT-regel og fremtidige nyheter begrenser konklusjonen. Ingen ferdige hovedkjøringer er gjentatt.

**Status: FERDIG, runde 1 og 2.** Ingen lagendringer er gjennomført. Tallpar er codex / repo_hybrid; blandingen er 50/50, og plantall er etter poengtrekk. Alle beregninger bygger på frosne data fra 4. desember. Kontrollen bruker ingen nye nyheter.

## Grunnlag og avgrensning

**Verifisert i lokale API-filer:** lag 7089878, bank £1,5m, troppen i `../grunnlag.md`, frist 5. desember 2026 kl. 11:00 UTC (12:00 norsk tid), ingen u/n/i/s-flagg i egen tropp og ingen blanke/doble runder i horisonten. R13 er spilt foreløpig, ikke `data_checked`. Kilder: `../data/bootstrap.json`, `../data/picks_gw13.json`, `../data/fixtures.json`, `../data/salgspriser.json`.

**Antakelser:** ett gratisbytte, eventuelt to; uendrede priser/kamper; Claudes minuttfaktor for Van Hecke og Justin; gratisbytter beholdes gjennom FH uten ukens +1. Nyheter og spilletid er Claudes ansvar (`../claude/forutsetninger.md`, `../claude/minutter_overstyring.csv`).

**Modellresultater:** R14–R19. Motoren verdsetter ikke tropp, bank eller gratisbytter etter R19. Dette er et rullerende beslutningsgrunnlag for sesongmålet, ikke en bevist optimering av hele resten av sesongen. Senere modellbytter er scenarioer, ikke ordre.

Runde 2 gjenbruker kontrollfiler fra runde 1; tidligere ukefiler er ikke lest på nytt. Ingen AGENTS.md funnet. Ingen kodeendringer i motorene, pakkeinstallasjon, ny frysing, nettverk, fletting eller commit. `samsvar.json` viser kildekontroll.

## 1. Motorstatus og avvik

| Kjøring | Status | Skadesim |
| --- | --- | --- |
| main | OK | 200 verdener per rate |
| fh_naa | OK | 200 verdener per rate |
| fh15 | OK | av (trekk=0) |
| egne | OK | av (trekk=0) |
| behold_odegaard | OK | av (trekk=0) |
| behold_odegaard_ft2 | OK | av (trekk=0) |
| behold_skade_ft1 | OK | 200 verdener per rate |
| behold_skade_ft2 | OK | 200 verdener per rate |

Hovedkjøringen bruker Claudes uendrede `../motor/oppsett.json`; logg `main_kjoring.log`. Bare denne opprinnelige kjøringen skrev i `../motor/`; runde 2 skriver utelukkende i `codex/`. Alle varianter har eget `oppsett.json` og `kjoring.log`; `kjor_variant.py` viser importsti og bruker `kjor.kjor`. Inputhashene er bevart i `datakontroll.json` og motorenes kontrollfiler.

Avvik/begrensninger:

- Lagstyrke bruker ferdigmarkerte kamper til R12, mens spillerhistorikken tar med foreløpig R13. Tolv kamper per lag i `../motor/lagstyrke.csv`; kontrollert i `datakontroll.json`.
- Repo-input har R13–R18; R13 brukes ikke til fremtidsprognosen. R19 repo_hybrid er lik codex for alle spillere. `repo_rader_uten_bruk=895` betyr kombinasjoner med null repo-minutter eller ulikt kampantall, ikke 895 uavhengige datatap. Ved manglende råprognose brukes også codex; dette tallet teller ikke alle slike tilfeller. Kilder: `../motor/kontroll.json`, `../../motor/poeng.py`, `datakontroll.json`.
- Kjøpsfilteret tillater d-spillere ned til 0,35 (punkt 4). Hovedmotorens senere byttepolitikk håndhever ikke Ødegaard-regelen (punkt 7).
- Avgrenset heuristisk søk, ingen prisprognose eller sluttverdi for lag/bank/FT. Flere FT kan gi en svakere funnet bane, selv om mulighetsrommet egentlig blir større (punkt 7 og 9).

## 2. Uavhengig gjenregning av planpoeng

`etterkontroll.py` summerer eksportert spillerpoeng × eksportert vekt − trekk per runde. Vektene inkluderer autobytter og kaptein/vise. Dette er en uavhengig kontroll av eksport/regning, ikke en ny implementasjon av autobyttealgoritmen.

| Plan | Gjenregnet codex / repo | Lagret codex / repo |
| --- | --- | --- |
| A | 365,612 / 409,325 | 365,612 / 409,325 |
| B | 366,680 / 410,600 | 366,680 / 410,600 |

B − A = 1,068 / 1,276. Største totalavvik for hovedkjøringen er 1.76e-06 poeng; seks desimaler i spillerpoeng.csv forklarer dette. Alle felles planer er gjenregnet, også grenens FH14 og egne varianter. Lagstørrelse, formasjon, klubbgrense, ikke-negativ bank, kaptein/vise, nye kjøps status og benk er kontrollert. Kilder: `main_gjenregning.csv`, `main_gjenregning_total.csv`, `main_etterkontroll.json`; tilsvarende prefikser for øvrige kjøringer. Motorens egen uavrundede kontroll står i `../motor/kontroll.json`.

## 3. Toppspillernes nivå

| Spiller | Snitt/spilt | Siste fem | R14 codex / hybrid | Rå repo R14 | Motor-/repo-minutter |
| --- | --- | --- | --- | --- | --- |
| Haaland | 6,846 | 4,600 | 5,698 / 7,483 | 7,606 | 84,220 / 85,600 |
| B.Fernandes | 4,333 | 3,800 | 4,979 / 7,494 | 7,633 | 79,040 / 80,500 |
| Isak | 5,833 | 3,800 | 4,917 / 4,432 | 3,768 | 75,630 / 64,300 |
| Gibbs-White | 5,167 | 6,000 | 4,721 / 5,294 | 5,387 | 79,990 / 81,400 |

Kilde: `toppspillere.csv`, fra `../data/element_summary/`, bootstrap, `../motor/spillerpoeng.csv` og frosset `../motor/input/expected_points.csv`. Sesongssnittet er per kamp med minutter; siste fem er per runde R9–R13, inkludert nuller. Historikkens poengsummer stemmer med bootstrap. Observerte snitt er ikke motstanderjusterte fasiter.

Haaland er lavere i codex enn sesongsnittet, men høyere i repo. B.Fernandes har særlig høyt repo-nivå mot både historikken og codex; dette driver FH14-kapteinsvalget. Isaks rå repo-xP er lav delvis fordi repo bruker færre minutter; motorskaleringen løfter ham. Gibbs-Whites siste fem støtter et høyere nivå enn hans codex-prognose, men hans prisklasse overvurderes systematisk i repo. Ingen av disse observasjonene alene beviser at spilleren er feilpriset i modellen. Claudes rå-xP-argument for Isak-salg er derfor ikke tilstrekkelig.

## 4. Kjøpsunivers og benk

212 kjøpbare, ingen status u/n/i/s eller 0 prosent (`kjopsunivers.csv`, `datakontroll.json`). Tre d-spillere har p_start under 0,5: Gudmundsson 0,3716, Milenković 0,4582 og Yirenkyi 0,3604. Motoren tester normalt R15 og har en 0,35-grense for d-spillere. Dette er et reelt avvik fra en absolutt 0,5-regel og er dokumentert uten kodeendring.

Ingen av disse tre er kjøpt i de kontrollerte felles planene. Alle benkespillere i hovedkjøringen, FH14 og de egne nominelle variantene har p_start ≥ 0,5 i alle runder, og alle nye kjøp har tillatt status. Kilder: `*_benk.csv`, `*_etterkontroll.json`. Skadeverdener kan selvfølgelig gi senere fravær; kravet her gjelder den nominelle kjøps-/minuttmodellen.

## 5. Søksdekning: spare, ett bytte, trekk og FH15–19

Hovedsøket fullvurderte 1/13/22/7/7 kandidater med henholdsvis 0/1/2/3/4 bytter etter siling (`main_kjoring.log`, `../motor/byttesok.csv`). Ny FH15-kjøring har 25 tobyttekandidater. Alle enkeltbytter innen universet undersøkes i silingen, og finansieringspar bygges fra de beste enkeltkandidatene; dette er ikke uttømmende søk over alle pakker.

| Plan | Handling | Trekk nå | R14–R19 | Mot A |
| --- | --- | --- | --- | --- |
| A | Spare | 0 | 365,612 / 409,325 | 0,000 / 0,000 |
| B | Ødegaard → Gibbs-White | 0 | 366,680 / 410,600 | 1,068 / 1,276 |
| C | Ødegaard, De Cuyper → Muharemović, Gibbs-White | 4 | 362,353 / 405,799 | -3,259 / -3,525 |
| D3 | Van Hecke, Isak, Barnes → Evanilson, Diop, B.Fernandes | 8 | 352,871 / 409,078 | -12,741 / -0,247 |
| D4 | Ødegaard, Van Hecke, Isak, Barnes → O'Shea, B.Fernandes, Gibbs-White, Isidor | 12 | 349,599 / 405,891 | -16,013 / -3,434 |

Kilde: `../motor/alternativer_felles.csv`. C har ett poengtrekk med 1 FT; D3/D4 har flere. Ingen av dem forsvarer trekkene. Den bedre C funnet ved ny FH15-kjøring gir 363,344 / 407,201, fortsatt svakere enn A med ett FT.

| FH-runde | A codex / repo | B codex / repo |
| --- | --- | --- |
| 15 | 365,612 / 409,325 | 366,680 / 410,600 |
| 16 | 366,036 / 405,901 | 367,104 / 407,177 |
| 17 | 364,129 / 408,354 | 365,619 / 410,336 |
| 18 | 365,087 / 407,049 | 365,915 / 409,143 |
| 19 | 365,194 / 404,718 | 366,158 / 405,609 |

FH-tabellen viser A og B fra `../motor/chiprutenett.csv`, etter lik byttepolitikk. B foretrekker FH16 i codex alene og FH15 i repo/blanding; FH18 er ikke lenger førstevalg. De egne alternativenes beste chipdatoer er også kontrollert i `egne/chiprutenett_egne.csv` og `behold_odegaard*/chiprutenett_egne.csv`; ingen oversett senere chipdato gjør dem bedre enn FH14 i blandingen blant de testede tillatte valgene.

## 6. Claudes tre forslag

| Plan | R14–R19 | Mot A, horisont | Mot B, horisont | Mot A, R14 | Mot B, R14 |
| --- | --- | --- | --- | --- | --- |
| Claude_P | 362,993 / 407,658 | -2,619 / -1,667 | -3,686 / -2,943 | -0,264 / 0,362 | -1,332 / -0,914 |
| Claude_P2 | 362,825 / 411,075 | -2,787 / 1,750 | -3,855 / 0,474 | -0,656 / 0,446 | -1,723 / -0,830 |
| Claude_P3 | 362,768 / 406,845 | -2,844 / -2,480 | -3,911 / -3,756 | 0,112 / 0,406 | -0,955 / -0,869 |

Kilde: `../motor/alternativer_felles.csv`, differanser i `main_sammenligning.csv`. P = Barry → Evanilson, P2 = Isak → Evanilson, P3 = Barry → Calvert-Lewin. P/P3 taper over horisonten i begge sett; P2 taper codex og vinner repo mot A, og taper blandingen. Ingen slår B eller FH14 i begge sett. Med 2 FT står P2 sterkere i repo, men poengsettene er fortsatt uenige (`../motor/ft_folsomhet.csv`).

## 7. Egne alternativer, Ødegaard-regelen og 1/2 FT

Egne alternativer er kjørt med den uendrede hovedmotoren, `kjor.kjor(..., ut=.../egne, oppsett=...)`; se `kjor_variant.py` og `egne/oppsett.json`. Ingen alternativ poengmodell er skrevet.

| Eget alternativ | Ut → inn | Horisont | Mot A |
| --- | --- | --- | --- |
| Codex_Tav_Gibbs | Tavernier → Gibbs-White | 364,953 / 408,354 | -0,659 / -0,971 |
| Codex_VH_Muh | Van Hecke → Muharemović | 366,372 / 410,276 | 0,760 / 0,951 |
| Codex_Justin_Muh | Justin → Muharemović | 364,502 / 406,304 | -1,110 / -3,021 |
| Codex_Isak_Jackson | Isak → N.Jackson | 362,476 / 410,886 | -3,136 / 1,561 |
| Codex_Rudoni_Manzambi | Rudoni → Manzambi | 364,299 / 405,994 | -1,313 / -3,331 |
| Codex_Tav_Gibbs_VH_Muh | Tavernier, Van Hecke → Muharemović, Gibbs-White | 361,721 / 405,309 | -3,891 / -4,015 |
| Codex_VH_Muh_Barry_Evan | Van Hecke, Barry → Evanilson, Muharemović | 359,430 / 404,466 | -6,182 / -4,858 |
| Codex_Justin_Muh_Isak_Jackson | Justin, Isak → N.Jackson, Muharemović | 358,159 / 408,266 | -7,453 / -1,059 |

Kilde: `egne/alternativer_felles.csv`, med 1 FT og FH15. Beste egne ordinære er Van Hecke → Muharemović; gevinsten mot A er 0,760 / 0,951. Den er liten og gir ikke et sterkt argument for et permanent bytte dersom FH ikke brukes.

**Ødegaard-regelen kontrolleres mot en plan som faktisk beholder ham.** Hoved-A selger ham i R16. Hoved-Bs gevinst mot A er derfor ikke alene en gyldig langtidskontroll. Grenens eksisterende `behold=[15]` er brukt i `behold_odegaard/` og `behold_odegaard_ft2/`; det hindrer senere ordinært salg så lenge han er tilgjengelig. Midlertidig utelatelse i FH er ikke permanent salg. I skadeverdener kan motoren fortsatt selge ham hvis han er ute, en eksplisitt begrensning i testen.

| FT | Plan | Horisont | Mot A samme behold-test |
| --- | --- | --- | --- |
| 1 | A | 364,788 / 408,241 | 0,000 / 0,000 |
| 1 | Codex_VH_Muh | 365,548 / 409,193 | 0,760 / 0,951 |
| 1 | B | 366,680 / 410,600 | 1,892 / 2,359 |
| 1 | A_FH14 | 367,033 / 411,146 | 2,245 / 2,905 |
| 2 | A | 364,788 / 408,241 | 0,000 / 0,000 |
| 2 | Codex_Tav_Gibbs_VH_Muh | 365,721 / 409,309 | 0,933 / 1,068 |
| 2 | C | 367,344 / 411,201 | 2,556 / 2,960 |
| 2 | A_FH14 | 366,686 / 409,788 | 1,898 / 1,546 |

Kilder: `behold_odegaard/alternativer_felles.csv`, `behold_odegaard_ft2/alternativer_felles.csv`, tilhørende `*_eierbane.csv` og `oppsett.json`. Med 2 FT er C den nye søkevinneren (Ødegaard/Van Hecke → Gibbs-White/Muharemović). B med 1 FT og C med 2 FT gir henholdsvis 1,132 / 1,408 og 1,623 / 1,892 mot beste ordinære beholdeplan — begge under **strengt mer enn 3 poeng i begge sett**. Ingen permanent Ødegaard-salgsplan godkjennes. Mot FH14 er salgsplanene enda mindre attraktive.

FT2 er et nytt søk, ikke bare en omprising av FT1-kandidater. Det endrer likevel ikke FH14-troppen. Økt FT-antall senker FH14 med -0,347 / -1,358 i de låste behold-kjøringene: dette er søkestøy i fremtidspolitikken, ikke negativ reell verdi av et ekstra gratisbytte. Senere optimalisering kan alltid velge å ikke bruke det ekstra byttet.

Parede skadetester med Ødegaard beholdt:

| Forskjell | Rate | codex / repo | Blanding | Paret SE blanding | Andel > 0 blanding |
| --- | --- | --- | --- | --- | --- |
| A_FH14 − A | 0.01 | 2,114 / 2,651 | 2,383 | 0,050 | 0,970 |
| A_FH14 − A | 0.02 | 1,931 / 2,334 | 2,133 | 0,072 | 0,935 |
| A_FH14 − Codex_VH_Muh | 0.01 | 1,448 / 1,861 | 1,654 | 0,032 | 0,985 |
| A_FH14 − Codex_VH_Muh | 0.02 | 1,357 / 1,692 | 1,525 | 0,056 | 0,940 |

Kilde: `behold_skade_ft1_skadepar.csv`, beregnet fra `behold_skade_ft1/skadetrekk.csv`.

| Forskjell | Rate | codex / repo | Blanding | Paret SE blanding | Andel > 0 blanding |
| --- | --- | --- | --- | --- | --- |
| A_FH14 − A | 0.01 | 1,906 / 1,646 | 1,776 | 0,034 | 0,990 |
| A_FH14 − A | 0.02 | 1,821 / 1,588 | 1,705 | 0,053 | 0,965 |
| A_FH14 − Codex_Tav_Gibbs_VH_Muh | 0.01 | 1,019 / 0,705 | 0,862 | 0,048 | 0,990 |
| A_FH14 − Codex_Tav_Gibbs_VH_Muh | 0.02 | 0,986 / 0,776 | 0,881 | 0,057 | 0,965 |

Kilde: `behold_skade_ft2_skadepar.csv`, beregnet fra `behold_skade_ft2/skadetrekk.csv`.

## 8. Ny kjøring med fh_start=15

`fh15/kontroll.json` er OK. Samme input og oppsett som hovedkjøringen, bortsett fra `fh_start=15` og `skadesim.trekk=0`. Skadesimulering er ikke gjentatt for denne isolerte søkekontrollen. B, A og Claudes alternativer har identiske felles hovedtall; C og D4 endrer handling. C blir Ødegaard/Van Hecke → Muharemović/Gibbs-White og bedres med 0,990 / 1,402 mot hoved-C. B er fortsatt beste ordinære plan; Ødegaard-regelen avviser den. FH15 forblir beste senere dato, så ingen ytterligere datoiterasjon er nødvendig. Kilder: `fh15/oppsett.json`, `fh15/alternativer_felles.csv`, `fh15/chiprutenett.csv`.

## 9. Free Hit nå (FH14), separat grenberegning

Import fra `.claude/worktrees/xenodochial-swartz-6de304/samarbeid/motor`, uten endring i arbeidskopien. `fh_naa/oppsett.json` er nøyaktig Claudes oppsett med FH-listen utvidet til R14–R19. `fh_naa/kjoring.log` dokumenterer faktisk importsti. FH14 starter fra samme tropp, salgspriser og bank som R13-picks; kontrollen ligger i `fh_naa/kontroll.json`.

| Plan | Horisont | R14 | Mot A horisont | Mot B horisont | Mot A R14 | Mot B R14 |
| --- | --- | --- | --- | --- | --- | --- |
| A_FH14 | 367,837 / 411,534 | 61,659 / 72,789 | 2,225 / 2,209 | 1,158 / 0,934 | 2,160 / 6,049 | 1,092 / 4,774 |

Kilder: `fh_naa/alternativer_felles.csv`, `fh_naa_sammenligning.csv`. Sammenlikningen over er den bestilte, uendrede modellpolitikken; behold-testen i punkt 7 er mer egnet for anbefalingen.

| Forskjell | Rate | codex / repo | Blanding | Paret SE blanding | Andel > 0 blanding |
| --- | --- | --- | --- | --- | --- |
| A_FH14 − A | 0.01 | 2,126 / 2,021 | 2,074 | 0,036 | 0,975 |
| A_FH14 − A | 0.02 | 1,996 / 1,755 | 1,875 | 0,051 | 0,955 |
| A_FH14 − B | 0.01 | 1,098 / 0,879 | 0,988 | 0,026 | 0,980 |
| A_FH14 − B | 0.02 | 1,024 / 0,824 | 0,924 | 0,039 | 0,940 |

Kilde: `fh_naa_skadepar.csv`, beregnet fra `fh_naa/skadetrekk.csv`.

Skadetestene har 200 parede verdener ved hver av ratene 1 og 2 prosent, frø 7089878. Nye fravær begynner i R15: de rammer ikke selve FH14-laget. Dette er en stressantakelse, ikke en estimert skadeprognose. Kampflaks og modellfeil er ikke med; paret SE må ikke tolkes som total prognoseusikkerhet.

**Samsvar med main:** `samsvar.json` viser fullført kontroll uten tallavvik. Alle eksisterende plannøkler er identiske; ekstra metadata og FH14-rader er forventet. De felles spillerpoengene, minuttene, lagstyrken, søket, chiprutene, kapteinsradene, FT-følsomheten og skaderadene sammenliknes i `main_mot_fh14_filer.csv`. Kjøretid og grenens ekstra FH-/behold-metadata er ikke identiske og skal heller ikke være det.

`bank_etter` i FH14-raden er **den permanente banken £1,5m**. Faktisk midlertidig FH-bank er **£0,0m**, regnet fra utgående salgspriser og innkommende kjøpspriser (`fh14_handling.json`). Prisendringer kan derfor gjøre akkurat denne troppen utilgjengelig; det krever ny motorberegning med riktige priser, ikke et påstått prisrobust lag.

## 10. Kaptein/vise og kalibreringsfølsomhet

Hovedmotorens `../motor/kapteiner.csv`: Haaland/Tavernier, ekstrakopi 5,974 / 7,795 (blanding 6,884). FH14 fra `fh_naa/kapteiner_fh_naa.csv`: B.Fernandes/Haaland, ekstrakopi 5,673 / 8,406 (7,039); omvendt par gir 5,973 / 7,898 (6,935). Codex foretrekker altså Haaland på FH14, repo Fernandes; blandingsforskjellen er bare 0,104.

**Følsomhetstest, ikke korrigert hovedprognose:** På låst R14-ellever legges codex MID <5 +0,48 og MID 5–7,4 +0,40 til ubetinget xP. Repo MID 7,5–9,9 får −1,16. I separat test får de ti høyeste repo-prognosene i hele R14-universet −1,22. Begge brukes også sammen som et sterkere stress; de to repo-utvalgene overlapper og er ikke uavhengige korreksjoner. Prisgrupper bruker dagens pris, slik at Rudoni på 5,0 får +0,40, ikke +0,48. Underliggende måling har seks runder, inkludert foreløpig R13 (`../../kalibrering/oversikt.md`).

Kapteinsekstrakopi = xP(kaptein) + (1 − P(spiller kaptein)) × xP(vise). xP er allerede ubetinget og multipliseres ikke med P(spiller) på nytt. Beste vise velges på nytt i hvert scenario.

| Plan | Test | Kaptein | Vise | Ekstrakopi codex / repo | Blanding |
| --- | --- | --- | --- | --- | --- |
| B | nominell | Haaland | Tavernier | 5,974 / 7,795 | 6,884 |
| B | klasse | Haaland | Tavernier | 5,996 / 7,795 | 6,895 |
| B | topp10 | Haaland | Barnes | 5,964 / 6,529 | 6,246 |
| B | klasse_og_topp10 | Haaland | Barnes | 5,986 / 6,529 | 6,257 |
| A_FH14 | nominell | B.Fernandes | Haaland | 5,673 / 8,406 | 7,039 |
| A_FH14 | klasse | B.Fernandes | Haaland | 5,673 / 8,406 | 7,039 |
| A_FH14 | topp10 | B.Fernandes | Haaland | 5,673 / 7,037 | 6,355 |
| A_FH14 | klasse_og_topp10 | B.Fernandes | Haaland | 5,673 / 7,037 | 6,355 |

Kilder: `main_kaptein_folsomhet.csv`, `fh_naa_kaptein_folsomhet.csv`; individuelle tillegg i `*_kaptein_bias.csv`, regnemåten i `etterkontroll.py`. FH14-paret står i alle fire scenarioer, men marginen er liten. Uten FH står Haaland, mens vise skifter fra Tavernier til Barnes i topp-ti-testen. Brukes nominell modell, er Tavernier vise; Barnes er et begrunnet følsomhetsvalg. Ingen bredere minuttendring eller nyhetsvurdering er gjort av Codex.

## Konkret handling og avslutning

**Anbefaling: FH14, kaptein B.Fernandes, vise Haaland.** Tallgrunnlaget og forbeholdene står i Runde 2 øverst.

**FH14-tropp fra motoren (3–4–3):** Trafford; Hill, Muharemović, Silva; Tavernier, B.Fernandes, Barnes, Gibbs-White; N.Jackson, Calvert-Lewin, Haaland. **Kaptein B.Fernandes, vise Haaland.** Benk: Leno (keeper); 1 Hall, 2 O'Shea, 3 Crooks.

Midlertidig ut: Tzolakis, Gabriel, Van Hecke, De Cuyper, Justin, Groß, Rudoni, Ødegaard, Barry og Isak. Midlertidig inn: Leno, Hill, Muharemović, Hall, O'Shea, Crooks, B.Fernandes, Gibbs-White, N.Jackson og Calvert-Lewin. Ingen permanent Ødegaard-handel. Ingen trekk med aktiv FH. FH-bank £0,0m; opprinnelig tropp og £1,5m tilbake etter runden. Kilder: `fh_naa/planer.json` → `felles.planer.A_FH14.rows[0]`, `fh14_handling.json`. Samme lag ved 1 og 2 FT; modellen beholder henholdsvis 1 eller 2 FT til R15.

**Hvis FH utsettes:** planlegg FH15, ikke FH18. Et forsiktig reservevalg er å spare, siden gevinsten av beste tillatte ordinære kjøp er under ett poeng per sett mot A. Uendret ellever: Trafford; Gabriel, Justin, Silva; Tavernier, Groß, Rudoni, Barnes; Barry, Isak, Haaland. Kaptein Haaland, vise Tavernier nominelt (Barnes ved topp-ti-følsomheten). Benk Tzolakis; De Cuyper, Ødegaard, Van Hecke. Kilde: `../motor/planer.json` → A, første rad. Dette reservevalget gir avkall på modellens lille forbedring fra Van Hecke → Muharemović; det er skjønn under modellusikkerhet, ikke den nominelle maksimeringen.

Ingen prognose er fryst og ingen beslutningsfil utenfor `codex/` er endret; oppdraget var beregning og kontroll. Claude må sammenholde anbefalingen med lagnyheter/minutter og faktisk FT-antall før brukerens handling. Alle ti kontrollpunkter er behandlet; alle motorkjøringer er fullført.

## Runde 2 — innvendingene fra Claude

### 1. Grenkode, starttropp og salgspriser

Ingen påvist R14-feil i grenens tall. `samsvar.json` er nå ferdigstilt: ingen planavvik, ingen CSV-avvik og ingen endrede beskyttede kildefiler; også de ferdige skaderadene er kontrollert. `fh_naa/kontroll.json` bekrefter starttroppkontroll mot R13-picks.

**Kontrollen dekker ikke alt:** `kontroller_starttropp` sammenligner spiller-ID-er og bank med forrige frist, men validerer ikke historiske kjøps-/salgspriser eller en eventuell ut-og-inn-handel som ender med samme tropp og bank. Jeg kontrollerte derfor eksporterte salgspriser særskilt: samme 15 spillere, £1,5m i begge bankkilder, ingen R14-bytter i den frosne bytteloggen, £98,5m samlet salgsverdi, ingen avvik mot salgsprisformelen eller siste registrerte kjøpspris der en slik handel finnes. Kilde: `runde2_startkontroll.json`, med de fem inputfilene listet der. Dette er kontroll av frosne data, ikke bekreftelse av eventuelle senere brukerhandlinger.

### 2. Prisøkning: bank 1,4 og 1,1

Begge nye grenmotorkjøringer er **OK**, uten skadesimulering. Det er bare disse nye budsjettscenarioene som er kjørt; ferdige hovedkjøringer er gjenbrukt. Oppsett: `pris_bank14/oppsett.json`, `pris_bank11/oppsett.json`; resultater: hver mappes `alternativer_felles.csv`, `planer.json`, `kontroll.json`. Samlet handling og differanser: `runde2_prissammenligning.json`. Begge er etterkontrollert med `etterkontroll.py`, uten ulovlige kjøp eller benkespillere under p_start 0,5.

Den bestilte bankendringen ble først avvist fordi den ikke samsvarte med bank 1,5 i `picks_gw13.json` (loggene `pris_bank14_avvist.log`, `pris_bank11_avvist.log`). Løsningen var **syntetiske kopier** av ukedata under hver variant: bare kopiens `entry_history.bank` er endret til å samsvare med testbanken. `kjor_variant.py` kan nå sende denne alternative ukemappen til uendret `kjor.kjor`; frosne repo-poeng og minuttoverstyringer brukes fortsatt fra originalmappen. Ingen motor- eller originaldatafil er endret. Dette er dokumentert i hver variants `testgrunnlag.json`.

| Scenario | FH-budsjett | Endring fra A_FH14 | R14 codex / repo | Tap mot A_FH14 |
| --- | --- | --- | --- | --- |
| Bank 1,5, basis | 100,0 | Ingen | 61,659 / 72,789 | 0,000 / 0,000 |
| Bank 1,4, én stiger 0,1 | 99,9 | Leno → Walton | 61,612 / 72,721 | 0,047 / 0,068 |
| Bank 1,1, alle fire stiger 0,1 | 99,6 | Leno, Hall, Crooks → Tzolakis, O'Nien, Rudoni | 61,527 / 72,528 | 0,132 / 0,261 |

**Standardkjøringenes FH14-ellever i begge testene (3–4–3):** Trafford; Hill, Muharemović, Silva; Tavernier, B.Fernandes, Barnes, Gibbs-White; N.Jackson, Calvert-Lewin, Haaland. **Kaptein B.Fernandes, vise Haaland.**

- **Bank 1,4:** benk Walton (keeper); Hall, O'Shea, Crooks i rekkefølge.
- **Bank 1,1:** benk Tzolakis (keeper); Rudoni, O'Nien, O'Shea i rekkefølge.

Midlertidig bank er 0,0 i begge standardkjøringene. Alle fire prisutsatte spillere beholdes i deres ellever; for disse lagene tilsvarer bankkuttene derfor nøyaktig henholdsvis én og fire prisøkninger på 0,1. Motoren har likevel optimalisert med et generelt budsjettkutt og uendrede enkeltpriser, slik oppdraget ba om. Dette er ikke fire separate søk med én bestemt spiller repriset; lag som utelater den prisstigende spilleren kan få andre relative kostnader i et slikt søk. «Beste» betyr her beste funnet ved det bestilte bankkuttet, ikke bevist optimum ved enhver prisutvikling.

**Endelig reserveliste etter den utvidede motortesten i punkt 5:** Standardkjøringens avgrensede FH-søk overså litt bedre, billigere lag. Alle poeng under er vurdert med grenmotorens fulle lagvalg, med samme R14-prognoser. Disse er de beste funne R14-lagene innen hvert av de bestilte budsjettene blant både standardkjøringene og den utvidede kandidatmengden; globalt optimum er ikke bevist.

| Testbank | Beste funne endring mot A_FH14 | Lagkostnad / ledig bank | R14 codex / repo | Tap mot A_FH14 |
| --- | --- | --- | --- | --- |
| 1,4 | Muharemović, Crooks → Justin, Rudoni | 99,8 / 0,1 | **61,643 / 72,778** | 0,016 / 0,012 |
| 1,1 | Hall, Crooks → Thomas, Rudoni | 99,5 / 0,1 | **61,615 / 72,580** | 0,044 / 0,209 |

- **Bank 1,4 — ellever:** Trafford; Hill, Justin, Silva; Tavernier, B.Fernandes, Barnes, Gibbs-White; N.Jackson, Calvert-Lewin, Haaland. **Benk:** Leno; Hall, Rudoni, O'Shea.
- **Bank 1,1 — ellever:** Trafford; Hill, Muharemović, Silva; Tavernier, B.Fernandes, Barnes, Gibbs-White; N.Jackson, Calvert-Lewin, Haaland. **Benk:** Leno; Rudoni, Thomas, O'Shea.

Begge har **B.Fernandes kaptein, Haaland vise**. Kilder: `benk_motor_resultat.json` → `beste_prisreserver`, `runde2_beste_prisreserver.json`, `test_benk_motor.py`. R14-forbedringen mot standardkjøringen er 0,031 / 0,057 ved bank 1,4 og 0,088 / 0,052 ved bank 1,1. Dette er en konkret demonstrasjon av begrenset søksdekning, selv om standardmotoren har status OK. Bank 1,4-reserven utelater Muharemović; hvis nettopp han er den eneste som stiger, blir et generelt bankkutt konservativt for dette laget. Korrekt individuell reprising kan da åpne for flere lag enn den bestilte testen.

**Kun R14 brukes til pristolkningen.** Den syntetiske bankreduksjonen følger også laget i senere runder, mens en reell FH-prisøkning ikke reduserer den gjenopprettede banken på samme måte. Variantenes horisonttall er derfor ikke en ren måling av prisøkningen. For R14 er tapene små; det opprinnelige nullbudsjettet er ikke i seg selv et sterkt argument mot FH14 eller for å hasteaktivere før prisjusteringen.

### 3. Kaptein: enig, men nesten dødt løp

Jeg er **enig i B.Fernandes med Haaland som vise** under avtalt 50/50-vekt. Kapteinsekstrakopien er 5,673 / 8,406 for Fernandes/Haaland mot 5,973 / 7,898 for Haaland/Fernandes. Forskjellen er −0,300 / +0,508, altså **+0,104 i blandingen**. Dette er kapteinsbidrag inkludert vise, ikke spillernes vanlige xP. Se punkt 3 og 10 for skillet.

Claudes utsagn om at topp-ti-justeringen rammer begge likt trenger en presisering: begge spillernes rå repo-xP får −1,22, men sannsynligheten for at visekapteinen overtar er forskjellig. Fernandes-parets repoekstrakopi blir 7,037 og Haaland-parets 6,610. Blandingsmarginen faller til **+0,063**, men valget snur ikke. Prisklassejusteringen alene endrer heller ikke FH14-valget.

Vippepunktet er codexvekt 62,9 % nominelt, 58,7 % med topp-ti-stress; over dette blir Haaland best av paret. Det illustrerer svak robusthet, men gir ingen selvstendig grunn til å endre den avtalte vekten. Jeg innfører ikke den svake enkeltspillerkorreksjonen −3,03 omtalt i kritikken. Kilder: `fh_naa_kaptein_folsomhet.csv`, `runde2_kaptein.json`; følsomhetstestene er ikke en ny hovedprognose.

### 4. Gratisbytte etter FH: retning og søkestøy

Et ekstra gratisbytte kan **ikke redusere beste oppnåelige poengsum**, fordi den gamle handlingsbanen fortsatt er tilgjengelig. Det kan gi null gevinst; «bedre» er derfor for sterkt som en ubetinget, streng påstand. Dersom også alternativene med FH senere får +1, er en økt *relativ* fordel for FH14 heller ikke bevist.

Motorens eksisterende FT-følsomhet gir faktisk lavere funnet FH14-total: 367,837 / 411,534 med 1 FT mot 367,354 / 410,767 med 2 FT, en endring på −0,483 / −0,767 (`fh_naa/alternativer_felles.csv`, `fh_naa/ft_folsomhet.csv`). Med Ødegaard beholdt er endringen −0,347 / −1,358 (punkt 7). Dette viser en begrensning ved den heuristiske fremtidspolitikken; det er ikke negativ verdi av et gratisbytte. Ingen ny kjøring var nødvendig for å avdekke dette. Jeg tillegger ikke FH14 noen udokumentert bonus for +1, og regelspørsmålet er fortsatt en antakelse i denne kontrollen.

### 5. Benk: motorprøve

`test_benk_motor.py` bruker **grenmotorens uendrede `lag.select(..., exhaustive=True)`** med eksporterte R14-spillerpoeng. Skriptet foreslår bare tropper og summerer motorens eksporterte vekter; det har ingen egen poeng-, kapteins- eller autobyttemodell. 4 496 lovlige tropper ble vurdert med ett/to spillerbytter, minst én opprinnelig benkespiller ut. Per posisjon/plass ble de tolv høyeste blend-kandidatene og fem billigste tatt med, med lovlig budsjett/klubbgrense og p_start ≥ 0,5 for nye spillere. Dette er bredere lokal testing, ikke global optimering. Den opprinnelige FH14-raden gjenfinnes innen 0,000002 poeng og budsjettet gjenregnes til 100,0. Kilder: `benk_motor_resultat.json`, `benk_motor.log`, `test_benk_motor.py`.

| Lag | Kostnad | R14 codex / repo | Benkens brutto-xP | Faktisk forventet benkbidrag |
| --- | --- | --- | --- | --- |
| A_FH14 | 100,0 | 61,659 / 72,789 | 10,897 / 12,524 | 2,628 / 2,993 |
| Muharemović, Crooks → Justin, Rudoni | 99,8 | 61,643 / 72,778 | 13,876 / 15,608 | 3,054 / 3,462 |
| Hall, Crooks → Affengruber, Rudoni | 100,0 | 61,626 / 72,716 | 12,878 / 14,651 | 2,595 / 2,920 |

**Ingen testet tropp slår A_FH14 i blandingen**, men første alternativ taper bare 0,014 blandingspoeng og sparer 0,2 i budsjett. Det er derfor for sterkt å hevde at en sterkere benk er klart feil. I dette alternativet starter Justin for Muharemović; benken blir Leno, Hall, Rudoni, O'Shea. Alternativet til nøyaktig samme pris beholder hele elleveren og har benk Leno, Rudoni, Affengruber, O'Shea. Det gir høyere benkbrutto, men lavere forventet benkbidrag enn basis på grunn av rekkefølge/formasjon/autobytter. Brutto-xP alene er et dårlig mål på benkverdi.

Hall er heller ikke en svak reserve: 4,182 / 4,793 xP og vekt 0,487. Leno, O'Shea og Crooks har vekter 0,055, 0,149 og 0,033. Alle fire passerer p_start-kravet; Crooks ligger lavest med 0,5207. Kilder: `fh_naa/spillerpoeng.csv`, `fh_naa/planer.json`, `fh_naa_benk.csv`. Elleveren er fornuftig prioritert i nominell modell, men pris og konkrete startnyheter kan lett gjøre den nesten likeverdige, sterkere benken mer attraktiv.

Skadesimuleringene starter nye fravær i R15 og tester derfor **ikke** ny skade i selve FH14-elleveren. De kan ikke alene brukes som begrunnelse for billig FH-benk. R14-benkverdien ovenfor inkluderer motorens ordinære sannsynlighet for fravær og autobytter.

### Fullstendighet og beslutning

Alle ti kontrollpunkter fra `oppdrag-1.md` og alle fem innvendinger fra `../claude/kritikk.md` er besvart. De to bestilte bankkjøringene er OK; bedre prisreserver er deretter funnet og vurdert med uendret motor. Hovedanbefalingen er FH14 med B.Fernandes/Haaland, og basiselleveren i «Konkret handling» ved opprinnelige priser. Bruk reservelisten over ved de testede budsjettkuttene.

Ingen påkrevd beregning gjenstår. Uavklart er faktisk FT-antall, regelen om ukens ekstra FT, nyheter etter datafrys og eksakte fremtidige individuelle priser; disse er eksplisitte antakelser, ikke bekreftede fakta. Et globalt beste lag eller optimal sesongplan er ikke bevist. Ingen kjøp, chipaktivering, commit eller endring utenfor `codex/` er utført i runde 2. `samsvar.json` viser at de beskyttede motorkildene er uendret.
