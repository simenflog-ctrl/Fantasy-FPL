#!/usr/bin/env python3
"""Ukemotoren fra kommandolinjen. Se README.md.

    python samarbeid/motor/kjor.py samarbeid/gwNN --frys      # kopier repoets poengfiler til gwNN/motor/input/
    python samarbeid/motor/kjor.py samarbeid/gwNN             # hele kjøringen
    python samarbeid/motor/kjor.py samarbeid/gwNN --bare-poeng

Leser gwNN/motor/oppsett.json og gwNN/data/. Skriver bare i gwNN/motor/ (eller --ut). Ingen nett.
Motoren skriver tall, ikke anbefalinger.
"""
import argparse
import hashlib
import shutil
import sys
import time
from pathlib import Path

HER = Path(__file__).resolve().parent
sys.path.insert(0, str(HER))

import numpy as np  # noqa: E402

import chips as chipanalyse  # noqa: E402
import poeng  # noqa: E402
import skadesim  # noqa: E402
from motor import CHIPNAVN, Motor  # noqa: E402
from uke import KINDS, Uke, heltall, les_json, skriv_csv, skriv_json, vindu_slutt  # noqa: E402

FRYSES = ['player_matches.csv', 'expected_points.csv']


def frys(uke_mappe):
    """Kopier repoets data/derived-filer til gwNN/motor/input/. Nekter å overskrive.

    Kilden er repoet ukemappen ligger i (gwNN/../..), ikke repoet motoren kjøres fra, slik at en motor fra en annen
    arbeidskopi ikke fryser gamle filer.
    """
    kilde = uke_mappe.parents[1] / 'data' / 'derived'
    mal = uke_mappe / 'motor' / 'input'
    for fn in FRYSES:
        if not (kilde / fn).exists():
            raise SystemExit('Finner ikke %s' % (kilde / fn))
        if (mal / fn).exists():
            raise SystemExit('Finnes allerede, overskriver ikke: ' + str(mal / fn))
    mal.mkdir(parents=True, exist_ok=True)
    for fn in FRYSES:
        shutil.copy2(kilde / fn, mal / fn)
        print('Frosset', mal / fn)


