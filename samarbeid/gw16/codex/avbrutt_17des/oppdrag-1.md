<task>
Du er Codex og jobber sammen med Claude om ett virkelig Fantasy Premier League-lag (ID 7089878, sesong 2026/27). Målet er høyest
mulig forventet totalpoengsum resten av sesongen. Neste frist er **runde 16, lørdag 2026-12-19 11:00 UTC**. Claude har ansvar for
lagnyheter, skader og spilletid; du har ansvar for beregningene og kontrollen. Dette er en ny tråd: alt du trenger, står her.

Arbeidsmappe: `samarbeid/gw16/` på `main`. Ukemotoren er `samarbeid/motor/`. Claudes oppsett: `gw16/motor/oppsett.json`;
overstyringer: `gw16/claude/minutter_overstyring.csv` (ingen rader denne uken); repoets poengfiler er frosset i `gw16/motor/input/`
(botens kjøring 15. des). Ikke frys på nytt. Claudes korte filer `gw16/claude/forutsetninger.md` og `gw16/claude/forslag.md` kan du lese hele.

Start med å kjøre motoren (ca. 10–15 min med skadesimulering), skriv `codex/kontroll.md` mens du venter, og kontroller så resultatet:
```bash
export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1
python samarbeid/motor/kjor.py samarbeid/gw16 > samarbeid/gw16/codex/motor.log 2>&1; tail -n 5 samarbeid/gw16/codex/motor.log
```
</task>

<facts>
Verifisert fra API-et 17. des 11:57 UTC (`gw16/data/`), med Claudes vurderinger merket:
- R15: Simen gjorde som anbefalt (Tavernier → Gibbs-White, kaptein Haaland), 62 poeng. Tropp med ID og salgspris (£m):
  Tzolakis 572 4,7, Trafford 385 5,1; Gabriel 4 8,1, De Cuyper 115 5,5, Silva 566 5,1, Van Hecke 112 5,2, Justin 332 4,5;
  Barnes 453 6,2, Ødegaard 15 6,7, Gibbs-White 480 8,0, Rudoni 183 5,0, Groß 124 6,0; Haaland 411 15,6, Isak 379 9,2, Barry 249 5,6.
  Salgsverdi 100,5 + bank **0,1** = 100,6. `gw16/data/salgspriser.json` er dataagentens fil; stemmer den ikke, si fra.
- **Van Hecke: status d, 75 %, «Illness»** (0 min i R15). Alle andre status `a`. Ingen overstyring; motoren bruker API-flaggene.
- **Gratisbytter: 1** (beregnet; Free Hit i R14 ga ikke +1, R15 brukte 1). `ft_folsomhet: [2]` brukes til søkestøyen S og som
  følsomhet hvis appen viser 2.
- **Ingen chips** før R20. Horisont R16–R19 (`chips: {"BB": [], "FH": []}`). Nytt sett fra R20.
- Ingen blanke eller doble runder i R16–R19. Prisjusteringer 18. og 19. des 00:00 UTC, begge før fristen. Van Hecke har −201 000 netto
  overganger; Isak −244 000.
- Claudes forslag (`alternativer`): **Claude_P** Van Hecke 112 → Mukiele 533 (SUN, 5,3; bank 0,0); Claude_P2 Trafford 385 →
  Verbruggen 109 (4,9; bank 0,3); Claude_P3 Isak 379 → Evanilson 79 (6,7; bank 2,6). Muharemović (334) koster nå 5,4 og går ikke opp.
- **Ødegaard-regelen** (Simens): Ødegaard (15) selges bare når beste plan som selger ham, er mer enn 3 poeng bedre i **begge**
  poengsett over horisonten enn beste plan som beholder ham. `"behold": [15]` står i oppsettet.
- **Beslutningsregel:** X = planen med høyest blanding (`vekt_codex` 0,5) i `motor/alternativer_felles.csv`, med den parede skadetesten.
  R = beste plan som ikke er dårligere enn rull (A) i noe poengsett. Velg R i stedet for X bare når poengsettene er uenige om fortegnet
  på X − R **og** blandingsfordelen er mindre enn søkestøyen S = største fall i totalen til X eller R i ett poengsett når gratisbyttene
  øker med én (`motor/ft_folsomhet.csv` mot `alternativer_felles.csv`), men minst 1,0.
- **Tydelige skjevheter** (`samarbeid/kalibrering/oversikt.md`, R8–R15, faktisk − forventet per kamp): codex MID < 5,0 +0,47,
  codex MID 5,0–7,4 +0,36, codex FWD 5,0–7,4 +0,62 (ny); repo MID 7,5–9,9 −0,93 (Gibbs-White), repo topp ti −1,00 (2,1 SE, ustabil).
  Brukes bare som uttalt følsomhet, ikke i modellen.
