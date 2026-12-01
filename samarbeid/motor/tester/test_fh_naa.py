"""Free Hit i inneværende runde («Free Hit nå»), bygget 1. desember 2026 (STATUS.md punkt 4).

Free Hit nå er en egen plan: eget lag i inneværende runde, deretter tilbake til dagens tropp med samme salgsverdier,
bank og gratisbytter som før runden. Byttene i runden blir en del av Free Hit-laget, så bare planen uten faste bytter
nå kan bruke den. Den syntetiske ligaen har horisont R6-R9, med dobbel og blank runde i R7 (se syntetisk.py).
"""
import json

import numpy as np
import pytest

import kjor
import poeng
import skadesim
import syntetisk
from conftest import MOTOR
from lag import LUT, PERMS, select
from motor import Motor
from syntetisk import pid, skriv_uke
from uke import les_csv, les_json

GYLDIG = les_json(MOTOR / 'tester' / 'gw10_oppsett.json')
# Blank runde NÅ: lag 5 og 6 spiller ikke i R6 (fem i troppen), lag 1 og 2 har dobbeltrunde. R7-R9 vanlige runder.
BLANK_NAA = {6: [(1, 2), (1, 2), (3, 4)], 7: [(1, 2), (3, 4), (5, 6)], 8: [(2, 1), (4, 3), (6, 5)],
             9: [(1, 3), (2, 5), (4, 6)]}
STILLE = dict(logg=lambda s: None)


def med(**endring):
    o = json.loads(json.dumps(GYLDIG))
    o.update(endring)
    return o


def lag_liga(kommende=None):
    u = syntetisk.bygg(kommende=kommende)
    md, retur = poeng.lag_minutter(u)
    return u, poeng.prognose(u, md, retur)


@pytest.fixture(scope='module')
def liga():
    return lag_liga()


@pytest.fixture(scope='module')
def blank_naa():
    return lag_liga(BLANK_NAA)


def ids(u, s):
    return sorted(u.ids[int(i)] for i in s)


# ------------------------------------------------------------------ oppsett

@pytest.mark.parametrize('o', [
    med(chips={'BB': [12], 'FH': [10, 13]}, fh_start=13),
    med(chips={'BB': [12], 'FH': [10]}, fh_start=None, felles_chip={'BB': 12}),   # bare Free Hit nå igjen (som R19)
    med(chips={'BB': [12], 'FH': [10, 13]}, fh_start=13, gratisbytter=1, ft_folsomhet=[2]),
])
def test_oppsett_med_fh_naa_godtas(o):
    kjor.kontroller_oppsett(o)


def test_motor_avviser_ulovlig_fh_naa(liga):
    u, pr = liga
    with pytest.raises(AssertionError, match='inneværende runde'):
        Motor(u, pr, fh_runder=[6, 8], fh_start=6)
    m = Motor(u, pr, ft=1, bb_runder=[6, 8], fh_runder=[6, 8])
    assert m.FH_NAA == 'A_FH6' and m.fh_start == 8
    assert Motor(u, pr, fh_runder=[8, 9]).FH_NAA is None
    m.lag_maler()
    med_bytte = m.tropp_etter([3], [4])
    with pytest.raises(AssertionError, match='faste bytter'):
        m.bane(med_bytte, fh=6)
    with pytest.raises(AssertionError, match='0 gratisbytter'):
        m.bane(u.ORIG, ft0=0, fh=6)
    p = m.bane(u.ORIG, fh=6)
    with pytest.raises(AssertionError, match='samme runde'):
        m.alternativ('feil', p, 6)
    m.alternativ('ok', p, 8)
    assert m.fh_valg(u.ORIG) == [6, 8] and m.fh_valg(med_bytte) == [8]
    # Bare Free Hit nå igjen: planer med bytter nå har ingen Free Hit, rull kan velge mellom nå og ingen.
    m1 = Motor(u, pr, ft=1, bb_runder=[], fh_runder=[6])
    assert m1.fh_start is None and m1.fh_valg(u.ORIG) == [6, None] and m1.fh_valg(med_bytte) == [None]


# ------------------------------------------------------------------ banen