def kontroller_oppsett(o, uke_mappe=None):
    """Stopp med en tydelig feilmelding på oppsett motoren ellers ville regnet feil på uten å si fra.

    Funnet av Codex i kontrollene 19. og 21. november: ukjente chips, felles BB/FH utenfor vinduet eller i samme runde,
    horisont over chipvinduet, en oppgitt overstyringsfil som ikke finnes, `fh_start` uten tilgjengelig Free Hit (F1),
    og gratisbytter, FT-følsomhet eller vekt som ikke er lovlige tall (F2; 1,9 gratisbytter ble før regnet som 1).
    Free Hit i inneværende runde er lovlig fra 1. desember (egen plan, se README), men ikke som felles FH-runde
    for alle alternativene, og ikke med 0 gratisbytter. Det samme gjelder Wildcard i inneværende runde (fra 1. januar 2027).
    Høyst én chip per runde, også i `chips` for egne alternativer.
    """
    feil = ['mangler «%s»' % k for k in ('runde', 'gratisbytter') if k not in o]
    if feil:
        raise ValueError('Feil i oppsett.json: ' + '; '.join(feil))
    runde = heltall(o['runde'])
    if runde is None or not 1 <= runde <= 38:
        raise ValueError('Feil i oppsett.json: runde må være et heltall 1-38, ikke %r' % (o['runde'],))
    vindu = vindu_slutt(runde)
    ft = heltall(o['gratisbytter'])
    if ft is None or not 0 <= ft <= 5:
        feil.append('gratisbytter må være et heltall 0-5, ikke %r' % (o['gratisbytter'],))
    for v in o.get('ft_folsomhet') or []:
        if heltall(v) is None or not 0 <= heltall(v) <= 5:
            feil.append('ft_folsomhet: %r er ikke et heltall 0-5' % (v,))
    vekt = o.get('vekt_codex', .5)
    try:
        vekt_ok = bool(np.isfinite(float(vekt)) and 0 <= float(vekt) <= 1) and not isinstance(vekt, bool)
    except (TypeError, ValueError):
        vekt_ok = False
    if not vekt_ok:
        feil.append('vekt_codex må være et tall i [0, 1], ikke %r' % (vekt,))
    for p in o.get('behold') or []:
        if heltall(p) is None or heltall(p) <= 0:
            feil.append('behold: %r er ikke en spiller-ID' % (p,))
    if heltall(o.get('maks_bytter', 4)) is None or heltall(o.get('maks_bytter', 4)) < 0:
        feil.append('maks_bytter må være et heltall >= 0')
    h = o.get('horisont_til')
    if h is not None and (heltall(h) is None or not runde <= heltall(h) <= vindu):
        feil.append('horisont_til %s må ligge i %d-%d (chipvinduet slutter i runde %d)' % (h, runde, vindu, vindu))
    slutt = heltall(h) if h is not None and heltall(h) is not None else min(runde + 9, vindu)
    chips = o.get('chips') or {}
    andre = sorted(set(chips) - set(CHIPNAVN))
    if andre:
        feil.append('chips %s støttes ikke; bare %s' % (andre, ', '.join('%s (%s)' % z for z in CHIPNAVN.items())))
    # Chiprundene må ligge i horisonten, ikke bare i chipvinduet: Motor filtrerte før bort runder etter horisonten
    # uten melding (Codex' kontroll 23. nov, F7).
    for c in CHIPNAVN:
        if not isinstance(chips.get(c) or [], list):
            feil.append('chips %s må være en liste med runder (tom liste = ikke tilgjengelig), ikke %r' % (c, chips[c]))
            chips = dict(chips, **{c: []})
        for g in chips.get(c) or []:
            if heltall(g) is None or not runde <= heltall(g) <= min(slutt, vindu):
                feil.append('chips %s: %r er ikke en runde i horisonten %d-%d' % (c, g, runde, min(slutt, vindu)))
        if len(set(chips.get(c) or [])) != len(chips.get(c) or []):
            feil.append('chips %s: samme runde står flere ganger %s' % (c, chips[c]))
    for c in ('FH', 'WC'):
        if runde in (chips.get(c) or []):
            # Free Hit eller Wildcard nå: gratisbyttene står uendret til neste runde, og 0 betyr at byttene alt er gjort i runden.
            if ft == 0:
                feil.append('gratisbytter 0 kan ikke regnes med %s i inneværende runde (%d)' % (CHIPNAVN[c], runde))
            if any(heltall(v) == 0 for v in o.get('ft_folsomhet') or []):
                feil.append('ft_folsomhet: 0 gratisbytter kan ikke regnes med %s i inneværende runde (%d)' % (CHIPNAVN[c], runde))
    fs = o.get('fh_start')
    if fs is not None:
        if heltall(fs) is None or not runde < heltall(fs) <= slutt:
            feil.append('fh_start %r må være en runde etter inneværende og innenfor horisonten (%d-%d)' % (fs, runde + 1, slutt))
        elif 'FH' in chips and heltall(fs) not in chips['FH']:
            feil.append('fh_start %s er ikke blant chips FH %s (Free Hit er ikke tilgjengelig den runden)' % (fs, chips['FH']))
    ss = o.get('skadesim') or {}
    if heltall(ss.get('trekk', 200)) is None or heltall(ss.get('trekk', 200)) < 0:
        feil.append('skadesim trekk må være et heltall >= 0')
    for r in ss.get('rater', [.01, .02]):
        try:
            rate_ok = 0 < float(r) < 1
        except (TypeError, ValueError):
            rate_ok = False
        if not rate_ok:
            feil.append('skadesim rater: %r må ligge mellom 0 og 1' % (r,))
    felles = o.get('felles_chip') or {}
    feil += kontroller_chipdatoer(felles, chips, 'felles_chip')
    for c in ('FH', 'WC'):
        if felles.get(c) is not None and heltall(felles[c]) == runde:
            feil.append('felles_chip %s kan ikke være inneværende runde (%d): planer med bytter nå kan ikke ha %s nå. '
                        '%s nå regnes som eget alternativ (A_%s%d) når runden står i chips %s'
                        % (c, runde, CHIPNAVN[c], CHIPNAVN[c], c, runde, c))
    for a in o.get('alternativer') or []:
        egne = a.get('chips') or {}
        hvem = 'alternativer %s: chips' % a.get('navn')
        if egne and not (chips.get('WC') or chips.get('TC')):
            feil.append('%s kan bare brukes når WC eller TC er tilgjengelig i runden eller senere i horisonten' % hvem)
        feil += kontroller_chipdatoer(egne, chips, hvem)
        if egne.get('FH') is not None and heltall(egne['FH']) == runde and (a.get('ut') or a.get('inn')):
            feil.append('%s: byttene i en Free Hit-runde går tilbake etter runden, så alternativet kan ikke ha både bytter nå og '
                        'Free Hit i runde %d' % (hvem, runde))
    if uke_mappe is not None and o.get('overstyringer') and not (Path(uke_mappe) / o['overstyringer']).exists():
        feil.append('overstyringsfilen %s finnes ikke' % o['overstyringer'])
    if feil:
        raise ValueError('Feil i oppsett.json: ' + '; '.join(feil))


