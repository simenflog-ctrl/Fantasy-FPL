<task>
Du er Codex og jobber sammen med Claude om ett virkelig Fantasy Premier League-lag (ID 7089878, sesong 2026/27). Målet er høyest
mulig forventet totalpoengsum resten av sesongen. Neste frist er **runde 16, i dag lørdag 2026-12-19 kl. 11:00 UTC**. Claude har ansvar for
lagnyheter, skader og spilletid; du har ansvar for kontrollen og beregningene. Dette er en ny tråd: alt du trenger, står her.

**Tiden er knapp:** Claude må ha `codex/kontroll.md` med oppsummeringen øverst **senest kl. 09:45 UTC**. Rekker du ikke alt, prioriter
punkt 1, 5, 6 og 9, og skriv hva som mangler. Dette oppdraget slår sammen kontroll og kritikk (ingen egen kritikkrunde etterpå).

Arbeidsmappe: `samarbeid/gw16/` på `main`. Ukemotoren er `samarbeid/motor/`. **Claude har alt kjørt motoren** med sitt oppsett
(`gw16/motor/oppsett.json`, 200 parede skadetrekk ved 1 % og 2 %), ferdig 08:01 UTC (status OK); utdataene ligger i `gw16/motor/`. Ikke kjør
hovedkjøringen på nytt og ikke frys på nytt. Overstyringer: `gw16/claude/minutter_overstyring.csv` (ingen rader). Claudes korte filer
`gw16/claude/forutsetninger.md` og `gw16/claude/forslag.md` kan du lese hele (les bare tilleggene datert 19. des nederst i dem; det
øverste i begge er utdatert). `codex/avbrutt_17des/` er et avbrutt forsøk med gamle data: ikke les det.
</task>

<facts>
Verifisert fra API-et 19. des 07:56 UTC (`gw16/data/`, hentet på nytt i dag), med Claudes vurderinger merket:
- Analysen startet 17. des, men økten stoppet før motoren hadde kjørt: FPL hadde rettet R15-xG for McBurnie (295) og Pedro Porro (499)
  etter botens kjøring 15. des, og motorens inndatakontroll stoppet. I dag er `data/` hentet på nytt og `motor/input/` frosset på nytt fra
  botens kjøring 17. des 12:15 UTC (`c0bf5c9`). Inndatakontrollen består nå.
- R15: Simen gjorde som anbefalt (Tavernier → Gibbs-White, kaptein Haaland), 62 poeng. Tropp med ID og salgspris (£m) nå:
  Tzolakis 572 4,7, Trafford 385 5,1; Gabriel 4 8,1, De Cuyper 115 5,5, Silva 566 5,1, Van Hecke 112 **5,1**, Justin 332 4,5;
  Barnes 453 6,2, Ødegaard 15 6,7, Gibbs-White 480 8,0, Rudoni 183 5,0, Groß 124 6,0; Haaland 411 15,6, Isak 379 9,2, Barry 249 5,6.
  Salgsverdi 100,4 + bank **0,1** = 100,5 (`gw16/data/salgspriser.json`).
- **Nyheter siden 17. des:** Van Hecke er frisk (a, 100 %; var d 75 % «Illness», 0 min i R15), men prisen falt 5,3 → 5,2. **Justin d, 75 %**
  («Knock»). Alle andre i troppen `a`. Ingen overstyring; motoren bruker API-flaggene. Prisjusteringene før fristen er gjort (neste er
  20. des 00:00 UTC, etter fristen), så prisrisiko gjelder ikke lenger denne runden.
- R15-planens ellever: Tzolakis; Gabriel, Van Hecke, De Cuyper; Ødegaard, Groß, Rudoni, Barnes, Gibbs-White; Isak, Haaland.
  Benk: Trafford; Barry, Silva, Justin.
- **Gratisbytter: 1** (beregnet; Free Hit i R14 ga ikke +1, R15 brukte 1). `ft_folsomhet: [2]` brukes til søkestøyen S.
- **Ingen chips** før R20. Horisont R16–R19 (`chips: {"BB": [], "FH": []}`). Ingen blanke eller doble runder i R16–R19.
- Claudes forslag (`alternativer`, skrevet før motorens tall): **Claude_P** Van Hecke 112 → Jacquet 362 (LIV, 5,2; bank 0,0);
  Claude_P2 Isak 379 → N. Jackson 166 (AVL, 7,1; bank 2,3); Claude_P3 Isak 379 → Evanilson 79 (BOU, 6,8; bank 2,6).
  Kaptein Haaland, vise Groß (Claudes forslag).
- **Ødegaard-regelen** (Simens): Ødegaard (15) selges bare når beste plan som selger ham, er mer enn 3 poeng bedre i **begge**
  poengsett over horisonten enn beste plan som beholder ham. `"behold": [15]` står i oppsettet.
