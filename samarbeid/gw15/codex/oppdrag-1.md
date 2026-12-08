<task>
Du er Codex og jobber sammen med Claude om ett virkelig Fantasy Premier League-lag (ID 7089878, sesong 2026/27). Målet er høyest
mulig forventet totalpoengsum resten av sesongen. Neste frist er **runde 15, lørdag 2026-12-12 13:30 UTC**. Claude har ansvar for
lagnyheter, skader og spilletid; du har ansvar for beregningene og kontrollen. Dette er en ny tråd: alt du trenger, står her.

Arbeidsmappe: `samarbeid/gw15/` på `main`. Ukemotoren er `samarbeid/motor/`. Claudes oppsett: `gw15/motor/oppsett.json`;
overstyringer: `gw15/claude/minutter_overstyring.csv` (ingen rader denne uken); repoets poengfiler er frosset i `gw15/motor/input/`
(botens kjøring 7. des). Ikke frys på nytt. Claudes korte filer `gw15/claude/forutsetninger.md` og `gw15/claude/forslag.md` kan du lese hele.

Start med å kjøre motoren (ca. 10–15 min med skadesimulering), skriv `codex/kontroll.md` mens du venter, og kontroller så resultatet:
```bash
export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1
python samarbeid/motor/kjor.py samarbeid/gw15 > samarbeid/gw15/codex/motor.log 2>&1; tail -n 5 samarbeid/gw15/codex/motor.log
```
</task>

<facts>
Verifisert fra API-et 8. des 13:21 UTC (`gw15/data/`), med Claudes vurderinger merket:
- **R14 ble spilt med Free Hit** (anbefalt lag, kaptein B.Fernandes, 67 poeng). Troppen er tilbake til troppen ved R13-fristen, med
  samme kjøpspriser. Tropp med ID og salgspris (£m): Tzolakis 572 4,7, Trafford 385 5,1; Gabriel 4 8,0, Van Hecke 112 5,2, Silva 566 5,1,
  De Cuyper 115 5,5, Justin 332 4,5; Barnes 453 6,2, Groß 124 6,0, Tavernier 68 6,6, Rudoni 183 5,0, Ødegaard 15 6,6;
  Haaland 411 15,6, Barry 249 5,6, Isak 379 9,2. Salgsverdi 98,9 + bank 1,5 = 100,4. Alle status `a`, ingen nyheter.
  `gw15/data/salgspriser.json` er dataagentens fil; stemmer den ikke med tallene her, si fra.
- **Gratisbytter: 1.** Claude har kontrollert regelen i 800 offentlige historikker: i 13 av 13 tilfeller som kunne skille, ga en
  Free Hit- eller Wildcard-runde **ikke** +1 til neste runde (`gw15/claude/gratisbytter_etter_chip.log`). Motorens antakelse stemmer.
  `ft_folsomhet: [2]` brukes bare til søkestøyen S.
- **Ingen chips** før R20 (TC R3, WC R9, BB R11, FH R14 er brukt). Horisont R15–R19 (`chips: {"BB": [], "FH": []}`). Nytt sett fra R20.
- Ingen blanke eller doble runder i R15–R19. Prisjusteringer 9., 10. og 11. des 00:00 UTC.
- Claudes forslag (`alternativer`): **Claude_P** Tavernier 68 → Gibbs-White 480 (8,0; bank 0,1); Claude_P2 Tavernier 68 → Wirtz 366
  (8,0; bank 0,1); Claude_P3 Isak 379 → Evanilson 79 (6,8; bank 3,9).
- **Ødegaard-regelen** (Simens): Ødegaard (15) selges bare når beste plan som selger ham, er mer enn 3 poeng bedre i **begge**
  poengsett over horisonten enn beste plan som beholder ham. `"behold": [15]` står i oppsettet (byttepolitikken selger ham ikke senere;
  søket og alternativene kan fortsatt selge ham nå).
- **Beslutningsregel:** X = planen med høyest blanding (`vekt_codex` 0,5) i `motor/alternativer_felles.csv`, med den parede skadetesten.
  R = beste plan som ikke er dårligere enn rull (A) i noe poengsett. Velg R i stedet for X bare når poengsettene er uenige om fortegnet
  på X − R **og** blandingsfordelen er mindre enn søkestøyen S = største fall i totalen til X eller R i ett poengsett når gratisbyttene
  øker med én (`motor/ft_folsomhet.csv` mot `alternativer_felles.csv`), men minst 1,0.
- **Tydelige skjevheter** (`samarbeid/kalibrering/oversikt.md`, R8–R14, faktisk − forventet per kamp): codex GKP < 5,0 +0,81,
  MID < 5,0 +0,54, MID 5,0–7,4 +0,32; repo GKP < 5,0 +0,66, **repo MID 7,5–9,9 −1,07** (Gibbs-White og Wirtz ligger der).
  Repo topp ti −0,92 er ikke lenger tydelig. Skjevhetene brukes bare som uttalt følsomhet, ikke i modellen.
</facts>