def kontroller_chipdatoer(datoer, chips, hvor):
    """Feilmeldinger for {chip: runde eller None}: ukjente chips, runder som ikke er tilgjengelige, og to chips i samme runde."""
    feil = []
    if set(datoer) - set(CHIPNAVN):
        feil.append('%s kan bare ha %s' % (hvor, ', '.join(CHIPNAVN)))
    satt = [(c, datoer[c]) for c in CHIPNAVN if datoer.get(c) is not None]
    for c, g in satt:
        # WC og TC er ikke tilgjengelige uten å stå i chips; BB og FH er det i hele horisonten når de ikke er nevnt.
        if (c in chips or c in ('WC', 'TC')) and g not in (chips.get(c) or []):
            feil.append('%s %s %s er ikke blant chips %s %s' % (hvor, c, g, c, chips.get(c) or []))
    for i, (c, g) in enumerate(satt):
        for c2, g2 in satt[i + 1:]:
            if g == g2:
                feil.append('%s: %s og %s kan ikke stå i samme runde (%s); høyst én chip per runde'
                            % (hvor, CHIPNAVN[c], CHIPNAVN[c2], g))
    return feil


def kontroller_brukte_chips(o, uke_mappe):
    """Én av hver chip i hvert chipvindu (R1-R19 og R20-R38): stopp hvis `chips` har en chip som alt er brukt i vinduet.

    Leser «chips» i data/entry_history.json når filen finnes. Returnerer en kort tekst til kontroll.json.
    """
    fil = Path(uke_mappe) / 'data' / 'entry_history.json'
    if not fil.exists():
        return 'ikke kontrollert: %s mangler' % fil.name
    runde = int(o['runde'])
    vindu = vindu_slutt(runde)
    navn = {'wildcard': 'WC', 'freehit': 'FH', 'bboost': 'BB', '3xc': 'TC'}
    brukt = {navn.get(r['name'], r['name']): int(r['event']) for r in les_json(fil).get('chips') or []
             if vindu_slutt(r['event']) == vindu and int(r['event']) < runde}
    feil = ['%s (%s) er alt brukt i runde %d, og det er bare én av hver chip i R%d-R%d' % (
            CHIPNAVN[c], c, g, 1 if vindu == 19 else 20, vindu) for c, g in sorted(brukt.items()) if (o.get('chips') or {}).get(c)]
    if feil:
        raise ValueError('Feil i oppsett.json: ' + '; '.join(feil) + '. Sett listen for chipen til []')
    return 'kontrollert mot %s: %s' % (fil.name, ', '.join('%s R%d' % z for z in sorted(brukt.items())) or 'ingen brukt i vinduet')


