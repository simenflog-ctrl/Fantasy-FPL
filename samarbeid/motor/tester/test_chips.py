"""Chipkalenderen (chips.py) og hele kjøringen med alle fire chipsene: høyst én chip per runde, «ikke brukt» som eget alternativ,
samme datoer i sammenligningene, og ingen endring i tallene for planer uten Wildcard og Triple Captain.
"""
import csv
import itertools
import json

import numpy as np
import pytest

import chips
import kjor
import poeng
import skadesim
import syntetisk
from conftest import MOTOR
from motor import Motor
from syntetisk import skriv_uke
from test_wc import regnskap
from uke import les_csv, les_json

STILLE = dict(logg=lambda s: None)
ALLE = [6, 7, 8, 9]
GYLDIG = les_json(MOTOR / 'tester' / 'gw10_oppsett.json')


def med(**endring):
    o = json.loads(json.dumps(GYLDIG))
    o.update(endring)
    return o


@pytest.fixture(scope='module')
def liga():
    u = syntetisk.bygg()
    md, retur = poeng.lag_minutter(u)
    return u, poeng.prognose(u, md, retur)


@pytest.fixture(scope='module')
def analyse(liga):
    """(motor, standardanalyse, chipanalyse) med alle chipsene i R6-R9 og høyst ett bytte nå."""
    u, pr = liga
    m = Motor(u, pr, ft=2, bb_runder=ALLE, fh_runder=ALLE, fh_start=8, wc_runder=ALLE, tc_runder=ALLE)
    res = m.standardanalyse(maks_bytter=1, **STILLE)
    return m, res, chips.analyser(m, res, **STILLE)


# ------------------------------------------------------------------ kalenderen

def test_kalenderen_er_beste_av_alle_lovlige_planer(analyse):
    """Rett fram: gå gjennom alle planer og alle par av BB og TC, og sammenlign med `Kalender.beste` for alle krav på én chip, og
    for par av krav. Høyst én chip per runde i hver plan."""
    m, res, ka = analyse
    K = ka['kalender']
    planer = []
    for c in K.celler:
        p = m.bane(c['tropp'], fh=c['FH'], wc=c['WC'])
        for bb, tc in itertools.product(ALLE + [None], repeat=2):
            satt = [g for g in (c['WC'], c['FH'], bb, tc) if g is not None]
            if len(satt) == len(set(satt)):
                planer.append((dict(WC=c['WC'], FH=c['FH'], BB=bb, TC=tc), float(m.bland(m.total(p, bb, tc))), c['handling']))
    # Alle lovlige kalendere er med, og bare dem: Wildcard nå er egen handling, og Free Hit nå går bare uten bytter nå.
    lovlige = {(h, wc, fh, bb, tc) for h, wc, fh, bb, tc in itertools.product(('A', 'B', 'A_WC6'), *[ALLE + [None]] * 4)
               if len({g for g in (wc, fh, bb, tc) if g}) == sum(g is not None for g in (wc, fh, bb, tc))
               and (h == 'A_WC6') == (wc == 6) and (fh != 6 or h == 'A')}
    assert {(h, d['WC'], d['FH'], d['BB'], d['TC']) for d, _, h in planer} == lovlige and len(planer) == len(lovlige) == 350
    krav = [{}] + [{c: g} for c in chips.CHIPS for g in ALLE + [None]]
    krav += [{c: g, d: h} for c, d in itertools.combinations(chips.CHIPS, 2) for g in ALLE + [None] for h in ALLE + [None]]
    for k in krav:
        riktig = [v for d, v, _ in planer if all(d[c] == g for c, g in k.items())]
        r = K.beste(k)
        if not riktig:
            assert r is None, k
            continue
        assert r['blend'] == pytest.approx(max(riktig), abs=1e-9), k
        assert float(m.bland(r['sum'])) == pytest.approx(r['blend'], abs=1e-9)
        satt = [r[c] for c in chips.CHIPS if r[c] is not None]
        assert len(satt) == len(set(satt)) and all(r[c] == g for c, g in k.items())


