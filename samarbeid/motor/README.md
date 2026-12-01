# Ukemotoren

Ett fast, testet verktøy for den ukentlige FPL-beregningen. Erstatter engangsskriptene `gwNN/codex/modell*.py`.
Logikken er flyttet uendret fra `samarbeid/gw10/codex/modell.py` og `modell_r2.py`; plan og begrunnelse står i
`samarbeid/modell/plan-v2.md`, status i `samarbeid/modell/STATUS.md`.

Motoren regner. Den skriver ingen anbefaling: tolkning og beslutning er Claudes jobb, kontroll er Codex' jobb.

## Kjøre

```bash
export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1
python samarbeid/motor/kjor.py samarbeid/gwNN --frys         # én gang: frys repoets poengfiler i gwNN/motor/input/
python samarbeid/motor/kjor.py samarbeid/gwNN --bare-poeng   # sekunder: minutter.csv og spillerpoeng.csv
python samarbeid/motor/kjor.py samarbeid/gwNN                # alt: ca. 1 min + skadesimulering (200 verdener x 2 rater x 5 alternativer = ca. 7 min)
```

Krever `gwNN/data/` som i dag (med `element_summary/`, som ikke ligger i git) og `gwNN/motor/oppsett.json`.
Python 3.8 med numpy, numba og pulp (finnes i Anaconda). Ingen nett. Skriver bare i `gwNN/motor/`.

## Oppsett: `gwNN/motor/oppsett.json`

Mal: `tester/gw10_oppsett.json`. Feltene:

| Felt | Betydning |
|---|---|
| `runde` | Runden det tas beslutning for. Påkrevd. |
| `gratisbytter` | Gratisbytter tilgjengelig nå (1–5). Påkrevd. |
| `horisont_til` | Siste runde som regnes. Standard: 9 runder fram, men ikke forbi chipvinduet (19, senere 38). |
| `bank` | Millioner i banken. Standard: `last_deadline_bank` i `entry.json`. Oppgi den hvis Simen har byttet etter forrige frist. |
| `chips` | `{"BB": [runder], "FH": [runder]}`: runder der chipen lovlig kan brukes, alle innenfor horisonten. Tom liste = ikke tilgjengelig. FH kan stå i inneværende runde: da regnes Free Hit nå som eget alternativ (se under). |
| `fh_start` | FH-runden som antas mens byttekandidater lages. Rutenettet finner den beste etterpå. Aldri inneværende runde (kandidatene har bytter nå). Standard: første lovlige etter inneværende. |
| `maks_bytter` | Søket lager beste plan med 0, 1, …, så mange bytter (A, B, C, D3, D4). Standard 4. |
| `vekt_codex` | Vekt på `codex` i blandingen. Standard 0,5. Endres bare etter regelen i `plan-v2.md` del C. |
| `overstyringer` | Claudes minuttoverstyringer. Standard `claude/minutter_overstyring.csv` hvis filen finnes. |
| `minuttabell` | Alternativt: en hel frossen minuttabell (da brukes ikke overstyringene). |
| `alternativer` | Claudes egne forslag: `[{"navn": "...", "ut": [id, ...], "inn": [id, ...]}]`. Bruk spiller-ID; navn godtas bare når de er entydige. |
| `felles_chip` | `{"BB": runde, "FH": runde}` som alle alternativer sammenlignes på. Standard: beste fra rutenettet. FH kan ikke være inneværende runde (Free Hit nå er et eget alternativ). |
| `ft_folsomhet` | Liste over andre antall gratisbytter som skal testes, f.eks. `[1, 2, 3]`. Med Free Hit nå: ikke 0. |
| `behold` | Spiller-ID-er byttepolitikken ikke selger i senere runder så lenge de er tilgjengelige, f.eks. `[15]` for Ødegaard-regelen (`samarbeid/modell/motorpunkter-r13.md`). Søket og egne alternativer kan fortsatt selge dem nå, Free Hit-lag kan stå over dem, og i en skadeverden kan de selges når de er ute. Standard: ingen, og da er alle tall som før. |
| `skadesim` | `{"trekk": 200, "rater": [0.01, 0.02], "fro": 7089878}`. `trekk: 0` slår den av. |
| `input_mappe`, `sesong` | Bare for tester og historiske kjøringer. |

