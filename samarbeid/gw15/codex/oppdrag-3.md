<task>
Runde 3 for R15 (lag 7089878, frist lørdag 12. des 13:30 UTC). Dette er en **ny tråd**. Runde 2 stoppet på bruksgrensen etter at du
hadde skrevet punkt 3 og 1 i `codex/kontroll.md` og kjørt FT2-kjøringene (`codex/ft2/`, `codex/ft2_beste/`), men før punkt 2 og 4 og
oppsummeringen ble skrevet. **Ingen nye motorkjøringer.** Les først bare `sed -n '168,$p' samarbeid/gw15/codex/kontroll.md`
(runde 2 så langt) og hele `samarbeid/gw15/beslutning.md` (Claudes beslutning, skrevet etter runde 2).
</task>

<facts>
- Beslutning: **Tavernier (68) → Gibbs-White (480)**, 1 gratisbytte, bank 0,1; kaptein Haaland, vise Gibbs-White. Du var enig i runde 1.
- Ødegaard-regelen: salg av 15 bare ved > 3 poeng i begge poengsett mot beste plan som beholder ham.
- FT2-oppsettene: `codex/ft2_oppsett.json` og `codex/ft2_beste_oppsett.json` (gratisbytter 2, ft_folsomhet [1, 3], skadesim 0 trekk;
  `ft2_beste` har i tillegg `FT2_beste_behold`: Tavernier, Trafford → Gibbs-White, Verbruggen). Begge loggene endte med «FERDIG».
- Din sluttmelding i runde 2 (ikke skrevet i filen): «Nyhetstestene støtter et betinget valg om tidlig kjøp: tapet mot beste handling
  med kjent fravær er 0,11 blandingspoeng ved én rundes fravær og 0,62 ved tre. Til sammenligning koster én ugunstig prisbevegelse
  omtrent 0,96 i bankproxyen.»
- Prisjusteringer 9., 10. og 11. des 00:00 UTC (trolig også 12. des). Gibbs-White har steget én gang (netto +87 500); Tavernier netto
  −52 500, kjøpt 6,2, nå 7,0, salgspris 6,6 (6,5 ved fall til 6,9).
</facts>

<budget>
Mål: **under 400 000 input-tokens**, høyst ca. 8 kall. Ikke les motorkoden, ikke list mapper, ingen `AGENTS.md`.
FT2-tallene får du i ett kall:
```bash
python3 - <<'PY'
import csv
for d in ['ft2', 'ft2_beste']:
    for r in csv.DictReader(open(f'samarbeid/gw15/codex/{d}/alternativer_felles.csv')):
        print(d, r['alternativ'], '|', r['ut'], '->', r['inn'], '| trekk', r['poengtrekk_totalt'], 'bank', r['bank_etter'],
              '| R15', r['codex_runde'][:6], r['repo_hybrid_runde'][:6], '| R15-R19', r['codex_horisont'][:7],
              r['repo_hybrid_horisont'][:7], 'blanding', r['blend_horisont'][:7])
PY
```
Tall fra hovedkjøringen (FT 1) står i `samarbeid/gw15/motor/alternativer_felles.csv` (samme kolonner).
</budget>

<required_checks>
2. **To gratisbytter (beredskap).** Skriv punkt 2 fra FT2-kjøringene: beste tillatte plan (beholder Ødegaard) med FT 2, mot A og
   Claude_P med FT 2, begge poengsett. Kommenter at Claude_P gir lavere total med FT 2 enn med FT 1 (305,10 / 348,32), og hva det sier om
   søkestøyen.
4. **Tidspunkt.** Skriv punkt 4 (enig eller uenig i å gjøre byttet før neste prisjustering, med tallene). Sannsynligheter er antakelser;
   merk dem slik.
5. **Kontroll av `beslutning.md`.** Sjekk hvert tall og hver påstand mot `codex/kontroll.md`, `motor/` og `codex/`-filene. List avvik
   (fil, linje, riktig tall, kilde) og påstander du er uenig i. Ingen avvik: skriv det.
</required_checks>

<action_safety>
Skriv bare i `samarbeid/gw15/codex/kontroll.md`. Ikke endre `beslutning.md`, `claude/`, `motor/`, `data/`, `prognose/`, `samarbeid/motor/`
eller andre uker. Ikke commit. Ikke installer pakker. Ingen nettverk. Ingen endringer på FPL-kontoen.
</action_safety>

<deliverables>
Nederst i `codex/kontroll.md`: «### 2. To gratisbytter», «### 4. Tidspunkt», så en ny seksjon «## Runde 3: kontroll av beslutning.md»
med oppsummering øverst (høyst fem linjer: enig eller uenig, og eventuelle avvik som må rettes).
</deliverables>

<completeness_contract>
Ferdig når punkt 2, 4 og 5 er besvart og hvert tall kan spores til en fil. Mangler noe, skriv hva og hvorfor.
</completeness_contract>