def test_chipvalg_har_alle_runder_og_ikke_brukt(analyse):
    m, res, ka = analyse
    felles = ka['felles']
    rader = chips.chipvalg(ka['kalender'], felles)
    assert felles['WC'] != 6 and felles['FH'] != 6           # Wildcard nå og Free Hit nå er egne alternativer
    for gruppe, chip in itertools.product(('felles', 'beste'), chips.CHIPS):
        r = [x for x in rader if x['sammenligning'] == gruppe and x['chip'] == chip]
        assert [x['runde'] for x in r] == ALLE + ['ikke brukt'], (gruppe, chip)
        uten = r[-1]
        assert uten[chip] == '' and uten['gevinst_blend'] == 0 and uten['runder_teller'] == 0
        for x in r[:-1]:
            assert x[chip] == x['runde']
            for k in ('codex', 'repo_hybrid', 'blend'):
                assert x['gevinst_' + k] == pytest.approx(x[k] - uten[k], abs=1e-12)
            satt = [x[c] for c in chips.CHIPS if x[c] != '']
            assert len(satt) == len(set(satt))
            if gruppe == 'felles':       # samme datoer for de andre chipsene, bortsett fra dem som er meldt flyttet
                flyttet = x['flyttet'].split()
                assert flyttet == [c for c in chips.CHIPS if c != chip and felles[c] == x['runde']]
                assert all(x[c] == chips.tom(felles[c]) for c in chips.CHIPS if c != chip and c not in flyttet)
        if gruppe == 'beste' and chip in ('BB', 'TC'):       # en ledig runde finnes alltid, og BB og TC kan ikke gi minus der
            assert max(x['gevinst_blend'] for x in r) >= 0
        if chip == 'WC':
            assert [x['handling'] for x in r][0] == 'A_WC6' and [x['runder_teller'] for x in r] == [4, 3, 2, 1, 0]
    s = chips.sammendrag(rader, 6)
    assert set(s) == set(chips.CHIPS) and all(v['beste_senere'] in (7, 8, 9) for v in s.values())


def test_felles_datoer_og_egne_chips(analyse):
    """Hvert alternativ står på de felles datoene; egne chips går foran, og en dato som kolliderer, flyttes for det alternativet."""
    m, res, ka = analyse
    K, felles = ka['kalender'], dict(WC=8, FH=7, BB=9, TC=6)
    assert chips.datoer(K, m.ORIG, {}, felles) == felles
    wc = chips.datoer(K, ka['wc_naa']['A_WC6'], {'WC': 6}, felles)
    assert (wc['WC'], wc['FH'], wc['BB']) == (6, 7, 9) and wc['TC'] == 8          # TC 6 er opptatt; bare R8 er ledig
    fh = chips.datoer(K, m.ORIG, {'FH': 6}, felles)
    assert (fh['FH'], fh['WC'], fh['BB'], fh['TC']) == (6, 8, 9, 7)
    uten = chips.datoer(K, m.ORIG, {'TC': None, 'WC': None}, felles)
    assert uten == dict(WC=None, FH=7, BB=9, TC=None)
    flytt = chips.datoer(K, m.ORIG, {'BB': 8}, felles)          # BB tar den felles Wildcard-runden
    assert flytt['BB'] == 8 and flytt['FH'] == 7 and flytt['TC'] == 6 and flytt['WC'] in (9, None)
    with pytest.raises(ValueError, match='ikke lovlige sammen'):
        chips.datoer(K, m.ORIG, {'BB': 8, 'TC': 8}, felles)


def test_planer_uten_wc_og_tc_er_uendret(liga, analyse):
    """Å gjøre Wildcard og Triple Captain tilgjengelig endrer ingen tall for de andre planene: søket, rutenettet, A-G og kapteinene."""
    u, pr = liga
    m, res, _ = analyse
    uten = Motor(u, pr, ft=2, bb_runder=ALLE, fh_runder=ALLE, fh_start=8).standardanalyse(maks_bytter=1, **STILLE)
    for k in ('byttesok', 'rutenett', 'kapteiner', 'fh', 'fh_beste', 'valg', 'bb'):
        assert res[k] == uten[k], k
    assert len(res['alternativer']) == len(uten['alternativer'])
    for a, b in zip(res['alternativer'], uten['alternativer']):
        assert a['WC'] == a['TC'] == '' and {k: v for k, v in a.items() if k not in ('WC', 'TC')} == b