</facts>

<budget>
Kvoten din tok slutt i R13 og R14 fordi hvert oppdrag brukte over 2 millioner input-tokens: hele samtalen sendes på nytt i hvert
kall, så alt du leser tidlig, betales i hvert kall etterpå. Mål for dette oppdraget: **under 1 million**, høyst ca. 25 kall.
- Ikke les motorkoden (`samarbeid/motor/*.py`). Den er uendret siden commit `43d9963`, siste endring i mappen (Free Hit nå og `behold`, flettet til `main`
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
  python - > samarbeid/gw16/codex/<navn>.log 2>&1 <<'PY'
  import sys, json, copy; sys.path.insert(0, 'samarbeid/motor'); import kjor
  o = copy.deepcopy(json.load(open('samarbeid/gw16/motor/oppsett.json')))  # endre o her, f.eks. o['skadesim']['trekk'] = 0
  kjor.kjor('samarbeid/gw16', ut='samarbeid/gw16/codex/<navn>', oppsett=o)
  PY
  tail -n 5 samarbeid/gw16/codex/<navn>.log
  ```
  Uten skadesimulering (`trekk: 0`) tar en kjøring ca. 1 min. Kjør flere varianter i samme kall.
- Skriv `codex/kontroll.md` tidlig og oppdater den underveis.
</budget>

<required_checks>
1. Status og avvik i `motor/kontroll.json` (status, gjenregningsavvik, valgt plan); bare de relevante feltene.
2. Gjenregn minst én plan (helst søkets beste B mot A) fra `motor/planer.json` og `motor/spillerpoeng.csv`, R16 og horisont.
3. Toppspillernes nivå (Haaland, B.Fernandes, Gibbs-White, Groß, Isak) i begge poengsett mot observert snitt per kamp
   (`gw16/data/bootstrap.json`) og repoets xP (`motor/input/expected_points.csv`).
4. Kjøpsuniverset for planene som kjøper: ingen status `u`/`n`/`i`/`s`/0 %, og benkespillere med p_start ≥ 0,5.
5. Søksdekning: spare (A), beste med 1 bytte (B), 2 bytter med trekk (C), og FT 2 (`ft_folsomhet.csv`). Har søket oversett åpenbare
   kandidater? Claudes P, P2 og P3 mot A og B i `alternativer_felles.csv`, begge poengsett, R16 og horisont, og skadetesten.
6. Beslutningsregelen: oppgi X, R og S med tall, og om regelen velger X eller R.
7. **Prisrisiko:** kjør motoren uten skadesimulering med `bank` 0,0 (som om Van Hecke faller 0,1 før byttet, salgspris 5,1). Oppgi beste
   plan med 1 bytte og gevinsten mot A i begge poengsett. Er anbefalt plan sårbar for prisendringene natt til fredag/lørdag?
8. **Van Hecke-nyheter:** kjør (uten skadesimulering) én variant der Van Hecke er frisk (status a, 100 %) og én der han er ute R16
   (bruk en overstyringsfil i `codex/` med faktor 0 for 112 i R16; formatet står i `sed -n '80,100p' samarbeid/motor/README.md`).
   Endrer det anbefalt handling?
9. Kaptein og visekaptein for R16 (`motor/kapteiner.csv`) for A og anbefalt plan, med følsomhet for skjevhetene (følsomhetstest).
</required_checks>

<action_safety>
Skriv bare i `samarbeid/gw16/codex/` og la motoren skrive i `samarbeid/gw16/motor/` (bare kjøringen med Claudes oppsett).
Ikke endre `samarbeid/motor/`, `src/`, `data/`, `config/`, `tests/`, `samarbeid/gw16/data/`, `samarbeid/gw16/claude/` eller andre uker.
Ikke commit. Ikke installer pakker. Ingen nettverkstilgang nødvendig. Ingen endringer på FPL-kontoen.
</action_safety>

<deliverables>
1. `motor/`-utdata fra kjøringen med Claudes oppsett, og egne kjøringer i undermapper av `codex/`.
2. `codex/kontroll.md` på norsk. Øverst en kort oppsummering (høyst ti linjer): anbefalt handling for R16 (inn/ut, bank), om du er enig
   eller uenig i Claude_P, kaptein og vise, og tallene som avgjør det. Deretter punkt 1–9. Skill mellom verifiserte data,
   modellresultater og antakelser; tallpar skrives codex / repo_hybrid.
</deliverables>

<completeness_contract>
Ferdig når `motor/kontroll.json` finnes med status, `codex/kontroll.md` dekker alle ni punktene, og hvert tall kan spores til en fil.
Mangler noe, skriv hva og hvorfor.
</completeness_contract>
