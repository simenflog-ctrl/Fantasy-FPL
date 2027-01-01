<task>
Du er Codex og jobber sammen med Claude om ett virkelig Fantasy Premier League-lag (ID 7089878, sesong 2026/27). Målet er høyest mulig
forventet totalpoengsum resten av sesongen. Frist for runde 19: **fredag 2027-01-01 kl. 18:30 UTC**. Claude har ansvar for lagnyheter; du
kontrollerer og kritiserer beregningene. Ny tråd: alt du trenger, står her. Dette er eneste oppdrag, så samle kontroll og kritikk.
Arbeidsmappe `samarbeid/gw19/`. Claude har alt kjørt motoren (`gw19/motor/`) og fire følsomhetskjøringer
(`gw19/claude/{uten_overstyring,barry_starter,barry_benk,thiago_90}/`). Ikke kjør hovedkjøringen på nytt. Ikke frys.
`claude/forutsetninger.md` og `claude/forslag.md` kan leses hele.
</task>

<facts>
- Tropp (ID, salgspris): Trafford 385 5,1, Tzolakis 572 4,7; Gabriel 4 8,1, De Cuyper 115 5,6, Silva 566 5,2, O'Nien 539 3,9, Justin 332 4,5;
  Barnes 453 6,4, Ødegaard 15 6,8, Gibbs-White 480 7,9, Rudoni 183 4,9, Groß 124 6,0; Haaland 411 15,7, Calvert-Lewin 346 6,5, Barry 249 5,6.
  Bank 3,9. 2 gratisbytter (beregnet). Høyst 3 per klubb (LEE er full). Ingen chips før R20; fra R20 nytt sett WC/FH/BB/TC.
- **Horisonten i motoren er bare R19** (chipvinduet slutter der). Skadesimulering er derfor ikke kjørt.
- Mot rull i R19 (codex / repo_hybrid, blanding), `motor/alternativer_felles.csv` og `claude/*/alternativer_felles.csv`:
  C: Barry, Barnes → Thiago 106 (8,0), Szoboszlai 368 (6,9): +1,18 / +1,86, +1,52; B: Barry → Isak 379 (9,1): +1,64 / +0,92, +1,28;
  J: Barry, Rudoni → N.Jackson 166 (7,0), Szoboszlai: ca. +0,8 / +1,5, +1,1; Rudoni → Szoboszlai: ca. +0,8 / +1,3, +1,05; Barry → Thiago: +0,88 / +0,84.
- Repoets rå xP (`motor/input/expected_points.csv`, kolonne `xp`, R19–R24), fast tropp uten bytter, beste ellever og kaptein hver runde, mot rull:
  C: 1,74 0,27 0,06 0,73 1,46 −0,67 = +3,6; B: +1,8; J: 1,71 1,45 3,11 2,25 3,86 0,78 = **+13,2**; Rudoni → Szoboszlai: +6,7.
- Claudes foreløpige syn: J fremfor C. J koster ca. 0,4 i R19, men er mye bedre etterpå. Regelen under ser bare R19.
- **Beslutningsregel:** X = høyeste blanding (50/50). R = beste plan som ikke er dårligere enn rull i noe poengsett. R velges i stedet for X bare
  når poengsettene er uenige om fortegnet på X − R og fordelen er under S (største fall når gratisbyttene øker med én, minst 1,0).
- **Ødegaard-regelen** (Simens): 15 selges bare når planen er mer enn 3 poeng bedre i begge poengsett.
- Tydelige skjevheter (faktisk − forventet per kamp, R8–R17): codex DEF < 5,0 +0,32, MID < 5,0 +0,43 (Rudoni), MID 5,0–7,4 +0,37
  (Barnes, Szoboszlai), GKP < 5,0 +0,56; repo_hybrid MID 7,5–9,9 −1,03 (Gibbs-White). Bare som uttalt følsomhet.
</facts>

<budget>
Mål: under 0,8 million input-tokens, høyst ca. 14 kall. Hele samtalen sendes på nytt i hvert kall.
- Ikke les motorkoden (`samarbeid/motor/*.py`, uendret siden `43d9963`), unntatt det punkt 3 krever: høyst ca. 80 linjer med `rg -n` og `sed -n`.
- Ikke les `RUTINE.md`, `grunnlag.md` eller tidligere uker. Ikke `cat` filer over 60 linjer; bruk korte Python-utdrag. Under 8 000 tegn per kall.
- Det finnes ingen `AGENTS.md`. Ikke list hele mapper. Samle kommandoer i ett kall. Python: `export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1`.
- En motorkjøring tar ca. 10 s. Skript bør være ferdige på ca. ett minutt.
- Skriv `codex/kontroll.md` tidlig og oppdater den underveis. Maskinen kan sove: prioriter punkt 3 og 4.
</budget>

<required_checks>
1. `motor/kontroll.json` (status, avvik), og gjenregn A, C og J for R19 fra `motor/spillerpoeng.csv` (fast ellever, kaptein dobbelt).
2. Fullt søk over enkeltbytter og par (ikke bare motorens utvalg) med `blend` i R19, budsjett og klubbgrense. Finnes noe klart bedre enn C?
   Kjøp bare status a/d med p_start ≥ 0,5.
3. **Hovedspørsmålet: J eller C?** Gjenregn R19–R24 med repo-xP. Prøv også codex-settet for R20–R22 ved å bruke motorens poengfunksjoner utenfor
   `kjor.kjor` (som stopper ved R19), hvis det går uten å endre kode. Går det ikke, si det. Regn også Barry, Barnes → N.Jackson, Szoboszlai og
   beste par over R19–R22. Hvor mye av J-fordelen blir igjen hvis Wildcard brukes i R20, R21 eller R22?
4. Er N.Jackson og Szoboszlai realistisk priset i modellen (minutter, straffer, form, xGI siste 6 kamper i `data/element_summary/<id>.json`)?
5. Kaptein og vise (`motor/kapteiner.csv`).
</required_checks>

<action_safety>
Skriv bare i `samarbeid/gw19/codex/`. Ikke endre noe annet i repoet. Ikke commit. Ikke installer pakker. Ingen nettverkstilgang nødvendig.
Ingen endringer på FPL-kontoen.
</action_safety>

<deliverables>
`codex/kontroll.md` på norsk: øverst høyst ti linjer med anbefalt handling, enig eller uenig i J, kaptein og vise, og tallene som avgjør. Deretter
punkt 1–5. Skill mellom verifiserte data, modellresultater og antakelser.
</deliverables>

<completeness_contract>
Ferdig når alle fem punktene er dekket og hvert tall kan spores til en fil. Mangler noe, skriv hva og hvorfor.
</completeness_contract>