def test_bare_triple_captain_eller_bare_wildcard(liga):
    """Som senere på våren, når noen chips er brukt: tom liste gir ingen rader for chipen, og resten regnes som før."""
    u, pr = liga
    m = Motor(u, pr, ft=1, bb_runder=[], fh_runder=[], tc_runder=[6, 8])
    res = m.standardanalyse(maks_bytter=0, **STILLE)
    ka = chips.analyser(m, res, **STILLE)
    assert ka['wc_naa'] == {} and ka['sok'] == [] and ka['felles']['TC'] in (6, 8)
    assert {(r['chip'], r['runde']) for r in chips.chipvalg(ka['kalender'], ka['felles'])} == {('TC', 6), ('TC', 8), ('TC', 'ikke brukt')}
    m = Motor(u, pr, ft=1, bb_runder=[], fh_runder=[], wc_runder=[6])          # bare nå igjen, som i runde 38
    ka = chips.analyser(m, m.standardanalyse(maks_bytter=0, **STILLE), **STILLE)
    assert ka['felles'] == dict(WC=None, FH=None, BB=None, TC=None) and list(ka['wc_naa']) == ['A_WC6']
    assert [r['runde'] for r in chips.chipvalg(ka['kalender'], ka['felles'])] == [6, 'ikke brukt'] * 2


# ------------------------------------------------------------------ oppsettet

WC_TC = {'BB': [12], 'FH': [13, 16], 'WC': [10, 11, 14], 'TC': [10, 12, 15]}


@pytest.mark.parametrize('o', [
    med(chips=WC_TC),
    med(chips=WC_TC, felles_chip={'WC': 14, 'TC': 15, 'BB': 12, 'FH': 13}),
    med(chips=WC_TC, felles_chip={'WC': None, 'TC': None}),
    med(chips=WC_TC, alternativer=[dict(navn='x', ut=[1], inn=[2], chips={'WC': 10, 'TC': 12, 'BB': None})]),
    med(chips={'TC': [10]}, felles_chip={}),
])
def test_oppsett_med_wc_og_tc_godtas(o):
    kjor.kontroller_oppsett(o)


@pytest.mark.parametrize('o, tekst', [
    (med(chips=dict(WC_TC, MC=[12])), 'støttes ikke'),
    (med(chips=dict(WC_TC, WC=14)), 'må være en liste'),
    (med(chips=dict(WC_TC, WC=[20])), 'chips WC: 20 er ikke en runde i horisonten'),
    (med(chips=dict(WC_TC, TC=[9])), 'chips TC: 9 er ikke en runde i horisonten'),
    (med(chips=dict(WC_TC, TC=[12, 12])), 'flere ganger'),
    (med(chips=WC_TC, gratisbytter=0), 'Wildcard i inneværende runde'),
    (med(chips=WC_TC, ft_folsomhet=[0]), 'Wildcard i inneværende runde'),
    (med(chips=WC_TC, felles_chip={'WC': 10}), 'felles_chip WC kan ikke være inneværende runde'),
    (med(chips=WC_TC, felles_chip={'WC': 12}), 'ikke blant chips WC'),
    (med(chips=WC_TC, felles_chip={'BB': 12, 'TC': 12}), 'Bench Boost og Triple Captain kan ikke stå i samme runde'),
    (med(chips=dict(WC_TC, FH=[13, 14]), fh_start=13, felles_chip={'FH': 14, 'WC': 14}), 'Free Hit kan ikke stå i samme runde'),
    (med(felles_chip={'TC': 12}), 'ikke blant chips TC'),                          # TC er ikke tilgjengelig i oppsettet
    (med(chips=WC_TC, alternativer=[dict(navn='x', chips={'WC': 10, 'TC': 10})]), 'høyst én chip per runde'),
    (med(chips=WC_TC, alternativer=[dict(navn='x', chips={'TC': 13})]), 'alternativer x: chips TC 13 er ikke blant'),
    (med(chips=dict(WC_TC, FH=[10, 13]), fh_start=13, alternativer=[dict(navn='x', ut=[1], inn=[2], chips={'FH': 10})]), 'både bytter nå og'),
    (med(alternativer=[dict(navn='x', chips={'BB': 12})]), 'bare brukes når WC eller TC'),
])
def test_ulovlig_oppsett_med_wc_og_tc_stoppes(o, tekst):
    with pytest.raises(ValueError, match=tekst):
        kjor.kontroller_oppsett(o)