`kjor.py` stopper med en feilmelding (og `Motor` med en `AssertionError`) i stedet for å regne på ugyldige verdier:
gratisbytter og `ft_folsomhet` som ikke er heltall 0–5, vekt utenfor [0, 1], chiprunder utenfor horisonten
(de ble før filtrert bort uten melding), `fh_start` som ikke er en tilgjengelig FH-runde etter inneværende, horisont forbi
chipvinduet, WC/TC, felles FH i inneværende runde, og 0 gratisbytter (også i `ft_folsomhet`) sammen med Free Hit nå.

## Free Hit nå (inneværende runde i `chips.FH`)

Bygget 1. desember 2026. Står inneværende runde i `chips.FH`, regner motoren planen **`A_FH<runde>`** (f.eks. `A_FH14`):
et eget Free Hit-lag for runden, deretter tilbake til dagens tropp med de samme salgsverdiene, den samme banken og de samme
gratisbyttene som før runden. Laget bygges som ved Free Hit senere i horisonten, med heltallsforslagene for runden som
ekstra frø, og kjøpes fra spillere som spiller **i inneværende runde** (eget kjøpsunivers, `FH_naa.kjopsunivers` i
`kontroll.json`).

- **Inndata må beskrive starten av runden:** troppen i `salgspriser.json` og banken ved forrige frist, før eventuelle bytter i
  runden, for det er dit Free Hit-laget går tilbake. `kjor.py` kontrollerer det mot `data/picks_gw<runde-1>.json` og stopper ved
  avvik (`FH_naa.starttropp` i `kontroll.json` sier om det ble kontrollert). Er det alt byttet i runden, kan ikke Free Hit nå
  regnes riktig: ta runden ut av `chips.FH`.
- **Gratisbytter (antakelse):** de står uendret gjennom Free Hit-runden, uten +1, som motoren alltid har regnet Free Hit.
  At lagrede gratisbytter beholdes ved Free Hit, er støttet av offentlige kilder; om ukas +1 kommer i tillegg, er ikke avklart
  (`RUTINE.md` steg 1). Raden for `A_FH<runde>` med FT+1 i `ft_folsomhet.csv` er Free Hit nå regnet med +1.

- Byttene i en Free Hit-runde går tilbake etter runden, så **bare planen uten faste bytter nå kan ha Free Hit nå**. I
  `chiprutenett.csv` står inneværende runde derfor bare i radene med 0 bytter, og i `chiprutenett_egne.csv` bare for egne
  alternativer uten bytter.
- A–D4 i `alternativer.csv` regnes på den beste FH-runden alle planene kan bruke (`FH` i `kontroll.json`; regelen om ny kjøring
  med `fh_start` i `RUTINE.md` steg 4 gjelder denne). `FH_rutenett_beste` er beste FH-runde i hele rutenettet og kan være
  inneværende. `F_FH<runde>` i `alternativer.csv` er Free Hit nå.
- `A_FH<runde>` står som eget alternativ i `alternativer_felles.csv`, `ft_folsomhet.csv` og skadesimuleringen, på samme BB-runde
  som de andre. Er den felles BB-runden inneværende runde, får Free Hit nå sin egen beste BB-runde (BB og FH kan ikke brukes i
  samme runde), og er det ingen annen BB-runde, regnes den uten BB, også i rutenettene. `kontroll.json` viser runden og
  BB-runden under `FH_naa`.
- `kapteiner_fh_naa.csv`: kaptein og vise for Free Hit-laget. Hele laget (ellever, benk, kaptein) står i `planer.json`.
- I skadesimuleringen starter nye fravær i runde to, så Free Hit-laget selv rammes ikke; byttene etterpå gjør det.
- Å legge inneværende runde til i `chips.FH` endrer ikke tallene for de andre planene; det kommer bare nye rader
  (`tester/test_fh_naa.py`).

## Minuttoverstyringer: `gwNN/claude/minutter_overstyring.csv`

Motoren lager selv en grunntabell (vektede starter, egne minutter per start, API-flagg). Claude legger nyheter oppå:

```csv
id,lag,gw_fra,gw_til,faktor,p_start,forventede_min,kilde
,BHA,10,10,0.95,,,torsdag Europa/søndag liga (antakelse)
124,,10,10,0.85,,,fot-smell; diagnose ukjent
238,,10,10,0,,,ute R10 (pressekonferanse 5. nov)
301,,12,19,,0.8,70,tilbake fra skade R12 (klubbens nettside)
```

- Enten `id` eller `lag` (kortnavn). Enten `faktor` eller `p_start`/`forventede_min`. `kilde` er påkrevd.
- Hver rad kontrolleres før den brukes: hele runder med `gw_fra` ≤ `gw_til`, **helt** innenfor horisonten (en rad som bare
  delvis ligger der, stopper kjøringen; den ble før klippet uten melding), og tall ≥ 0. Gjelder et fravær lenger enn
  horisonten, settes `gw_til` til horisontens siste runde. En rad som gir minutter uten sannsynlighet for å spille
  (p_start 0 for en spiller uten innhopp), stopper kjøringen.
- Radene brukes i filrekkefølge. `faktor` ganger både startandel og minutter. Verdiene gjelder per kamp.
- Spillere med status u/n/i/s eller 0 % er ute i hele horisonten. En rad som **setter** verdier for en slik spiller,
  gjør ham tilgjengelig i de rundene (kjent returdato). Han kan fortsatt ikke kjøpes av søket.
- `minutter.csv` i utmappen viser tabellen som faktisk ble brukt, med kilde per rad.

## Utdata i `gwNN/motor/`

| Fil | Innhold |
|---|---|
| `spillerpoeng.csv` | Alle spillere × runder: `codex`, `repo_hybrid`, `blend`, `p_start`, `p_spiller`, antall kamper. **Fryses av prognoseskriptet i rutinens steg 5 (`prognose/SHA256SUMS`); motoren skriver ikke den filen selv, og skriver spillerpoengene på nytt ved hver kjøring.** |
| `minutter.csv`, `lagstyrke.csv` | Antakelsene bak poengene. `retur` = 1 der en spiller som er ute, regnes likevel (kjent returdato), så tabellen kan brukes som `minuttabell` og gi de samme poengene. |
| `alternativer.csv` | A (rull), B, C, D3, D4 = søkets beste med 0–4 bytter, hver med sin beste BB-runde. E = valgt handling med hver BB-runde. F = med hver FH-runde (F_FH for inneværende runde er Free Hit nå). G = kapteinsvalg. |
| `alternativer_felles.csv` | A–D, Free Hit nå (`A_FH<runde>`) og Claudes egne alternativer på **samme** BB- og FH-runde (Free Hit nå på inneværende). Dette er tabellen å sammenligne i. |
| `chiprutenett.csv` | Alle lovlige par av BB- og FH-runde for hvert antall bytter. |
| `chiprutenett_egne.csv` | Det samme for hvert av Claudes egne alternativer, så de også får sin egen beste chipdato. |
| `ft_folsomhet.csv` | A–D, Free Hit nå og Claudes egne alternativer regnet med hvert antall gratisbytter i `ft_folsomhet`, på de felles chipdatoene. Brukes til søkestøyen S i beslutningsregelen (`RUTINE.md` steg 5). |
| `kapteiner.csv` | De fire beste kapteinene med vise, spillerpoeng og verdien av ekstrakopien, begge poengsett. |
| `kapteiner_fh_naa.csv` | Det samme for Free Hit-laget nå (bare med Free Hit nå). |
| `byttesok.csv` | Alle kandidater søket vurderte, med poengsum. |
| `planer.json` | Hele eierbanen per alternativ: tropp, ellever, benk, kaptein og vekter per runde. |
| `skadesim.csv`, `parvise.csv`, `skadetrekk.csv` | Paret skadesimulering: nivå, paret forskjell mot A, og rådata per verden. Uten tilgjengelig Bench Boost sammenlignes totalene uten BB. `kontroll.json` sier om simuleringen ble kjørt. |
| `kontroll.json` | Status, doble/blanke runder i horisonten, inndata-hasher, største avvik ved gjenregning, valgt plan og chiprunder (`FH`, `FH_rutenett_beste`, `FH_naa`). |