def test_fh_naa_er_eget_lag_for_en_runde(liga):
    u, pr = liga
    m = Motor(u, pr, ft=2, bb_runder=[7, 8], fh_runder=[6, 8, 9])
    m.lag_maler()
    p = m.bane(u.ORIG, fh=6, full=True)
    r0, r1 = p['rows'][0], p['rows'][1]
    orig = ids(u, u.ORIG)
    assert p['FH'] == 6 and r0['chip'] == 'FH' and r1['chip'] == ''
    # Runden: et annet, lovlig lag innenfor budsjettet, uten trekk; den faste troppen og banken står.
    assert sorted(r0['permanent']) == orig and sorted(r0['tropp']) != orig
    assert sorted(r0['inn']) == sorted(set(r0['tropp']) - set(orig)) and sorted(r0['ut']) == sorted(set(orig) - set(r0['tropp']))
    fh = m.ordered(u.ix[i] for i in r0['tropp'])
    m.legal(fh)
    assert m.SALES[fh].sum() <= u.budsjett           # egne spillere til salgsverdi, andre til kjøpspris
    assert r0['trekk'] == 0 and r0['bank'] == u.bank / 10
    # Gratisbyttene står uendret gjennom runden (som ved Free Hit senere), og R7 starter fra dagens tropp.
    assert (r0['FT_for'], r0['FT_etter'], r1['FT_for']) == (2, 2, 2)
    assert set(r1['ut']) <= set(orig) and sorted((set(orig) - set(r1['ut'])) | set(r1['inn'])) == sorted(r1['permanent'])
    assert m.kontroller_bane(p) < 1e-9
    assert all(np.isnan(p['alle_BB'][0]))             # BB kan ikke brukes i Free Hit-runden
    assert m.velg_bb(p) in (7, 8)
    # Free Hit-laget er bedre enn dagens tropp i runden, i begge poengsett.
    rull = m.bane(u.ORIG, fh=8, full=True)
    assert all(np.array(p['normal'][0]) > np.array(rull['normal'][0]))


@pytest.mark.parametrize('ft', [1, 2, 5])
def test_fh_naa_senere_runder_som_rull_fra_dagens_tropp(liga, ft):
    """Uavhengig kontroll av grenen for Free Hit nå i `bane`: etter runden er tilstanden den samme som etter en runde
    uten bytter med ett gratisbytte mindre (samme tropp, salgsverdier, bank og ft gratisbytter i R7). Fra R7 skal
    banene derfor være helt like, også i skadeverdener (nye fravær starter i runde to)."""
    u, pr = liga
    m = Motor(u, pr, ft=ft, bb_runder=[7, 8, 9], fh_runder=[6, 8])
    m.lag_maler()
    U, D = skadesim.trekk_verdener(m.N, m.H, 3, 7089878)
    nominelt = m.bane(u.ORIG, fh=6, full=True)
    for w in [None] + [skadesim.verden(U[d], D[d], .3) for d in range(3)]:
        naa = m.bane(u.ORIG, ft0=ft, fh=6, world=w, full=True)
        rull = m.bane(u.ORIG, ft0=ft - 1, fh=None, world=w, full=True)
        assert naa['rows'][1:] == rull['rows'][1:]
        assert naa['normal'][1:] == rull['normal'][1:] and naa['boost'][1:] == rull['boost'][1:]
        assert naa['rows'][0]['tropp'] == nominelt['rows'][0]['tropp']
        assert naa['normal'][0] == nominelt['normal'][0]


def test_fh_naa_endrer_ikke_de_andre_tallene(liga):
    """Med inneværende runde i fh_runder kommer det bare nye rader: søket, A-D, E, G, de andre F-radene og resten av
    rutenettet er nøyaktig som uten (tallene for gyldige planer endres ikke)."""
    u, pr = liga
    uten = Motor(u, pr, ft=1, bb_runder=[7, 9], fh_runder=[8, 9]).standardanalyse(maks_bytter=1, **STILLE)
    m = Motor(u, pr, ft=1, bb_runder=[7, 9], fh_runder=[6, 8, 9])
    res = m.standardanalyse(maks_bytter=1, **STILLE)
    assert (res['fh'], res['valg'], res['bb'], res['kollisjon']) == (uten['fh'], uten['valg'], uten['bb'], uten['kollisjon'])
    assert res['byttesok'] == uten['byttesok'] and res['kapteiner'] == uten['kapteiner']
    nye = [r for r in res['rutenett'] if r['FH'] == 6]
    assert {r['bytter'] for r in nye} == {0} and {r['BB'] for r in nye} == {7, 9}   # Free Hit nå bare uten bytter nå
    assert [r for r in res['rutenett'] if r['FH'] != 6] == uten['rutenett']
    alt = {r['alternativ']: r for r in res['alternativer']}
    gamle = {r['alternativ']: r for r in uten['alternativer']}
    assert set(alt) - set(gamle) == {'F_FH6'}
    for k, r in gamle.items():
        assert alt[k] == r, k
    assert alt['F_FH6']['FH'] == 6 and alt['F_FH6']['poengtrekk_runde'] == 0 and alt['F_FH6']['BB'] in (7, 9)
    assert res['fh_naa'] is res['fh_planer']['6'] and m.kontroller_bane(res['fh_naa']) < 1e-9
    assert res['fh_beste'] in (6, 8, 9) and uten['fh_naa'] is None and uten['fh_beste'] == uten['fh']