def test_hver_chip_bare_en_gang_i_vinduet(tmp_path):
    """En chip som står som brukt i entry_history i samme chipvindu, kan ikke settes opp igjen. Første halvdels chips teller ikke."""
    (tmp_path / 'data').mkdir()
    fil = tmp_path / 'data' / 'entry_history.json'
    o = dict(runde=23, chips={'WC': [24], 'FH': [25], 'BB': [], 'TC': [23]})
    assert 'mangler' in kjor.kontroller_brukte_chips(o, tmp_path)
    foerste = [dict(name=n, event=g) for n, g in (('3xc', 3), ('wildcard', 9), ('bboost', 11), ('freehit', 14))]
    fil.write_text(json.dumps(dict(chips=foerste)))
    assert 'ingen brukt i vinduet' in kjor.kontroller_brukte_chips(o, tmp_path)
    fil.write_text(json.dumps(dict(chips=foerste + [dict(name='bboost', event=21)])))
    assert 'BB R21' in kjor.kontroller_brukte_chips(o, tmp_path)               # brukt, og listen er tom: greit
    fil.write_text(json.dumps(dict(chips=foerste + [dict(name='3xc', event=20), dict(name='wildcard', event=22)])))
    with pytest.raises(ValueError, match='Triple Captain \\(TC\\) er alt brukt i runde 20.*Wildcard \\(WC\\) er alt brukt i runde 22'):
        kjor.kontroller_brukte_chips(o, tmp_path)
    with pytest.raises(ValueError, match='Free Hit \\(FH\\) er alt brukt i runde 14, og det er bare én av hver chip i R1-R19'):
        kjor.kontroller_brukte_chips(dict(runde=18, chips={'FH': [19]}), tmp_path)


# ------------------------------------------------------------------ hele kjøringen

def test_ulovlig_egen_tropp_stoppes_med_grunnen(analyse):
    """En egen Wildcard-tropp med feil stoppes med alle grunnene, ikke med en tom feilmelding."""
    m = analyse[0]
    lovlig = kjor.egen_tropp(m, dict(navn='x', ut=[3, 28, 84], inn=[4, 74, 55]))
    assert sorted(m.u.ids[i] for i in lovlig) == sorted((set(m.u.orig) - {3, 28, 84}) | {4, 74, 55})
    assert m.uten_bytter(kjor.egen_tropp(m, dict(navn='x', ut=None, inn=None)))
    for a, tekst in [(dict(ut=[3], inn=[55]), '2/4/6/3 keepere'), (dict(ut=[4], inn=[5]), 'selger L1S03, som ikke er i troppen'),
                     (dict(ut=[3], inn=[1]), 'kjøper L1S00, som alt er i troppen'), (dict(ut=[3], inn=[]), '2/4/5/3'),
                     (dict(ut=[33], inn=[4]), '4 spillere fra L1')]:
        with pytest.raises(ValueError, match='Alternativet «egen» er ikke lovlig: .*' + tekst):
            kjor.egen_tropp(m, dict(a, navn='egen'))
    u = syntetisk.bygg(bank=0)                              # ingen penger i banken: tre dyrere spisser koster 0,2 for mye
    uten_bank = Motor(u, poeng.prognose(u, poeng.lag_minutter(u)[0]), ft=1)
    with pytest.raises(ValueError, match='Alternativet «egen» er ikke lovlig: koster 84.9, men salgsverdi . bank er 84.7$'):
        kjor.egen_tropp(uten_bank, dict(navn='egen', ut=[13, 28, 88], inn=[44, 58, 74]))