Kolonner: `_runde` = første runde, `_4r` = de fire første, `_horisont` = hele horisonten. Poeng er etter trekk.

## Slik leses tallene

- To poengsett vises alltid side om side. `blend` er vektet med `vekt_codex`. Er de uenige om rekkefølgen, er forskjellen ikke avgjort.
- Forskjeller under ca. ett poeng over horisonten er innenfor søkets og modellens støy.
- «Beste» betyr beste i et avgrenset søk, ikke bevist optimum.
- Skadesimuleringen måler spredning i *forventede* poeng mellom skadeverdener. Kampflaks og modellfeil er ikke med.

## Filene

| Fil | Innhold |
|---|---|
| `uke.py` | Innlesing av ukens data til ett `Uke`-objekt. |
| `poeng.py` | Lagstyrke, roller, minuttabell, rater, `codex`, `repo_hybrid`, P(spiller). |
| `lag.py` | Eksakte autobytter, kaptein/vise, valg av ellever (numba). |
| `motor.py` | Byttesøk, byttepolitikk, Free Hit, eierbane, alternativtabeller. |
| `skadesim.py` | Parede skadeverdener. |
| `kjor.py` | Kommandolinjen. |
| `historikk.py` | Historisk måling av poengsettene (plan-v2 del C). |
| `tester/` | Akseptansetester mot runde 10 og syntetiske tester. |

## Tester

```bash
cd samarbeid/motor
python -m pytest tester -q -p no:cacheprovider              # ca. 1,5 min
python -m pytest tester -q -p no:cacheprovider --langsom    # + ca. 4 min
```

- `test_gw10.py`: motoren gjenskaper Codex' tall for runde 10 (spillerpoeng, minuttabell, `alternativer.csv`,
  `alternativer_r2.csv`, chiprutenett, kapteiner, skadeverdener). Krever `samarbeid/gw10/data/element_summary/`
  (kopier fra en mappe som har den; den ligger ikke i git). Uten den hoppes testene over.
- `test_syntetisk.py`: liten liga med dobbeltrunde og blank runde. Autobyttene sammenlignes med
  `fasit_autobytter.py`, som går gjennom alle utfall med FPL-reglene skrevet rett fram.
- `test_oppsett.py`: ugyldige oppsett og chipkombinasjoner skal stoppes (Codex' funn F1–F12).
- `test_fh_naa.py`: Free Hit nå. Etter runden skal banen være lik rull med ett gratisbytte mindre (samme tilstand, ulik
  kodegren); de andre planenes tall skal være uendret; ulovlige kombinasjoner stoppes; alle sammenligningstabellene har planen.
- `test_behold.py`: `behold` (spillere byttepolitikken ikke selger senere).

**Endrer du noe i `poeng.py`, `lag.py` eller `motor.py`, skal `test_gw10.py` fortsatt bestå.** Skal tallene endres med vilje
(en modellendring), krever det forhåndsregistrering i `samarbeid/modell/`, og fasiten byttes da til en ny frossen uke.

## Kjente begrensninger

- Wildcard og Triple Captain er ikke bygget (trengs før R20, se `plan-v2.md` og `samarbeid/modell/STATUS.md` punkt 4).
- Free Hit nå er én plan (ingen faste bytter nå, deretter motorens byttepolitikk); søket leter ikke etter bytter rundt den.
- Kjøpsuniverset filtreres på spilletiden i runden etter inneværende (som gw10), også for Free Hit-lag senere i horisonten.
  Bare Free Hit-laget nå har eget univers for inneværende runde.
- Minutter gjelder per kamp og er like for begge kampene i en dobbeltrunde.
- Horisonten stopper ved chipvinduet; ingen verdi av tropp, bank og gratisbytter etter siste runde.
- Prisendringer er ikke modellert. Søket er avgrenset (12 beste + 4 billigste per posisjon, enkeltbytter og par).
- Heltallsløseren (CBC) har 8 sekunders tidsgrense per forslag. På en mye tregere maskin kan forslagene bli andre.