- **Beslutningsregel:** X = planen med høyest blanding (`vekt_codex` 0,5) i `motor/alternativer_felles.csv`, med den parede skadetesten.
  R = beste plan som ikke er dårligere enn rull (A) i noe poengsett. Velg R i stedet for X bare når poengsettene er uenige om fortegnet
  på X − R **og** blandingsfordelen er mindre enn søkestøyen S = største fall i totalen til X eller R i ett poengsett når gratisbyttene
  øker med én (`motor/ft_folsomhet.csv` mot `alternativer_felles.csv`), men minst 1,0.
- **Tydelige skjevheter** (`samarbeid/kalibrering/oversikt.md`, R8–R15, faktisk − forventet per kamp): codex MID < 5,0 +0,47,
  codex MID 5,0–7,4 +0,36, codex FWD 5,0–7,4 +0,62. Brukes bare som uttalt følsomhet, ikke i modellen.
</facts>

<budget>
Kvoten din har tatt slutt tidligere fordi hvert oppdrag brukte over 2 millioner input-tokens: hele samtalen sendes på nytt i hvert
kall, så alt du leser tidlig, betales i hvert kall etterpå. Mål: **under 1 million**, høyst ca. 20 kall.
- Ikke les motorkoden (`samarbeid/motor/*.py`). Den er uendret siden commit `43d9963` (1. des; Free Hit nå og `behold`, 88 av 88 tester),
  og du har kontrollert den. Utdatafilene er beskrevet i `sed -n '102,120p' samarbeid/motor/README.md`, oppsettnøklene i
  `sed -n '21,47p' samarbeid/motor/README.md`. Les kode bare når en kjøring feiler eller et tall ikke stemmer, og da bare den aktuelle
  funksjonen (`rg -n` og `sed -n`, høyst ca. 80 linjer).
- Ikke les `RUTINE.md`, `grunnlag.md` eller forrige ukes filer: det du trenger, står i `<facts>`.
- Ikke `cat` hele CSV-, JSON- eller MD-filer over ca. 60 linjer. Bruk `head -1` for kolonnene og et lite Python-utdrag som skriver
  bare radene og kolonnene som trengs. Hvert kall bør gi under ca. 8 000 tegn.
- Kjøringer skriver til en loggfil; vis bare `tail -n 5`. Samle kommandoer i ett kall.
- Det finnes ingen `AGENTS.md`; ikke let etter den. Ikke list hele mapper (`rg --files`, `ls -R`).
- Egne kjøringer med motoren (ikke egne modellskript), uten skadesimulering (ca. 1 min hver), flere i samme kall:
  ```bash
  export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1
  python - > samarbeid/gw16/codex/<navn>.log 2>&1 <<'PY'
  import sys, json, copy; sys.path.insert(0, 'samarbeid/motor'); import kjor
  o = copy.deepcopy(json.load(open('samarbeid/gw16/motor/oppsett.json'))); o['skadesim']['trekk'] = 0  # endre o her
  kjor.kjor('samarbeid/gw16', ut='samarbeid/gw16/codex/<navn>', oppsett=o)
  PY
  tail -n 5 samarbeid/gw16/codex/<navn>.log
  ```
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
7. **Van Hecke og Justin:** hvilken p_start og hvilke forventede poeng har Van Hecke (112) og Justin (332) i R16–R19 i `motor/spillerpoeng.csv`?
   Regner motoren Van Hecke som frisk nå? Er salget av ham (P eller søkets plan) drevet av lave minutter som ikke lenger gjelder?
8. **Kritikk av Claudes forslag:** er du uenig i P (Van Hecke → Jacquet) eller i kapteinen, test innvendingen med en egen motorkjøring
   (egne `alternativer` i oppsettet, uten skadesimulering), og skriv tallene. Uenighet avgjøres med beregninger.
9. Kaptein og visekaptein for R16 (`motor/kapteiner.csv`) for A og anbefalt plan, med følsomhet for skjevhetene.
</required_checks>

<action_safety>
Skriv bare i `samarbeid/gw16/codex/`. Ikke kjør hovedkjøringen på nytt (den skriver i `samarbeid/gw16/motor/`).
Ikke endre `samarbeid/motor/`, `src/`, `data/`, `config/`, `tests/`, `samarbeid/gw16/data/`, `samarbeid/gw16/claude/`, `samarbeid/gw16/motor/`
eller andre uker. Ikke commit. Ikke installer pakker. Ingen nettverkstilgang nødvendig. Ingen endringer på FPL-kontoen.
</action_safety>

<deliverables>
1. Egne kjøringer i undermapper av `codex/`.
2. `codex/kontroll.md` på norsk. Øverst en kort oppsummering (høyst ti linjer): anbefalt handling for R16 (inn/ut, bank), om du er enig
   eller uenig i Claude_P, kaptein og vise, og tallene som avgjør det. Deretter punkt 1–9. Skill mellom verifiserte data,
   modellresultater og antakelser; tallpar skrives codex / repo_hybrid.
</deliverables>

<completeness_contract>
Ferdig når `codex/kontroll.md` dekker alle ni punktene og hvert tall kan spores til en fil. Mangler noe, skriv hva og hvorfor.
</completeness_contract>