def test_siste_rundene_i_vinduet(tmp_path):
    """Som R37 og R38: én eller to runder igjen og alle chipsene ubrukt. Høyst én brukes per runde, og regnskapet stemmer."""
    for runde in (9, 8):
        runder = list(range(runde, 10))
        w = skriv_uke(syntetisk.bygg(runde=runde), tmp_path / str(runde))
        res = kjor.kjor(w, oppsett=dict(runde=runde, horisont_til=9, gratisbytter=2, chips={c: runder for c in chips.CHIPS},
                                        maks_bytter=1, skadesim=dict(trekk=0)), **STILLE)
        datoer = les_json(w / 'motor' / 'planer.json')['felles']['chipdatoer']
        felles = {r['alternativ']: r for r in res['felles']}
        assert {'A', 'B', 'A_FH%d' % runde, 'A_WC%d' % runde} <= set(felles)
        for navn, p in res['planer'].items():
            brukt = [g for g in datoer[navn].values() if g is not None]
            assert len(brukt) == len(set(brukt)) == len(runder)          # hver runde har en chip, og ingen har to
            total, _ = regnskap(res['motor'], p, datoer[navn]['BB'], datoer[navn]['TC'])
            assert total == pytest.approx([felles[navn][s + '_horisont'] for s in ('codex', 'repo_hybrid')], abs=1e-9)


def test_kjoring_med_alle_chips(tmp_path):
    """kjor.kjor med WC, FH, BB og TC i alle runder: tabellene, planene spilt på nytt med det uavhengige regnskapet, og
    skadesimuleringen på de samme chipdatoene."""
    u = syntetisk.bygg()
    w = skriv_uke(u, tmp_path / 'uke')
    o = dict(runde=6, horisont_til=9, gratisbytter=2, chips={c: ALLE for c in chips.CHIPS}, fh_start=8, maks_bytter=1, behold=[3],
             alternativer=[dict(navn='Claude_bytte', ut=[3], inn=[4]),
                           dict(navn='Claude_TC', ut=[], inn=[], chips={'TC': 6}),
                           dict(navn='Claude_WC', ut=[3, 28, 84], inn=[4, 74, 55], chips={'WC': 6, 'FH': None})],
             ft_folsomhet=[1, 3], skadesim=dict(trekk=2, rater=[.05]))
    res = kjor.kjor(w, oppsett=o, **STILLE)
    k, m, ut = res['kontroll'], res['motor'], w / 'motor'
    assert k['status'] == 'OK' and k['maks_avvik_gjenregning'] < 1e-6 and 'ikke brukt' in k['merknad']
    felles = {r['alternativ']: r for r in les_csv(ut / 'alternativer_felles.csv')}
    assert {'A', 'B', 'A_FH6', 'A_WC6', 'Claude_bytte', 'Claude_TC', 'Claude_WC'} <= set(felles)
    assert felles['A_WC6']['WC'] == '6' and felles['A_FH6']['FH'] == '6' and felles['Claude_TC']['TC'] == '6'
    assert felles['Claude_WC']['WC'] == '6' and felles['Claude_WC']['FH'] == '' and felles['Claude_WC']['poengtrekk_runde'] == '0'
    assert felles['A']['WC'] == str(chips.tom(k['felles_WC'])) != '6' and k['felles_beste'] in felles
    datoer = les_json(ut / 'planer.json')['felles']['chipdatoer']
    # Wildcarden spart til etter horisonten er eget alternativ i hovedtabellen, på de samme datoene for de andre chipsene.
    uten = [n for n in felles if n.endswith('_uten_WC')]
    assert len(uten) == (k['felles_WC'] is not None) == 1
    assert [felles[uten[0]][c] for c in chips.CHIPS] == [''] + [str(chips.tom(k['felles_' + c])) for c in ('FH', 'BB', 'TC')]
    # Hver plan spilt på nytt etter reglene: samme total som tabellen, i begge poengsett.
    for navn, p in res['planer'].items():
        d = datoer[navn]
        assert {c: str(chips.tom(d[c])) for c in chips.CHIPS} == {c: felles[navn][c] for c in chips.CHIPS}
        total, _ = regnskap(m, p, d['BB'], d['TC'])
        assert total == pytest.approx([float(felles[navn][s + '_horisont']) for s in ('codex', 'repo_hybrid')], abs=1e-9), navn
    # behold: A_WC6 har spiller 3; A_WC6_fri er bare med når den selger ham.
    assert 3 in res['planer']['A_WC6']['rows'][0]['tropp']
    assert 'A_WC6_fri' not in felles or '3' in felles['A_WC6_fri']['ut_id'].split()
    # Chiptabellene
    valg = les_csv(ut / 'chipvalg.csv')
    assert {(r['chip'], r['runde']) for r in valg} == {(c, str(g)) for c in chips.CHIPS for g in ALLE + ['ikke brukt']}
    tc = [r for r in les_csv(ut / 'trippel_kaptein.csv') if r['alternativ'] == 'A']
    assert [r['runde'] for r in tc] == ['6', '7', '8', '9'] and sum(int(r['valgt']) for r in tc) == (felles['A']['TC'] != '')
    assert {r['opptatt_av'] for r in tc} >= {'WC', 'FH', 'BB'} - {c for c in ('WC', 'FH', 'BB') if felles['A'][c] == ''}
    assert len(les_csv(ut / 'kapteiner_A_WC6.csv')) == 4 and les_csv(ut / 'byttesok_wc.csv') and les_csv(ut / 'chipkalender.csv')
    egne = les_csv(ut / 'chiprutenett_egne.csv')
    assert {r['alternativ'] for r in egne} == {'Claude_bytte'}              # egne chipdatoer: ikke i rutenettet uten WC og TC
    ft = les_csv(ut / 'ft_folsomhet.csv')
    assert {(r['alternativ'], r['FT']) for r in ft} == {(n, f) for n in felles for f in ('1', '3')}
    assert all(r[c] == felles[r['alternativ']][c] for r in ft for c in chips.CHIPS)
    # Skadesimuleringen: samme datoer, og hver total gjenregnet med en egen bane.
    U, D = skadesim.trekk_verdener(m.N, m.H, 2, 7089878)
    for r in les_csv(ut / 'skadetrekk.csv'):
        d = datoer[r['alternativ']]
        assert {c: r[c] for c in chips.CHIPS} == {c: str(chips.tom(d[c])) for c in chips.CHIPS}
        s = m.ordered(u.ix[i] for i in res['planer'][r['alternativ']]['rows'][0]['permanent'])
        v = m.total(m.bane(s, fh=d['FH'], wc=d['WC'], world=skadesim.verden(U[int(r['verden'])], D[int(r['verden'])], .05)), d['BB'], d['TC'])
        assert [float(r['codex']), float(r['repo_hybrid'])] == pytest.approx(v, abs=1e-9)