def test_blank_runde_naa_gjor_fh_naa_best(blank_naa):
    """Fem i troppen spiller ikke i R6. Free Hit nå blir best i rutenettet, mens felles FH for A-D (som har bytter nå)
    er den beste senere runden."""
    u, pr = blank_naa
    m = Motor(u, pr, ft=1, bb_runder=[], fh_runder=[6, 7, 8, 9])
    res = m.standardanalyse(maks_bytter=1, **STILLE)
    assert res['fh_beste'] == 6 and res['fh'] in (7, 8, 9)
    assert {p['FH'] for p in res['planer'].values()} == {res['fh']}
    blanke = {pid(lag, j) for lag in (5, 6) for j in range(15)}
    r0 = res['fh_naa']['rows'][0]
    assert not set(r0['elleve']) & blanke                 # ingen i elleveren uten kamp
    assert len(set(res['planer']['A']['rows'][0]['elleve']) & blanke) >= 2   # rull må starte minst to av dem
    gevinst = np.array(res['fh_naa']['normal'][0]) - np.array(res['planer']['A']['normal'][0])
    assert all(gevinst > 5)                               # fem blanke startspillere byttet ut i begge poengsett
    # Laget er minst like godt som heltallsforslagene for runden (malene for inneværende runde). Uten dem som frø
    # ble laget 2,4 poeng dårligere her (77,90 mot 80,26 i blandingen), så testen fanger at de faller bort.
    def verdi(s):
        return select(m.ordered(s), m.BLEND[:, 0], m.PP[:, 0], m.POS, LUT, PERMS, True, False)[0]
    assert len(m.MALER_NAA) == 3
    assert verdi([u.ix[i] for i in r0['tropp']]) >= max(verdi(t) for t in m.MALER_NAA) - 1e-9


# ------------------------------------------------------------------ sammenligningstabellene

def test_felles_bb_i_inneverende_runde_gir_fh_naa_egen_bb(liga):
    """BB og FH kan ikke brukes i samme runde: står den felles BB-runden nå, får Free Hit nå sin egen beste BB."""
    u, pr = liga
    m = Motor(u, pr, ft=1, bb_runder=[6, 8], fh_runder=[6, 9])
    tropper = {'A': u.ORIG, m.FH_NAA: u.ORIG}
    bbs, fhs = m.chipdatoer(tropper, 6, 9)
    assert (bbs, fhs) == ({'A': 6, 'A_FH6': 8}, {'A': 9, 'A_FH6': 6})
    assert m.chipdatoer(tropper, 8, 9) == ({'A': 8, 'A_FH6': 8}, {'A': 9, 'A_FH6': 6})
    planer, rader = m.faste_planer(tropper, bbs, fhs)
    assert [(r['alternativ'], r['BB'], r['FH']) for r in rader] == [('A', 6, 9), ('A_FH6', 8, 6)]
    ft = m.ft_folsomhet(tropper, bbs, fhs, [2])
    assert [(r['alternativ'], r['FT'], r['BB'], r['FH']) for r in ft] == [('A', 2, 6, 9), ('A_FH6', 2, 8, 6)]
    trekk, sim, par = skadesim.simuler(m, tropper, bbs, fhs, rater=(.05,), trekk=3)
    assert {(r['alternativ'], r['BB'], r['FH']) for r in trekk} == {('A', 6, 9), ('A_FH6', 8, 6)}
    U, D = skadesim.trekk_verdener(m.N, m.H, 3, 7089878)
    for r in trekk:
        w = skadesim.verden(U[r['verden']], D[r['verden']], .05)
        p = m.bane(u.ORIG, fh=r['FH'], world=w, record=False)
        assert [r['codex'], r['repo_hybrid']] == pytest.approx(p['alle_BB'][r['BB'] - 6])
    d = {(r['alternativ'], r['poengsett']): r for r in par}
    assert d['A', 'blend']['delta_snitt'] == 0 and ('A_FH6', 'blend') in d