def kontroller_starttropp(u, uke_mappe, chip='FH'):
    """Free Hit nå forutsetter troppen, salgsverdiene og banken ved starten av runden, for Free Hit-laget går tilbake til
    dem. Er det alt gjort bytter i runden, beskriver `salgspriser.json` og `bank` en annen tropp, og motoren ville regnet
    med feil tropp etter runden; positive gratisbytter beviser ikke at ingen bytter er gjort (Codex' kontroll 1. des, F1).
    Wildcard nå (chip='WC') forutsetter det samme: gratisbyttene som står uendret gjennom runden, er dem fra starten av den.

    Kontrolleres mot `data/picks_gw<runde-1>.json` (troppen og banken ved forrige frist) når filen finnes, og ikke når
    forrige runde var en Free Hit (da viser filen det midlertidige laget). Returnerer en kort tekst til kontroll.json.
    """
    fil = Path(uke_mappe) / 'data' / ('picks_gw%d.json' % (u.g0 - 1))
    if not fil.exists():
        return 'ikke kontrollert: %s mangler' % fil.name
    pk = les_json(fil)
    if pk.get('active_chip') == 'freehit':
        return 'ikke kontrollert: Free Hit i runde %d' % (u.g0 - 1)
    feil = []
    if {int(x['element']) for x in pk['picks']} != set(u.orig):
        feil.append('troppen i salgspriser.json er ikke troppen ved forrige frist')
    bank = (pk.get('entry_history') or {}).get('bank')
    if bank is not None and int(bank) != u.bank:
        feil.append('banken %.1f er ikke banken ved forrige frist (%.1f)' % (u.bank / 10, int(bank) / 10))
    if feil and chip == 'WC':
        raise ValueError('Wildcard i inneværende runde (%d) forutsetter troppen, banken og gratisbyttene ved starten av runden, '
                         'men %s (%s). Bruk tallene fra forrige frist (byttene i runden blir en del av Wildcarden), eller ta '
                         'runden ut av chips WC.' % (u.g0, ' og '.join(feil), fil.name))
    if feil:
        raise ValueError('Free Hit i inneværende runde (%d) forutsetter troppen og banken ved starten av runden, men %s '
                         '(%s). Byttene i en Free Hit-runde går tilbake til troppen ved forrige frist, så motoren ville '
                         'regnet med feil tropp etter runden. Ta runden ut av chips FH, eller regn med troppen og banken '
                         'ved forrige frist.' % (u.g0, ' og '.join(feil), fil.name))
    return 'kontrollert mot ' + fil.name


def egen_tropp(m, a):
    """Troppen etter byttene i et eget alternativ. Er den ikke lovlig, stoppes kjøringen med alle grunnene (en egen Wildcard-tropp
    har gjerne ti bytter, og da er det lett å bomme på en posisjon eller en klubb)."""
    u = m.u
    ut, inn = {u.finn(x, m.ORIG) for x in a.get('ut') or []}, {u.finn(x) for x in a.get('inn') or []}
    eid = set(int(i) for i in m.ORIG)
    s = (eid - ut) | inn
    feil = []
    if ut - eid:
        feil.append('selger %s, som ikke er i troppen' % u.navn(sorted(ut - eid)))
    if inn & eid:
        feil.append('kjøper %s, som alt er i troppen' % u.navn(sorted(inn & eid)))
    antall = [sum(1 for i in s if m.POS[i] == k) for k in (1, 2, 3, 4)]
    if antall != [2, 5, 5, 3]:
        feil.append('troppen får %d/%d/%d/%d keepere/forsvar/midtbane/angrep, ikke 2/5/5/3' % tuple(antall))
    for t in sorted({int(m.TEAM[i]) for i in s}):
        fra = [i for i in sorted(s) if m.TEAM[i] == t]
        if len(fra) > 3:
            feil.append('%d spillere fra %s (%s), høyst 3' % (len(fra), u.T[t], u.navn(fra)))
    kost = sum(int(m.SALES[i]) for i in s)          # egne til salgsverdi, andre til nåpris
    if kost > u.budsjett:
        feil.append('koster %.1f, men salgsverdi + bank er %.1f' % (kost / 10, u.budsjett / 10))
    if feil:
        raise ValueError('Alternativet «%s» er ikke lovlig: %s' % (a['navn'], '; '.join(feil)))
    return m.tropp_etter(a.get('ut') or [], a.get('inn') or [])


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def tall(o):
    """json-hjelper for numpy-typer."""
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, np.ndarray):
        return o.tolist()
    raise TypeError(type(o))


