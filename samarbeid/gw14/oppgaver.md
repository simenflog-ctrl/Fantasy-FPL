# Oppgaver og logg runde 14

Automatisk kjøring fra den planlagte oppgaven `fpl-ukeanalyse`, fredag 4. des 2026. Simen har ikke gitt opplysninger.
Frist: lørdag 5. des 11:00 UTC (12:00 norsk tid). Prisjustering 5. des 00:00 UTC.

## Status

- [x] Steg 0: `main` ren, botens data (7967416, 4. des) flettet uten konflikter. Codex klar (`gpt-6-astra`).
- [x] Steg 1–2: agenten `fpl-datagrunnlag` (grunnlag, foreløpig R13-evaluering, kalibreringslogg R13).
- [x] Steg 3: forutsetninger, overstyringer, forslag (før motortall), oppsett, frys.
- [x] Codex oppdrag 1: alle motorkjøringer ferdige (OK); `kontroll.md` ufullstendig (bruksgrensen 09:04 UTC)
- [x] Kritikk og oppdrag 2 (ny tråd, ferdig 14:06 UTC: alle ti punkter og fem innvendinger; enig i FH14 og kapteinen)
- [x] Beslutning (Free Hit i R14, kaptein B.Fernandes, vise Haaland), prognose frosset (`shasum -c` OK), commit

## Logg (UTC)

- 08:50: Planlagt oppgave startet; R14-frist 26 t unna, R13 ikke `finished` (< 40 t-regelen).
- 08:51–08:56: Datagrunnlag og evaluering (agent).
- 08:56–09:00: `claude/forutsetninger.md`, `claude/minutter_overstyring.csv`, `claude/forslag.md` (før motortall), `motor/oppsett.json`,
  `kjor.py --frys` og `--bare-poeng` (677 spillere, ingen doble/blanke).
- 08:57: Codex startet med `codex/oppdrag-1.md` (`task --fresh --write`).
- 08:57–09:04: Codex kjørte main-motoren (`motor/`, fh_start 18 som oppsettet), grenens motor med FH14 (`codex/fh_naa/`), FH15 og egne
  alternativer uten skadesim (`codex/fh15/`, `codex/egne/`), og Ødegaard-beholdt-kjøringer med skadesim for 1 og 2 FT
  (`codex/behold_skade_ft1/`, `_ft2/`). **09:04: bruksgrensen** («try again at 2:57 PM» norsk tid = 13:57 UTC). Kjøringene fortsatte og ble
  ferdige ca. 09:06 (alle status OK, skadesim kjørt). Rutenettets beste FH-dato er R15 i main og R14 med grenen; FH15-kjøringen finner
  samme B, så main-tabellen med felles FH15 brukes.
- 09:07–09:20: Claude leste tallene, skrev `claude/kritikk.md`, `codex/oppdrag-2.md` og `claude/frys_prognose.py` (tom til beslutningen).
- Ventetimer: løkke på klokkeslett til 13:59 UTC, deretter `task --write --resume-last` med `oppdrag-2.md`.
- 11:51–12:19: Simen spurte hvorfor Codex går tom hver runde. Codex' øktlogg: oppdrag 1 brukte 2,54 mill. input-tokens i 31 verktøykall
  (R13: 2,2 og 2,1 mill.), mest fordi Codex leste ca. 220 000 tegn (motorkode, gw13-filer) som så ble sendt på nytt i hvert kall.
  Simen sa ja til slankere oppdrag fra R15 (ny seksjon «Codex-oppdrag» i `RUTINE.md`).
- 12:30–12:40: Simen sa ja til å bruke det også i R14. Ventetimeren med `--resume-last` stoppet; `codex/oppdrag-2.md` skrevet om
  som selvstendig oppdrag med `<budget>`-regler; prisreserven regnes som Free Hit nå med bank 1,4 og 1,1. Ny ventetimer til 13:59 UTC,
  deretter `task --fresh --write` med `oppdrag-2.md`.
- 13:59–14:06: Codex oppdrag 2 i ny tråd. `kontroll.md` ferdig; prisreserver med bank 1,4 og 1,1 (grenens motor avviste bankendringen
  mot `picks_gw13.json`, så Codex brukte syntetiske kopier av ukedata med endret `entry_history.bank`), og en benktest med grenens
  `lag.select`. Ingen motor- eller originaldatafil endret (`codex/samsvar.json`).
  **Forbruk:** 1,85 mill. input-tokens i 30 verktøykall, uten å nå grensen (oppdrag 1: 2,54 mill. i 31 kall, nådde grensen).
  Mest gikk til leting etter AGENTS.md, mappelister, starten av egne skript og grenkode etter at bankoppsettet ble avvist.
  RUTINE-reglene er strammet inn tilsvarende (commit `fc437d0`).
- 14:07–14:19: Claude leste kontrollen, skrev `beslutning.md`, fylte og kjørte `claude/frys_prognose.py` (`shasum -c` OK) og
  oppdaterte sesongplanen i `RUTINE.md`.

## Merknader

- `codex/pris_bank14/syntetisk_uke/` og `codex/pris_bank11/syntetisk_uke/` (kopier av ukedata med rå element-summary, ca. 9 MB hver)
  committes ikke; de ligger bare lokalt. Endringen mot originaldataene står i hver variants `testgrunnlag.json`.

- Free Hit nå (grenen `claude/xenodochial-swartz-6de304`) er ikke flettet; Simen har ikke sagt ja. FH14 regnes som tilleggsberegning
  med grenens motor i dens arbeidskopi, uten å endre `main`. Den offisielle tabellen er main-motoren (FH R15–R19).