<budget>
Kvoten din tok slutt i R13 og R14 fordi hvert oppdrag brukte over 2 millioner input-tokens: hele samtalen sendes på nytt i hvert
kall, så alt du leser tidlig, betales i hvert kall etterpå. Mål for dette oppdraget: **under 1 million**, høyst ca. 25 kall.
- Ikke les motorkoden (`samarbeid/motor/*.py`). Den er uendret siden commit `43d9963` (Free Hit nå og `behold`, flettet til `main`
  8. des som `c34cb8d`; 88 av 88 tester), og du har kontrollert den. Utdatafilene er beskrevet i
  `sed -n '102,120p' samarbeid/motor/README.md`, oppsettnøklene i `sed -n '21,47p' samarbeid/motor/README.md`. Les kode bare når
  en kjøring feiler eller et tall ikke stemmer, og da bare den aktuelle funksjonen (`rg -n` og `sed -n`, høyst ca. 80 linjer).
- Ikke les `RUTINE.md`, `grunnlag.md` eller forrige ukes filer: det du trenger, står i `<facts>`.
- Ikke `cat` hele CSV-, JSON- eller MD-filer over ca. 60 linjer. Bruk `head -1` for kolonnene og et lite Python-utdrag som skriver
  bare radene og kolonnene som trengs (for eksempel de ti beste, sortert). Hvert kall bør gi under ca. 8 000 tegn.
- Kjøringer skriver til en loggfil; vis bare `tail -n 5`. Samle kommandoer i ett kall, og vent på lange kjøringer med få, lange kall.
- Det finnes ingen `AGENTS.md`; ikke let etter den. Ikke list hele mapper (`rg --files`, `ls -R`): filene som finnes, står her.
- Egne kjøringer med motoren (ikke egne modellskript), slik:
  ```bash
  export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1
  python - > samarbeid/gw15/codex/<navn>.log 2>&1 <<'PY'
  import sys, json, copy; sys.path.insert(0, 'samarbeid/motor'); import kjor
  o = copy.deepcopy(json.load(open('samarbeid/gw15/motor/oppsett.json')))  # endre o her, f.eks. o['skadesim']['trekk'] = 0
  kjor.kjor('samarbeid/gw15', ut='samarbeid/gw15/codex/<navn>', oppsett=o)
  PY
  tail -n 5 samarbeid/gw15/codex/<navn>.log
  ```
  Uten skadesimulering (`trekk: 0`) tar en kjøring ca. 1 min. Kjør flere varianter i samme kall.
- Skriv `codex/kontroll.md` tidlig og oppdater den underveis.
</budget>

<required_checks>
1. Status og avvik i `motor/kontroll.json` (status, gjenregningsavvik, valgt plan); bare de relevante feltene.
2. Gjenregn minst én plan (helst søkets beste B mot A) fra `motor/planer.json` og `motor/spillerpoeng.csv`, R15 og horisont.
3. Toppspillernes nivå (Haaland, B.Fernandes, Gibbs-White, Wirtz, Isak) i begge poengsett mot observert snitt per kamp
   (`gw15/data/bootstrap.json`) og repoets xP (`motor/input/expected_points.csv`).
4. Kjøpsuniverset for planene som kjøper: ingen status `u`/`n`/`i`/`s`/0 %, og benkespillere med p_start ≥ 0,5.
5. Søksdekning: spare (A), beste med 1 bytte (B), 2 bytter med trekk (C), og FT 2 (`ft_folsomhet.csv`). Har søket oversett åpenbare
   kandidater? Claudes P, P2 og P3 mot A og B i `alternativer_felles.csv`, begge poengsett, R15 og horisont, og skadetesten.
6. Beslutningsregelen: oppgi X, R og S med tall, og om regelen velger X eller R.
7. **Prisrisiko** (lagnyhetene kommer torsdag–fredag, prisene endres 9.–11. des): kjør motoren uten skadesimulering med `bank` 1,4 og 1,3
   (som om innkjøpet stiger 0,1, eller stiger 0,1 og Tavernier faller 0,1). Oppgi beste plan med 1 bytte og gevinsten mot A i begge
   poengsett for hver bank. Er det en nesten like god plan som ikke er utsatt for prisendringene?
8. Kaptein og visekaptein for R15 (`motor/kapteiner.csv`) for A og for anbefalt plan, med følsomhet for skjevhetene over
   (merk det som følsomhetstest).
</required_checks>

<action_safety>
Skriv bare i `samarbeid/gw15/codex/` og la motoren skrive i `samarbeid/gw15/motor/` (bare kjøringen med Claudes oppsett).
Ikke endre `samarbeid/motor/`, `src/`, `data/`, `config/`, `tests/`, `samarbeid/gw15/data/`, `samarbeid/gw15/claude/` eller andre uker.
Ikke commit. Ikke installer pakker. Ingen nettverkstilgang nødvendig. Ingen endringer på FPL-kontoen.
</action_safety>

<deliverables>
1. `motor/`-utdata fra kjøringen med Claudes oppsett, og egne kjøringer i undermapper av `codex/`.
2. `codex/kontroll.md` på norsk. Øverst en kort oppsummering (høyst ti linjer): anbefalt handling for R15 (inn/ut, bank), om du er enig
   eller uenig i Claude_P, kaptein og vise, og tallene som avgjør det. Deretter punkt 1–8. Skill mellom verifiserte data,
   modellresultater og antakelser; tallpar skrives codex / repo_hybrid.
</deliverables>

<completeness_contract>
Ferdig når `motor/kontroll.json` finnes med status, `codex/kontroll.md` dekker alle åtte punktene, og hvert tall kan spores til en fil.
Mangler noe, skriv hva og hvorfor.
</completeness_contract>
