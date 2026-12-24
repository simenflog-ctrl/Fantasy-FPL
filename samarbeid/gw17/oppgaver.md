# Oppgaver og logg runde 17

Startet automatisk torsdag 24. des 2026, 52 timer før fristen (lørdag 26. des 11:00 UTC).

- [x] Steg 0: botens data flettet (`70006c6`). Codex klar (`gpt-6-astra`).
- [x] Steg 1–2: agenten `fpl-datagrunnlag`
- [x] Steg 3: forutsetninger, overstyringer (Haaland), forslag, oppsett, motorkjøring (OK)
- [x] Steg 4: Codex oppdrag 1 (kontroll og kritikk samlet): 858 089 input-tokens, 18 kall. Ikke noe oppdrag 2: tallene er omforent
- [x] Steg 5: beslutning og frosset prognose
- [ ] Wildcard og Triple Captain i motoren før R20 (frist 5. jan 18:00 UTC), egen økt

## Logg (UTC, omtrentlig)

- 06:40 data hentet. 06:45 avvik: botens filer mangler CHE–AVL.
- 06:50 botens kode kjørt i isolert kopi. Første kontroll var ugyldig (stegene kjørte ikke, og kopierte filer ble sammenlignet med seg selv).
  Gjort på nytt: `expected_points.csv` gjenskapt uten avvik i 4116 rader; `player_matches.csv` avviker i én rad (bps).
- 06:56 forutsetninger og forslag skrevet før motortallene.
- 07:00 hovedkjøring og hvilefølsomheter; tilleggskjøringer med Branthwaite, Thomas og Barry-salg. Skadetestene ble trege (2101 s) fordi
  de gikk samtidig.
- 07:02–07:24 Codex oppdrag 1.
- 07:28 prognosen frosset, sjekksummer OK. 07:30 beslutning.

## Til en egen økt

- Boten bør kjøre etter at runden er helt ferdig: dette er andre runde på rad der motoren ville stoppet på botens filer.