def test_kjoring_med_fh_naa(tmp_path):
    """Hele kjor.kjor med Free Hit nå: alle tabellene der alternativene sammenlignes, har A_FH6."""
    w = skriv_uke(syntetisk.bygg(kommende=BLANK_NAA), tmp_path / 'uke')
    o = dict(runde=6, horisont_til=9, gratisbytter=1, chips={'BB': [7, 9], 'FH': [6, 8, 9]}, maks_bytter=1,
             alternativer=[dict(navn='Claude_test', ut=[3], inn=[4]), dict(navn='Claude_ingen', ut=[], inn=[])],
             ft_folsomhet=[2], skadesim=dict(trekk=2, rater=[.02]))
    res = kjor.kjor(w, oppsett=o, **STILLE)
    k, m, ut = res['kontroll'], res['motor'], w / 'motor'
    assert k['status'] == 'OK' and k['maks_avvik_gjenregning'] < 1e-6
    assert k['FH_rutenett_beste'] == 6 and k['FH'] in (8, 9) and k['felles_FH'] == k['FH']
    assert k['FH_naa'] == dict(navn='A_FH6', runde=6, BB=k['felles_BB']) and k['felles_BB'] in (7, 9)
    assert k['skadesim']['FH_naa'] == dict(BB=k['felles_BB'], FH=6)
    assert k['alternativer'] == ['A', 'B', 'A_FH6', 'Claude_test', 'Claude_ingen']
    # alternativer_felles.csv: alle på felles BB; A_FH6 med FH nå, de andre på felles FH.
    felles = {r['alternativ']: r for r in les_csv(ut / 'alternativer_felles.csv')}
    assert list(felles) == k['alternativer']
    assert {n: r['FH'] for n, r in felles.items()} == {n: '6' if n == 'A_FH6' else str(k['FH']) for n in felles}
    assert {r['BB'] for r in felles.values()} == {str(k['felles_BB'])}
    p = m.bane(m.ORIG, fh=6, full=True)
    for i, sett in enumerate(['codex', 'repo_hybrid']):
        assert float(felles['A_FH6'][sett + '_horisont']) == pytest.approx(m.total(p, k['felles_BB'])[i], abs=1e-9)
    # Rutenettene: Free Hit nå bare uten bytter nå (rull og et eget alternativ uten bytter), aldri for Claude_test.
    assert {r['bytter'] for r in les_csv(ut / 'chiprutenett.csv') if r['FH'] == '6'} == {'0'}
    egne = les_csv(ut / 'chiprutenett_egne.csv')
    assert {r['FH'] for r in egne if r['alternativ'] == 'Claude_test'} == {'8', '9'}
    assert {r['FH'] for r in egne if r['alternativ'] == 'Claude_ingen'} == {'6', '8', '9'}
    # alternativer.csv: F-raden for inneværende runde er Free Hit nå.
    f6 = [r for r in les_csv(ut / 'alternativer.csv') if r['alternativ'] == 'F_FH6']
    assert len(f6) == 1 and f6[0]['poengtrekk_runde'] == '0' and f6[0]['FH'] == '6'
    # ft_folsomhet.csv og skadesimuleringen.
    ft = [r for r in les_csv(ut / 'ft_folsomhet.csv') if r['alternativ'] == 'A_FH6']
    assert [(r['FT'], r['FH']) for r in ft] == [('2', '6')]
    trekk = [r for r in les_csv(ut / 'skadetrekk.csv') if r['alternativ'] == 'A_FH6']
    assert len(trekk) == 2 and {(r['BB'], r['FH']) for r in trekk} == {(str(k['felles_BB']), '6')}
    assert any(r['alternativ'] == 'A_FH6' and r['referanse'] == 'A' for r in les_csv(ut / 'parvise.csv'))
    # planer.json og kapteintabellen for Free Hit-laget.
    pj = les_json(ut / 'planer.json')
    assert pj['FH_naa'] == 'A_FH6' and pj['FH_beste'] == 6 and pj['felles']['chipdatoer']['A_FH6'] == dict(BB=k['felles_BB'], FH=6)
    assert pj['felles']['planer']['A_FH6']['rows'][0]['chip'] == 'FH'
    kap = les_csv(ut / 'kapteiner_fh_naa.csv')
    assert len(kap) == 4 and int(kap[0]['id']) in pj['felles']['planer']['A_FH6']['rows'][0]['elleve']