def kjor(uke_mappe, ut=None, bare_poeng=False, uten_skadesim=False, oppsett=None, logg=print):
    """Hele ukekjøringen. Returnerer dict med resultatene (samme som skrives til fil)."""
    start = time.time()
    uke_mappe = Path(uke_mappe).resolve()
    ut = Path(ut).resolve() if ut else uke_mappe / 'motor'
    ut.mkdir(parents=True, exist_ok=True)
    o = oppsett or les_json(uke_mappe / 'motor' / 'oppsett.json')
    kontroller_oppsett(o, uke_mappe)
    brukte_chips = kontroller_brukte_chips(o, uke_mappe)
    runde = int(o['runde'])
    slutt = int(o.get('horisont_til') or min(runde + 9, 19 if runde <= 19 else 38))
    bank = None if o.get('bank') is None else round(10 * float(o['bank']))
    inn = uke_mappe / o.get('input_mappe', 'motor/input')
    u = Uke.fra_mappe(uke_mappe, runde, slutt, bank=bank, sesong=o.get('sesong'), input_mappe=inn)
    u.kontroller_input()
    u.kontroller_tropp()
    chips = o.get('chips') or {}
    naa = [c for c in ('FH', 'WC') if runde in (chips.get(c) or [])]
    starttropp = kontroller_starttropp(u, uke_mappe, naa[0]) if naa else None

    # 1. Minutter og spillerpoeng
    tabell = o.get('minuttabell')
    over = o.get('overstyringer', 'claude/minutter_overstyring.csv')
    over = uke_mappe / over if over and (uke_mappe / over).exists() else None
    md, retur = poeng.lag_minutter(u, overstyringer=over, minuttabell=uke_mappe / tabell if tabell else None)
    pr = poeng.prognose(u, md, retur)
    poeng.skriv_minutter(u, md, ut / 'minutter.csv', retur)
    vekt = float(o.get('vekt_codex', .5))
    g0 = u.g0
    skriv_csv(ut / 'spillerpoeng.csv', [dict(
        id=p, navn=u.E[p]['web_name'], lag=u.T[u.E[p]['team']], pos=KINDS[u.E[p]['element_type']],
        pris=u.E[p]['now_cost'] / 10, gw=g, kamper=len(u.kamper.get((g, u.E[p]['team']), [])), p_start=md[p, g][0],
        forventede_min=md[p, g][1], p_spiller=round(pr.PP[u.ix[p], g - g0], 6),
        codex=round(pr.XP[u.ix[p], g - g0], 6), repo_hybrid=round(pr.REPO[u.ix[p], g - g0], 6),
        blend=round(vekt * pr.XP[u.ix[p], g - g0] + (1 - vekt) * pr.REPO[u.ix[p], g - g0], 6))
        for p in u.ids for g in u.GWS])
    skriv_csv(ut / 'lagstyrke.csv', [dict(lag=u.T[t], xG=v[0], xGA=v[1], kamper=v[2], angrep=pr.strength[t][0],
                                          forsvar=pr.strength[t][1]) for t, v in sorted(pr.tm.items())])
    doble = sorted({g for (g, t), k in u.kamper.items() if g in u.GWS and len(k) > 1})
    blanke = sorted({g for g in u.GWS for t in u.T if not u.kamper.get((g, t))})
    kontroll = dict(runde=runde, horisont_til=slutt, spillere=u.N, bank=u.bank / 10, budsjett=u.budsjett / 10,
                    gratisbytter=o['gratisbytter'], vekt_codex=vekt, repo_runder=pr.repo_runder,
                    repo_rader_uten_bruk=pr.repo_mangler, kjopsunivers=len(pr.UI), ute=len(pr.blocked),
                    overstyringsfil=str(over) if over else None, minuttabell=tabell, retur_fra_fravaer=len(retur),
                    dobbeltrunder=doble, blanke_runder=blanke,
                    inndata_sha256={fn: sha(inn / fn) for fn in FRYSES})
    logg('Spillerpoeng ferdig: %d spillere, runde %d-%d. Doble: %s. Blanke: %s.' % (u.N, runde, slutt, doble, blanke))
    if bare_poeng:
        kontroll['status'] = 'OK (bare poeng)'
        skriv_json(ut / 'kontroll.json', kontroll)
        return dict(uke=u, prognose=pr, kontroll=kontroll)

    # 2. Standardanalyse: søk, rutenett, A-D, E, F, G
    m = Motor(u, pr, ft=o['gratisbytter'], vekt=vekt, bb_runder=chips.get('BB'), fh_runder=chips.get('FH'),
              fh_start=o.get('fh_start'), tmp=ut, behold=o.get('behold'), wc_runder=chips.get('WC'), tc_runder=chips.get('TC'))
    res = m.standardanalyse(maks_bytter=int(o.get('maks_bytter', 4)), logg=logg)
    skriv_csv(ut / 'alternativer.csv', res['alternativer'])
    skriv_csv(ut / 'byttesok.csv', res['byttesok'])
    skriv_csv(ut / 'chiprutenett.csv', res['rutenett'])
    skriv_csv(ut / 'kapteiner.csv', res['kapteiner'])
    logg('Standardanalyse ferdig etter %.0f s: valg %s, BB %s, FH %s' % (time.time() - start, res['valg'], res['bb'], res['fh']))

    # 3. Felles chipdatoer: rull, søkets beste og Claudes egne alternativer på nøyaktig samme vilkår.
    #    Free Hit nå (inneværende runde i chips FH) er et eget alternativ, A_FH<runde>: dagens tropp med eget lag i
    #    runden og de samme gratisbyttene videre, på samme BB-runde som de andre (se Motor.chipdatoer).
    #    Wildcard nå (A_WC<runde>) er det samme for Wildcard: rundens bytter er frie. Er WC eller TC tilgjengelig, velger
    #    chips.py de felles datoene for alle fire chipsene, og skriver chipvalg.csv, chipkalender.csv og trippel_kaptein.csv.
    felles = o.get('felles_chip') or {}
    tropper = {m.etikett(n): s for n, s in res['valgt'].items()}
    egne_chips = {}
    if m.FH_NAA:
        tropper[m.FH_NAA] = m.ORIG.copy()
        egne_chips[m.FH_NAA] = dict(FH=m.g0)
    ka = None
    if m.wc_runder or m.tc_runder:
        ka = chipanalyse.analyser(m, res, felles, logg)
        for k, s in ka['wc_naa'].items():
            tropper[k], egne_chips[k] = s, dict(WC=m.g0)
        # Beste bytter nå når Wildcarden venter til den felles runden, hvis de ikke alt er blant A-D4.
        plan = ka['felles_plan']['celle']
        if not any(np.array_equal(plan['tropp'], s) for s in tropper.values()):
            tropper['%s_foer_WC%s' % (plan['handling'], plan['WC'])] = plan['tropp']
        if ka['felles']['WC'] is not None:    # Wildcarden spart til etter horisonten: beste handling nå på de samme datoene ellers
            plan = ka['kalender'].beste(dict(ka['felles'], WC=None))['celle']
            navn = plan['handling'] + '_uten_WC'
            tropper[navn], egne_chips[navn] = plan['tropp'], dict(WC=None)
    for a in o.get('alternativer', []):
        assert a['navn'] not in tropper, 'Alternativnavn i bruk: ' + a['navn']
        tropper[a['navn']] = egen_tropp(m, a)
        if a.get('chips'):
            egne_chips[a['navn']] = {c: None if g is None else int(g) for c, g in a['chips'].items()}
    if ka:
        bb, fh = ka['felles']['BB'], ka['felles']['FH']
        kal = {k: chipanalyse.datoer(ka['kalender'], s, egne_chips.get(k, {}), ka['felles']) for k, s in tropper.items()}
        bbs, fhs, wcs, tcs = ({k: kal[k][c] for k in tropper} for c in ('BB', 'FH', 'WC', 'TC'))
    else:
        bb, fh = felles.get('BB', res['bb']), felles.get('FH', res['fh'])
        bbs, fhs = m.chipdatoer(tropper, bb, fh, res['fh_naa'])
        wcs = tcs = None
    planer, rader = m.faste_planer(tropper, bbs, fhs, wc=wcs, tc=tcs)
    skriv_csv(ut / 'alternativer_felles.csv', rader)
    egne = [a['navn'] for a in o.get('alternativer', []) if not a.get('chips')]
    if egne:      # hvert eget alternativ med alle lovlige chipdatoer, ikke bare de felles (Codex' kontroll, F11)
        skriv_csv(ut / 'chiprutenett_egne.csv', m.rutenett_for({k: tropper[k] for k in egne}))
    if o.get('ft_folsomhet'):
        skriv_csv(ut / 'ft_folsomhet.csv', m.ft_folsomhet(tropper, bbs, fhs, o['ft_folsomhet'], wcs, tcs))
    if ka:
        valg = chipanalyse.chipvalg(ka['kalender'], ka['felles'])
        skriv_csv(ut / 'chipvalg.csv', valg)
        skriv_csv(ut / 'chipkalender.csv', chipanalyse.kalenderrader(ka['kalender']))
        if m.tc_runder:
            skriv_csv(ut / 'trippel_kaptein.csv', chipanalyse.trippeltabell(m, planer, kal))
        if ka['sok']:
            skriv_csv(ut / 'byttesok_wc.csv', ka['sok'])
        for k in ka['wc_naa']:
            kap = m.kapteintabell(planer[k], bbs[k])
            for z in kap:
                del z['_delta']
            skriv_csv(ut / ('kapteiner_%s.csv' % k), kap)
    if m.FH_NAA:  # kaptein og vise for Free Hit-laget nå, som kapteiner.csv for den valgte planen
        kap = m.kapteintabell(planer[m.FH_NAA], bbs[m.FH_NAA])
        for k in kap:
            del k['_delta']
        skriv_csv(ut / 'kapteiner_fh_naa.csv', kap)
    (ut / 'planer.json').write_text(__import__('json').dumps(
        dict(valg=res['valg'], BB=res['bb'], FH=res['fh'], FH_beste=res['fh_beste'], FH_naa=m.FH_NAA,
             hoved=res['planer'], FH_planer=res['fh_planer'], kollisjon=res['kollisjon'],
             felles=dict(BB=bb, FH=fh, chipdatoer=kal if ka else {k: dict(BB=bbs[k], FH=fhs[k]) for k in tropper},
                         planer=planer, **({'WC': ka['felles']['WC'], 'TC': ka['felles']['TC']} if ka else {}))),
        ensure_ascii=False, indent=1, default=tall))
    sjekk = list(res['planer'].values()) + list(res['fh_planer'].values()) + list(planer.values())
    avvik = max(m.kontroller_bane(p) for p in sjekk)
    assert avvik < 1e-6, 'Planene kan ikke regnes på nytt fra spillerpoeng og vekter'
    kontroll.update(valg=res['valg'], BB=res['bb'], FH=res['fh'], FH_rutenett_beste=res['fh_beste'],
                    FH_naa=dict(navn=m.FH_NAA, runde=m.g0, BB=bbs[m.FH_NAA], starttropp=starttropp,
                                kjopsunivers=len(m.UI_NAA)) if m.FH_NAA else None,
                    felles_BB=bb, felles_FH=fh, alternativer=list(tropper), behold=list(o.get('behold') or []),
                    maks_avvik_gjenregning=avvik)
    if ka:
        beste = max(rader, key=lambda r: r['blend_horisont'])
        kontroll.update(
            felles_WC=ka['felles']['WC'], felles_TC=ka['felles']['TC'], felles_beste=beste['alternativ'],
            WC_naa=dict(alternativer=list(ka['wc_naa']), starttropp=starttropp) if ka['wc_naa'] else None,
            brukte_chips=brukte_chips, chipgevinst=chipanalyse.sammendrag(valg, m.g0),
            merknad='BB, FH, FH_rutenett_beste og valg gjelder planer uten WC og TC (alternativer.csv og chiprutenett.csv). '
                    'felles_* er datoene i alternativer_felles.csv. Horisonten slutter i runde %d, og en chip som er spart da, har '
                    'ingen verdi i tallene: se «%s» i chipvalg.csv.' % (slutt, chipanalyse.IKKE_BRUKT))
        for c, g in kontroll['chipgevinst'].items():
            logg('%s mot ikke brukt i horisonten: nå %s, beste senere runde %s %s' % (
                CHIPNAVN[c], g['gevinst_naa'], g['beste_senere'], g['gevinst_beste_senere']))

    # 4. Paret skadesimulering på de samme troppene og chipdatoene. Uten tilgjengelig Bench Boost sammenlignes totalene
    #    uten BB; før 21. nov ble simuleringen da hoppet over uten melding (Codex' kontroll, F6).
    ss = o.get('skadesim', {})
    n_trekk = int(ss.get('trekk', 200))
    if uten_skadesim or n_trekk == 0:
        kontroll['skadesim'] = 'ikke kjørt (%s)' % ('--uten-skadesim' if uten_skadesim else 'trekk: 0 i oppsettet')
        logg('Skadesimuleringen er ikke kjørt: ' + kontroll['skadesim'])
    else:
        trekk, sim, par = skadesim.simuler(m, tropper, bbs, fhs, rater=tuple(ss.get('rater', [.01, .02])),
                                           trekk=n_trekk, fro=int(ss.get('fro', 7089878)), logg=logg, wc=wcs, tc=tcs)
        skriv_csv(ut / 'skadetrekk.csv', trekk)
        skriv_csv(ut / 'skadesim.csv', sim)
        skriv_csv(ut / 'parvise.csv', par)
        kontroll['skadesim'] = dict(trekk=n_trekk, rater=ss.get('rater', [.01, .02]), BB=bb, FH=fh)
        if m.FH_NAA:
            kontroll['skadesim']['FH_naa'] = dict(BB=bbs[m.FH_NAA], FH=m.g0)
        if ka:
            kontroll['skadesim'].update(WC=ka['felles']['WC'], TC=ka['felles']['TC'])
    for f in ut.glob('*-pulp.*'):           # rester etter heltallsløseren
        f.unlink()
    kontroll.update(status='OK', sekunder=round(time.time() - start, 1))
    skriv_json(ut / 'kontroll.json', kontroll)
    logg('FERDIG etter %.0f s. Filer i %s' % (time.time() - start, ut))
    return dict(uke=u, prognose=pr, motor=m, standard=res, planer=planer, felles=rader, kontroll=kontroll)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('uke', help='ukemappe, f.eks. samarbeid/gw11')
    ap.add_argument('--frys', action='store_true', help='kopier data/derived-filene til gwNN/motor/input/ og avslutt')
    ap.add_argument('--bare-poeng', action='store_true', help='bare minutter og spillerpoeng (sekunder)')
    ap.add_argument('--uten-skadesim', action='store_true', help='hopp over skadesimuleringen (sparer flere minutter)')
    ap.add_argument('--ut', help='utmappe (standard: gwNN/motor)')
    a = ap.parse_args()
    if a.frys:
        return frys(Path(a.uke).resolve())
    try:
        kjor(a.uke, ut=a.ut, bare_poeng=a.bare_poeng, uten_skadesim=a.uten_skadesim)
    except ValueError as e:
        raise SystemExit(str(e))


if __name__ == '__main__':
    main()