def test_kjoring_uten_wc_og_tc_har_ingen_nye_kolonner_eller_filer(tmp_path):
    """Uten WC og TC i `chips` (også med tomme lister) skrives de samme filene og kolonnene som før 1. januar 2027."""
    w = skriv_uke(syntetisk.bygg(), tmp_path / 'uke')
    grunn = dict(runde=6, horisont_til=9, gratisbytter=1, maks_bytter=1, skadesim=dict(trekk=1, rater=[.05]))
    innhold = []
    for i, ekstra in enumerate(({}, {'WC': [], 'TC': []})):
        ut = tmp_path / str(i)
        kjor.kjor(w, ut=ut, oppsett=dict(grunn, chips=dict({'BB': [6, 8], 'FH': [7, 9]}, **ekstra)), **STILLE)
        innhold.append({f.name: f.read_bytes() for f in ut.iterdir() if f.name != 'kontroll.json'})
        assert 'chipgevinst' not in les_json(ut / 'kontroll.json')
    assert innhold[0] == innhold[1]
    assert not {n for n in innhold[0] if n.startswith(('chipvalg', 'chipkalender', 'trippel', 'byttesok_wc', 'kapteiner_A'))}
    for n, b in innhold[0].items():
        if n.endswith('.csv'):
            assert not {'WC', 'TC'} & set(next(csv.reader(b.decode().splitlines()))), n
