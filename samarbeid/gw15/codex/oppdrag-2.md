<task>
Runde 2 for R15 (lag 7089878, frist lørdag 12. des 13:30 UTC). Dette er en **ny tråd**: du husker ikke runde 1, men den er ferdig og god.
Les først bare dette: `sed -n '1,9p;119,141p' samarbeid/gw15/codex/kontroll.md` (din oppsummering, beslutningsregelen og prisrisikoen)
og hele `samarbeid/gw15/claude/kritikk.md` (kort). Ikke kjør hovedkjøringen eller bank13/bank14/dekning på nytt.

Claudes foreløpige beslutning: **Tavernier (68) → Gibbs-White (480)**, 1 gratisbytte, bank 0,1; kaptein Haaland, vise Gibbs-White.
Du var enig. Nå gjenstår tre spørsmål fra kritikken; svar med motoren, aldri med egne modellskript.
</task>

<facts>
- Tropp (ID, salgspris): Tzolakis 572 4,7, Trafford 385 5,1; Gabriel 4 8,0, Van Hecke 112 5,2, Silva 566 5,1, De Cuyper 115 5,5, Justin 332 4,5;
  Barnes 453 6,2, Groß 124 6,0, Tavernier 68 6,6, Rudoni 183 5,0, Ødegaard 15 6,6; Haaland 411 15,6, Barry 249 5,6, Isak 379 9,2. Bank 1,5.
  Gibbs-White 480 koster 8,0, Muharemović 334 5,3, Verbruggen 109 4,8.
- 1 gratisbytte (verifisert av Claude i offentlige historikker). Ingen chips før R20. Horisont R15–R19.
- Ødegaard-regelen: salg av 15 bare ved > 3 poeng i begge poengsett mot beste plan som beholder ham. `behold: [15]` står i oppsettet.
- Hovedkjøringen (`motor/`): A 304,51 / 346,08; Claude_P 305,10 / 348,32. A kjøper Gibbs-White og Muharemović i R16; fra R16 er troppene like.
- Overstyringsfilen har formatet `id,lag,gw_fra,gw_til,faktor,p_start,forventede_min,kilde` (én rad per antakelse, `kilde` påkrevd);
  oppsettnøkkelen `overstyringer` tar stien til en slik fil (standard er Claudes tomme `claude/minutter_overstyring.csv`).
</facts>

<budget>
Mål: **under 800 000 input-tokens**, høyst ca. 15 kall. Runde 1 brukte 915 000 i 18 kall; hold deg under det.
- Ikke les motorkoden (uendret siden `43d9963`, kontrollert). Oppsettnøkler: `sed -n '21,47p' samarbeid/motor/README.md` bare om du må.
- Ikke `cat` filer over ca. 60 linjer; bruk små Python-utdrag som skriver bare radene og kolonnene som trengs (under ca. 8 000 tegn per kall).
- Ingen `AGENTS.md`, ingen mappelister. Samle kjøringene i ett kall (uten skadesimulering tar hver ca. 1 min):
  ```bash
  export PATH=/Users/simenflogstad/opt/anaconda3/bin:$PATH PYTHONDONTWRITEBYTECODE=1
  python - > samarbeid/gw15/codex/runde2.log 2>&1 <<'PY'
  import sys, json, copy; sys.path.insert(0, 'samarbeid/motor'); import kjor
  base = json.load(open('samarbeid/gw15/motor/oppsett.json'))
  def kjør(navn, endre):
      o = copy.deepcopy(base); o['skadesim']['trekk'] = 0; endre(o)
      kjor.kjor('samarbeid/gw15', ut='samarbeid/gw15/codex/' + navn, oppsett=o)
  # eksempel: kjør('gw_ute15', lambda o: o.update(overstyringer='samarbeid/gw15/codex/gw_ute15.csv'))
  PY
  tail -n 5 samarbeid/gw15/codex/runde2.log
  ```
- Skriv svarene i `codex/kontroll.md` underveis.
</budget>

<required_checks>
1. **Nyhetsrisiko ved tidlig kjøp.** Lag `codex/gw_ute15.csv` (Gibbs-White 480 faktor 0 i R15) og `codex/gw_ute15_17.csv` (faktor 0 i R15–R17),
   og kjør hovedoppsettet med hver av dem. Oppgi A og Claude_P (R15 og horisont, begge poengsett) og P − A. Hva taper man på å ha kjøpt
   ham tidlig hvis han blir meldt ute etter kjøpet? Er det en bedre handling enn P og A i de to tilfellene (søkets beste som beholder Ødegaard)?
2. **To gratisbytter (beredskap).** Kjør med `gratisbytter` 2, `ft_folsomhet` [1, 3] og et ekstra alternativ
   `{"navn": "Claude_P_VH", "ut": [68, 112], "inn": [480, 334]}` (bank 0,0). Oppgi beste tillatte plan (beholder Ødegaard) med FT 2, mot A og
   Claude_P med FT 2, begge poengsett.
3. **Fallback ved bank 1,3.** Fra `codex/bank13/planer.json` (ingen ny kjøring): hvor kommer Trafford → Verbruggen-gevinsten fra (R15 eller
   senere byttebaner)? Er den robust nok til å anbefale fremfor rull hvis Gibbs-White blir for dyr?
4. **Tidspunkt.** Si om du er enig i å gjøre byttet før neste prisjustering (i stedet for å vente på pressekonferansene torsdag–fredag),
   med tallene fra punkt 1 og bankkjøringene. Sannsynligheter for prisendring og skade er antakelser; merk dem slik.
</required_checks>

<action_safety>
Skriv bare i `samarbeid/gw15/codex/`. Ikke endre `samarbeid/motor/`, `motor/`-utdataene fra hovedkjøringen, `claude/`, `data/`, `src/`,
`config/`, `tests/` eller andre uker. Ikke commit. Ikke installer pakker. Ingen nettverk. Ingen endringer på FPL-kontoen.
</action_safety>

<deliverables>
En ny seksjon «Runde 2» nederst i `codex/kontroll.md`, med en oppsummering øverst i seksjonen (høyst ti linjer: enig eller uenig i
beslutningen og tidspunktet, og tallene som avgjør det), deretter punkt 1–4. Kjøringene i undermapper av `codex/`.
</deliverables>

<completeness_contract>
Ferdig når alle fire punktene er besvart og hvert tall kan spores til en fil. Mangler noe, skriv hva og hvorfor.
</completeness_contract>
