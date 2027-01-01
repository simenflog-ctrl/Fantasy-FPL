# Ukentlig rutine: Claude + Codex styrer FPL-laget

Simen starter med én setning, for eksempel **«Start FPL-analyse for runde 9»**. Claude gjør resten, uten å stille
spørsmål underveis, og leverer ett samlet svar på norsk. Simen gjør bare byttene i FPL-appen selv.

Første gjennomføring: `gw08/` (22. okt 2026). Bruk den som mal. Les `gw08/beslutning.md` og forrige ukes `beslutning.md` først.
Fra R13 regnes uken med ukemotoren `samarbeid/motor/` (bruksanvisning i `README.md` der; kontrollert av Codex 23. nov,
`samarbeid/modell/codex/motorkontroll.md`). Mal for `motor/oppsett.json` er forrige ukes (første gang `gw11/motor/oppsett.json`;
R12 ble regnet med Codex' egne skript).

## Faste rammer

- Mål: høyest forventet totalpoengsum resten av sesongen. Lag 7089878, «lifegivesyoulammens».
- **Aldri** gjør bytter, aktiver chips eller endre laget på FPL-kontoen. Ingen passord, innloggingskapsler eller betalt API-bruk.
- Claude er hovedagent og tar sluttbeslutningen. Codex gjør reelle beregninger via pluginen; svarene simuleres aldri.
- Ingen endrer `samarbeid/motor/` under en ukeanalyse: motoren rettes ikke midt i en runde. Feil i motoren noteres i `oppgaver.md`
  og rettes etter fristen i en egen økt på egen gren, der `samarbeid/motor/tester` skal bestå.
- **Reserveløsning:** Kan motoren ikke kjøres, stopper den med en feil som ikke kan rettes raskt, eller melder `motor/kontroll.json`
  avvik, regner Codex uken med sine egne skript fra forrige uke slik som før (siste versjon: `gw12/codex/modell.py` og
  `modell_r2.py`). Det noteres i `oppgaver.md`. En feil i Claudes eget oppsett eller overstyringsfil er ikke en motorfeil:
  den rettes, og motoren kjøres på nytt.
- Skill alltid mellom verifiserte data, opplysninger fra Simen, modellresultater og antakelser.
- Hver uke er en ny mappe `samarbeid/gwNN/` med samme struktur som `gw11/` (med `motor/`).
- Filansvar: Claude skriver i `claude/`, `motor/oppsett.json`, `grunnlag.md`, `oppgaver.md`, `beslutning.md`, `prognose/` og
  `samarbeid/kalibrering/`. Codex skriver bare i `codex/`. Motoren skriver resten av `motor/`.
  Ingen endrer `src/`, `config/`, `tests/` eller `data/` i repoets rot. `gwNN/data/` fryses etter henting.

## Steg 0: Klargjøring

1. Node for Codex: `export PATH="$HOME/.nvm/versions/node/v24.22.1/bin:$PATH"` i hver Bash-kommando som kaller Codex
   (`~/.zprofile` har den også, men appens skall leser den ikke alltid).
2. Sjekk Codex: `node ~/.claude/plugins/cache/openai-codex/codex/<versjon>/scripts/codex-companion.mjs setup --json`.
   Codex bruker modellen i `~/.codex/config.toml` (ingen `--model`). `setup` fanger ikke en modell som ikke støttes (23. nov ga
   `gpt-6-astra` en periode «model is not supported when using Codex with a ChatGPT account»). Feiler første Codex-kall fordi
   modellen ikke støttes, byttes ikke modell på egen hånd: det sies fra til Simen øverst i svaret og noteres i `oppgaver.md`.
3. Hent GitHub-botens dataoppdateringer: `git fetch origin && git merge origin/main`.
   - Konflikter i `data/` → ta botens versjon (`git checkout --theirs`), den er nyest.
   - Konflikter i `src/` → undersøk begge sider med `git log` før du velger (se mergen 22. okt: opplastingen hadde eldre kode).
4. Kontroller at `main` er ren før du starter. Ukommitterte endringer som bare ligger i `kampprognose/` (fra et avbrutt
   steg 7) stopper ikke arbeidet: commit dem med `git add kampprognose && git commit -m "kampprognose: rest"`.

## Steg 1–2 gjøres av agenten `fpl-datagrunnlag`

For å holde økten kort delegerer Claude steg 1 og 2 til agenten i `.claude/agents/fpl-datagrunnlag.md`. Gi den runde N,
ukens og forrige ukes mappe, og alt Simen har sagt om bytter eller lagstatus. Agenten følger stegene under og svarer med et kort sammendrag.
Før steg 3 leser Claude **hele** `grunnlag.md` og `claude/evaluering-forrige.md` selv (rådataene trenger ikke leses).
Melder agenten avvik eller feil, undersøker Claude dem før arbeidet går videre. Faller agenten ut, gjør Claude stegene selv.

## Steg 1: Datagrunnlag (Claude)

Hent fra `https://fantasy.premierleague.com/api/` til `gwNN/data/`: `bootstrap-static/`, `fixtures/`, `entry/7089878/`,
`entry/7089878/history/`, `entry/7089878/transfers/`, `entry/7089878/event/<forrige>/picks/`, og `element-summary/<id>/`
for alle med ≥ 300 minutter (≈ 220 filer, Codex trenger `history_past` til kalibrering). Skriv `data/fetched_at.txt`.

Verifiser og skriv `grunnlag.md`:
- Sesong, neste runde og frist (UTC og norsk tid), prisjusteringstider (`game_config.settings.price_change_deadlines`).
- Bank, tropp, brukte chips, gratisbytter (beregn fra `entry_history`: +1 per runde, maks 5, minus brukte; en runde med Wildcard
  eller Free Hit gir ikke +1, gratisbyttene står uendret til neste runde: sjekket empirisk 8. des, `gw15/claude/gratisbytter_etter_chip.py`).
- **Salgspriser**: kjøpspris fra R1-pris i `element-summary` eller `transfers.json`; salg = kjøp + halvparten av økningen rundet ned.
- Skader og flagg i egen tropp; blanke og doble runder i `fixtures.json`.
- Poengregler fra `game_config.scoring` (keepermål = 10 i 2026/27; `config/scoring.yaml` sier feilaktig 6).
- Offentlige data viser laget ved forrige frist. Bytter Simen har gjort etter det, syns ikke.

## Steg 2: Evaluer forrige ukes prognose (Claude)

1. `cd samarbeid/gwFORRIGE && shasum -a 256 -c prognose/SHA256SUMS`. Hvis noe feiler: si det, ikke reparer.
2. Hent faktiske poeng (`event/<runde>/live/`) og regn ut hva anbefalt plan og referansen uten bytter faktisk ga.
3. Skriv `gwNN/claude/evaluering-forrige.md`: anbefalt mot referanse, mot begge poengsettene, og hva Simen faktisk gjorde.
   Ett utfall beviser lite; før en løpende tabell over ukene.
4. **Prognoseevaluering** (endrer ikke modellen, bare måler den). Legg til forrige runde i `samarbeid/kalibrering/logg.csv`:
   én rad per spiller med forventet poeng ≥ 1 i ett av poengsettene, med kolonnene `runde, id, navn, posisjon, pris, minutter,
   xp_codex, xp_repo, faktisk, i_tropp, kaptein`. Forventet poeng hentes fra den frosne spillerfilen som står i forrige ukes
   `prognose/SHA256SUMS` (fra gw13: `motor/spillerpoeng.csv`; før det Codex' spillerfil, f.eks. `codex/spillerpoeng.csv`), aldri fra en fil som er
   laget eller endret etter fristen.
   Faktisk fra `event/<runde>/live/`, pris fra forrige ukes `data/bootstrap.json`. Ta med spillere med 0 minutter
   (prognosen skal også fange minuttrisiko). Skriptet er `samarbeid/kalibrering/oppdater.py`: lag det første gang, gjenbruk det etterpå,
   og la det nekte å legge inn en runde som allerede finnes.
   Oppdater `samarbeid/kalibrering/oversikt.md` med skjevhet (snitt av faktisk − forventet) og standardfeil per poengsett, fordelt på
   posisjon × prisklasse (< 5,0 / 5,0–7,4 / 7,5–9,9 / ≥ 10,0) og for de ti med høyest forventet poeng hver runde (kapteinskandidatene).
   En skjevhet regnes som tydelig først når den er over 2 standardfeil, har samme fortegn i minst fire runder og bygger på minst
   fire runder. Svakere mønstre noteres, men brukes ikke.

## Codex-oppdrag: hold forbruket nede (fra R15)

Codex bruker ChatGPT Plus uten kreditter. I R13 og R14 brukte hvert oppdrag 2,1–2,6 millioner input-tokens og nådde bruksgrensen,
og neste oppdrag måtte vente til grensen ble nullstilt (ca. 5 timer). Hele samtalen sendes på nytt ved hvert av Codex' ca. 30
verktøykall, så det Codex leser tidlig, betales i hvert kall etterpå. Det meste var lesing: ca. 220 000 tegn per oppdrag, særlig
motorkoden (uendret siden 27. nov) og forrige ukes `beslutning.md` og `codex/kontroll.md` (34 000 tegn i gw13).
Mål: under 1 million input-tokens per oppdrag, slik at to oppdrag får plass innenfor samme grense. Simen godkjente reglene 4. des.
Første prøve (R14, oppdrag 2): 1,85 millioner i 30 kall, ferdig uten å nå grensen. Mye gikk fortsatt til leting etter `AGENTS.md`,
mappelister og kode som måtte leses da et oppsett ble avvist.

Claude skriver hvert oppdrag (1, 2 og 3) slik:
- **Selvstendig.** `<facts>` har det Codex trenger: tropp med ID og salgspris, bank, gratisbytter, chips, frist, de viktigste
  antakelsene og forslagene (ID), beslutningsregelen, Ødegaard-regelen og andre faste regler, og de tydelige skjevhetene.
  Oppdraget ber ikke Codex lese `RUTINE.md`, `grunnlag.md` eller forrige ukes filer; trengs noen linjer derfra, siteres de.
  Ukens korte filer fra Claude (`claude/forutsetninger.md`, `claude/forslag.md`, `claude/kritikk.md`) kan Codex lese hele.
- **`<budget>`-blokk** med reglene Codex selv skal følge:
  - Ikke les motorkoden (`samarbeid/motor/*.py`): den er uendret siden commit `<hash>` (oppgi `git log -1 --format=%h -- samarbeid/motor`)
    og er kontrollert (Wildcard og Triple Captain fra 1. jan 2027 er foreløpig bare kontrollert av Claude; si det i oppdraget til Codex
    har gjort `samarbeid/modell/codex/oppdrag-wc-tc.md`). Utdatafilene er beskrevet i `sed -n '/^## Utdata/,/^## Slik leses/p' samarbeid/motor/README.md`. Les kode bare når en kjøring feiler
    eller et tall ikke stemmer, og da bare den aktuelle funksjonen (`rg -n` og `sed -n`, høyst ca. 80 linjer).
  - Ikke `cat` hele CSV-, JSON- eller MD-filer over ca. 60 linjer. Bruk `head -1` for kolonnene og et lite Python-utdrag som skriver
    bare radene og kolonnene som trengs (for eksempel de ti beste, sortert). Hvert kall bør gi under ca. 8 000 tegn.
  - Kjøringer skriver til en loggfil; vis bare `tail -n 5`. Samle kommandoer i ett kall, og vent på lange kjøringer med få, lange kall.
  - Det finnes ingen `AGENTS.md`; ikke let etter den. Ikke list hele mapper (`rg --files`, `ls -R`): oppdraget sier hvilke filer
    som finnes.
  - Skriv `codex/kontroll.md` tidlig og oppdater den underveis.
- **Egne kjøringer** gis som ferdig kall, så Codex ikke trenger koden for å finne det:
  ```bash
  export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1
  python - > samarbeid/gwNN/codex/<navn>.log 2>&1 <<'PY'
  import sys, json, copy; sys.path.insert(0, 'samarbeid/motor'); import kjor
  o = copy.deepcopy(json.load(open('samarbeid/gwNN/motor/oppsett.json')))  # endre o her
  kjor.kjor('samarbeid/gwNN', ut='samarbeid/gwNN/codex/<navn>', oppsett=o)
  PY
  tail -n 5 samarbeid/gwNN/codex/<navn>.log
  ```
- **Ny tråd for hvert oppdrag** (`task --fresh`). `--resume-last` sender hele forrige runde på nytt i hvert kall (ca. 100 000 tokens
  i R14). Oppdrag 2 og 3 sier hvilke deler av `codex/kontroll.md` Codex skal lese først, og gjentar punktene som gjenstår.
- **Mål forbruket** etter hvert oppdrag, og før input-tokens og antall verktøykall i loggen i `oppgaver.md`:
  ```bash
  f=$(ls -t ~/.codex/sessions/*/*/*/rollout-*.jsonl | head -1); grep -o '"total_token_usage":{"input_tokens":[0-9]*' "$f" | tail -1; grep -cE '"type":"(custom_tool_call|function_call)"' "$f"
  ```
  Over 1,5 millioner: se hvilke kall som ga mest utdata i samme fil, og stram inn neste ukes oppdrag.

## Steg 3: Antakelser, oppsett og motorkjøring

**Claude først** (motoren trenger Claudes antakelser):
1. `claude/forutsetninger.md` (skader, roller, minutter, kampprogram, kildebelagt), og de samme antakelsene i
   `claude/minutter_overstyring.csv` (format og regler i `samarbeid/motor/README.md`; `kilde` på hver rad).
2. `claude/forslag.md` (eget forslag med enkel kontrollregning), ferdig **før** motorens tall leses. Notér klokkeslett.
3. `motor/oppsett.json`: `runde`, `gratisbytter`, `bank` (oppgis hvis Simen har byttet etter forrige frist), `chips` (lovlige runder
   innenfor horisonten, også inneværende runde når Free Hit er tilgjengelig: da regner motoren Free Hit nå som eget alternativ
   `A_FH<runde>`, se «Free Hit nå» i motorens README; har Simen alt byttet i runden, tas runden ut av FH), `fh_start` (en senere
   runde), Claudes forslag som `alternativer` (spiller-ID), `ft_folsomhet` med
   FT−1 og FT+1 (innenfor 1–5), og `skadesim`.
   **Fra R20 også `WC` og `TC` i `chips`** (Wildcard og Triple Captain, én av hver i R20–R38), med alle runder i horisonten så lenge
   chipen er ubrukt og `[]` når den er brukt. For R20:
   ```json
   "chips": {"BB": [20, 21, 22, 23, 24, 25, 26, 27, 28, 29], "FH": [20, 21, 22, 23, 24, 25, 26, 27, 28, 29],
             "WC": [20, 21, 22, 23, 24, 25, 26, 27, 28, 29], "TC": [20, 21, 22, 23, 24, 25, 26, 27, 28, 29]},
   "fh_start": 25
   ```
   Motoren regner da Wildcard nå som eget alternativ `A_WC<runde>` og velger datoer for alle fire chipsene, høyst én per runde.
   Inneværende runde tas ut av `WC` og `FH` hvis Simen alt har byttet i runden. En egen Wildcard-tropp prøves som eget alternativ med
   `"chips": {"WC": <runde>}`. Se «Wildcard og Triple Captain» i motorens README.
4. Frys repoets poengfiler én gang: `python samarbeid/motor/kjor.py samarbeid/gwNN --frys`
   (Anaconda: `export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1`).

**Codex (i bakgrunnen):** skriv `codex/oppdrag-1.md` etter reglene i «Codex-oppdrag» over (XML-blokker: `<task>`, `<facts>`,
`<budget>`, `<required_checks>`, `<action_safety>`, `<deliverables>`, `<completeness_contract>`) og kjør:

```bash
node <companion> task --fresh --write --prompt-file samarbeid/gwNN/codex/oppdrag-1.md
```

med `run_in_background: true`. Ny uke = ny tråd. Codex kjører motoren (`python samarbeid/motor/kjor.py samarbeid/gwNN`,
ca. 15 min med skadesimulering; med alle fire chipsene ca. 3,5 min pluss 70 s per alternativ) og kontrollerer resultatet i `codex/kontroll.md`: status og avvik i `motor/kontroll.json`,
gjenregning av minst én plan fra `motor/planer.json` og `motor/spillerpoeng.csv`, toppspillernes nivå, kjøpsuniverset, og om søket
har oversett åpenbare kandidater. Codex vurderer minst spare, 1 FT, 2+ FT, trekk, BB og FH før R19 (WC og TC fra R20), og tester
egne alternativer med motoren (`kjor.kjor(uke, ut='samarbeid/gwNN/codex/<navn>', oppsett=...)` fra Python), ikke med egne
modellskript. Stopper Codex på bruksgrensen før motoren er kjørt, kjører Claude den (samme kode, samme tall) og noterer det i
`oppgaver.md`.

## Steg 4: Kritikk og revisjon (maks tre runder)

- Claude kontrollerer motorens tall og Codex' kontroll i `claude/kritikk.md`, og sender `codex/oppdrag-2.md` med
  `task --fresh --write --prompt-file samarbeid/gwNN/codex/oppdrag-2.md` (ny tråd, se «Codex-oppdrag»). Oppdraget sier hvilke deler
  av `codex/kontroll.md` Codex skal lese først, og gjentar punktene som gjenstår.
- Codex kritiserer Claudes forslag og tester innvendingene med motoren: endret oppsett eller egen overstyringsfil i `codex/`,
  aldri endret motorkode. Uenighet avgjøres med beregninger, ikke enighet.
- Alternativer sammenlignes i `motor/alternativer_felles.csv` (samme chiprunder for alle), ikke i `alternativer.csv`.
- Chipene sammenlignes i `motor/chipvalg.csv` (fra R20): hver chip nå, i hver senere runde og «ikke brukt» i horisonten, med samme
  byttepolitikk og samme datoer for de andre chipsene. Triple Captain per runde og kaptein står i `motor/trippel_kaptein.csv`.
- `fh_start` styrer hvilke kandidater søket finner (R11). Er rutenettets beste FH-runde en annen enn `fh_start`, kjøres motoren
  på nytt med `fh_start` lik den før beslutningen. Det gjelder `FH` i `motor/kontroll.json` (beste runde planene med bytter nå
  kan bruke); Free Hit nå (`A_FH<runde>`, `FH_rutenett_beste`) krever ingen ny kjøring. Når WC eller TC står i `chips`, er det
  `felles_FH` som skal være lik `fh_start`.
- Faste kontroller som avslørte feil i gw08:
  - Toppspillernes nivå (Haaland, Fernandes) mot observert snitt og repoets `data/derived/expected_points.csv`.
  - Kjøpsuniverset: ingen status `u`/`n`/`i`/0 %, benkespillere med p_start ≥ 0,5.
  - Sammenlign wildcardtidspunkter med **samme byttepolitikk og samme chipdatoer**.
  - En konkret tropp må testes under begge poengsettene, ikke bare hver modells egen favoritt.

## Steg 5: Beslutning og prognose (Claude)

- `beslutning.md`: handling nå, inn/ut, trekk, bank, ellever, kaptein, visekaptein, benk, plan for neste åtte runder (foreløpig merket),
  hvorfor fremfor å spare og fremfor beste WC-alternativ, forventet gevinst med periode, usikkerheter, hva som bør sjekkes før fristen,
  uenighet og hva kritikken endret.
- **Beslutningsregel** (fra 27. nov; Simen valgte ikke en av de to andre variantene, så forslaget fra R11-lærdommen gjelder til
  han bestemmer noe annet): førstevalget X er planen med høyest blanding (`vekt_codex`)
  i `motor/alternativer_felles.csv`, med den parede skadetesten når den finnes. R er den beste planen som ikke er dårligere enn rull i
  noe poengsett (rull oppfyller kravet selv). Velg R i stedet for X bare når poengsettene er uenige om fortegnet på X − R **og**
  blandingsfordelen er mindre enn søkestøyen S: det største fallet i totalen til X eller R, i ett av poengsettene, når antall
  gratisbytter øker med én (FT−1 og FT+1 i `motor/ft_folsomhet.csv`, FT i `motor/alternativer_felles.csv`), men minst 1,0.
  Forventningstapet oppgis da i `beslutning.md`.
  Bakgrunn: R11-lærdommen i `samarbeid/modell/STATUS.md`.
- **Chip nå eller spare den (fra R20):** motoren gir ingen verdi til en chip som er spart når horisonten slutter, så regelen over kan
  ikke alene avgjøre å bruke en chip nå. `gevinst_*` i `motor/chipvalg.csv` er det chipen må være verdt etter horisonten for at sparing
  skal lønne seg. Claude vurderer det uttrykkelig mot rundene fram til R38 (doble og blanke runder når de er annonsert) og skriver
  skjønnet i `beslutning.md`, for hver chip som er aktuell nå.
- Tydelige skjevheter fra `samarbeid/kalibrering/oversikt.md` kan brukes som uttalt antakelse (særlig ved kapteinsvalg),
  og står da i `beslutning.md` med størrelse og antall runder. Modellen endres ikke av dette; en modellendring går via
  forhåndsregistrering i `samarbeid/modell/`.
- Kopier forrige ukes `claude/frys_prognose.py` (første uke med motoren: ta den fra `gw11/`, som fryser `motor/spillerpoeng.csv`;
  den i `gw12/` fryser bare Codex' fil), oppdater planene og runde-tallene, og kjør. Den nekter å
  overskrive en frosset prognose. Spillerfilen `motor/spillerpoeng.csv` (forventet poeng for alle spillere i begge poengsett) skal stå
  i `SHA256SUMS`, siden prognoseevalueringen bygger på den.
- Oppdater `oppgaver.md` (status og logg med UTC-tider fra filenes endringstid).

## Steg 6: Lagre

```bash
git add samarbeid/gwNN samarbeid/kalibrering && git commit -m "samarbeid: Claude + Codex, beslutning runde NN" && git push origin main
```

Rå `element-summary` committes ikke (`.gitignore`). Push virker uten Simen etter engangsoppsettet med token i nøkkelringen.
Hvis push likevel ber om innlogging: commit lokalt, si fra i svaret, og ikke be om token.

## Steg 7: Kampprognose (frittstående, alltid til slutt)

Kjøres først når steg 6 er ferdig, så den aldri kan påvirke FPL-beslutningen. Den bruker ikke Codex, endrer ingen
FPL-filer (skriver bare i `kampprognose/`, leser `data/`) og brukes ikke i FPL-beslutningen. Bruksanvisning: `kampprognose/README.md`.

```bash
python kampprognose/kamp.py uke
git add kampprognose && git commit -m "kampprognose: runde NN" && git push origin main
```

`uke` evaluerer alle spilte runder og lager prognose for runde N med odds fra Norsk Tipping. Den feiler aldri hardt:
problemer står som `ADVARSEL` i linjen `KAMPPROGNOSE: …`. Ved advarsel eller feil: ta linjen med i svaret og gå videre.
Ikke feilsøk i ukeanalysen; det rettes i en egen økt.

## Svaret til Simen

Ett samlet svar på norsk: anbefalt handling (inkludert wildcard), nøyaktige bytter, poengkostnad og bank, ellever, kaptein,
visekaptein, benk, åttesrundersplan, begrunnelse mot alternativene, forventet gevinst og usikkerheter, når byttet bør gjøres
(før prisjustering eller etter bestemte lagnyheter), evaluering av forrige uke, én linje om prognoseevalueringen
(tydelige skjevheter, eller «ingen ennå» og antall runder), og kort hvem som gjorde hva. Helt til slutt linjen
`KAMPPROGNOSE: …` fra steg 7.

## Gjeldende sesongplan (oppdateres hver uke)

| Chip | Status | Foreløpig plan |
|---|---|---|
| Triple Captain 1 | Brukt R3 | – |
| Wildcard 1 | Brukt R9 | – |
| Bench Boost 1 | Brukt R11 (bekreftet i `entry_history`) | – |
| Free Hit 1 | Brukt R14 (bekreftet i `entry_history` og `picks_gw14.json`: `active_chip` = `freehit`) | – |
| Andre halvdel | Nytt sett WC/FH/BB/TC fra R20 (frist 5. jan 18:00 UTC), én av hver ut R38 | Ikke regnet. Motoren regner alle fire (bygget 1. jan, `samarbeid/modell/wc-tc/rapport.md`) |
