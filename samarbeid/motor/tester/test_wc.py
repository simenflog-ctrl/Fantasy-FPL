"""Wildcard (bygget 1. januar 2027): varig ny tropp i én runde uten trekk; gratisbyttene står uendret gjennom runden.

I inneværende runde er Wildcard-troppen banens `initial` (planen `A_WC<runde>`). Senere i horisonten bygger `Motor.wc_tropp` den inne
i banen. Den syntetiske ligaen har runde 6-9, med dobbel og blank runde i R7 (syntetisk.py).
"""
import json
from types import SimpleNamespace

import numpy as np
import pytest

import poeng
import skadesim
import syntetisk
from fasit_bane import spill
from lag import LUT, PERMS, obj_batch
from motor import INGEN, Motor
from syntetisk import pid

ALLE = [6, 7, 8, 9]


def lag_liga(**kw):
    u = syntetisk.bygg(**kw)
    md, retur = poeng.lag_minutter(u)
    return u, poeng.prognose(u, md, retur)


@pytest.fixture(scope='module')
def liga():
    return lag_liga()


@pytest.fixture(scope='module')
def motor(liga):
    """Alle fire chipsene i alle runder, to gratisbytter, og salgspriser under nåpris for tre i troppen."""
    u, pr = liga
    m = Motor(u, pr, ft=2, bb_runder=ALLE, fh_runder=ALLE, fh_start=8, wc_runder=ALLE, tc_runder=ALLE)
    m.lag_maler()
    return m


def regnskap(m, p, bb, tc, start=None, ft=None):
    """Totalen fra det uavhengige regnskapet (fasit_bane.py) for banen p."""
    u = m.u
    return spill(p['rows'], [u.ids[i] for i in u.ORIG], {u.ids[i]: int(u.SALES[i]) for i in u.ORIG}, {q: int(u.COST[u.ix[q]]) for q in u.ids},
                 u.bank, p['FT'], {q: int(u.POS[u.ix[q]]) for q in u.ids}, {q: int(u.TEAM[u.ix[q]]) for q in u.ids},
                 [{(q, g): float(m.M[k][u.ix[q], g - u.g0]) for q in u.ids for g in u.GWS} for k in (0, 1)],
                 {(q, g): float(m.PP[u.ix[q], g - u.g0]) for q in u.ids for g in u.GWS}, dict(WC=p['WC'], FH=p['FH'], BB=bb, TC=tc))


def test_regnskapet_uten_wildcard(motor):
    """Kontroll av fasiten selv på det motoren alt kunne: vanlige bytter, trekk, Free Hit og Bench Boost. Og Triple Captain i en
    runde med trekk: trekket telles én gang."""
    m = motor
    s = m.tropp_etter([3, 84, 28], [4, 74, 55])                      # tre bytter med to gratis: fire poeng i trekk
    p = m.bane(s, fh=7, full=True)
    for tc in (None, 6):
        total, logg = regnskap(m, p, 9, tc)
        assert logg[0]['trekk'] == 4 and total == pytest.approx(m.total(p, 9, tc), abs=1e-9)


@pytest.mark.parametrize('wc, fh, bb, tc', [(6, None, 8, 9), (6, 7, 9, 8), (7, 9, 8, 6), (8, 6, 9, 7), (9, 7, 6, 8), (8, None, None, None)])
def test_wildcard_mot_uavhengig_regnskap(motor, wc, fh, bb, tc):
    """Hele planen spilt på nytt etter reglene: lovlig tropp, budsjett, ingen trekk i Wildcard-runden, uendrede gratisbytter, og
    poengene i begge sett med autobytter, for Wildcard nå og senere sammen med de andre chipsene."""
    m = motor
    m.FH = fh
    s = m.wc_tropp(6, m.ORIG, m.SALES, m.u.bank, m.BLEND, m.PP, np.ones(m.N, bool)) if wc == 6 else m.ORIG
    p = m.bane(s, fh=fh, wc=wc, full=True)
    total, logg = regnskap(m, p, bb, tc)
    assert total == pytest.approx(m.total(p, bb, tc), abs=1e-9)
    rad = p['rows'][wc - 6]
    assert rad['chip'] == 'WC' and rad['trekk'] == 0 and rad['FT_etter'] == rad['FT_for'] == logg[wc - 6]['FT']
    assert [r['FT_etter'] for r in p['rows']] == [x['FT'] for x in logg]
    assert [round(10 * r['bank']) for r in p['rows']] == [x['bank'] for x in logg]
    if wc == 6 or fh == 6:
        assert len(rad['inn']) > 2                                       # flere bytter enn gratisbyttene, uten trekk


def test_wildcard_naa_er_frie_bytter_med_uendrede_gratisbytter(motor):
    """Uavhengig gren: en tropp med to bytter og Wildcard nå (to gratis før og etter) gir nøyaktig samme bane som de samme to
    byttene uten Wildcard med tre gratisbytter (tre minus to, pluss ett = to igjen i neste runde)."""
    m = motor
    s = m.tropp_etter([3, 28], [4, 74])
    for w in [None, skadesim.verden(*(x[0] for x in skadesim.trekk_verdener(m.N, m.H, 1, 7089878)), .3)]:
        a = m.bane(s, ft0=2, fh=8, wc=6, world=w, full=True)
        b = m.bane(s, ft0=3, fh=8, world=w, full=True)
        assert a['rows'][0]['FT_etter'] == 2 and a['normal'] == b['normal'] and a['rows'][1:] == b['rows'][1:]
    dyr = m.bane(s, ft0=1, fh=8, full=True)
    assert dyr['rows'][0]['trekk'] == 4 and m.bane(s, ft0=1, fh=8, wc=6, full=True)['rows'][0]['trekk'] == 0


def test_wildcard_senere_bygger_fra_tilstanden_i_runden(motor):
    """Troppen før runden, salgsverdiene og banken da setter budsjettet. Byttene før runden ser bare fram til den."""
    m = motor
    p = m.bane(m.ORIG, fh=None, wc=8, full=True)
    foer, wc = p['rows'][1], p['rows'][2]
    assert set(wc['ut']) <= set(foer['permanent']) and len(wc['inn']) == len(wc['ut'])
    # Runde 7 (runden før) ser bare på seg selv: samme bytter som når horisonten slutter med runden før Wildcard.
    sv = m.SALES.copy()
    s, _, _, _, _ = m.rullering(7, m.ORIG, sv, m.u.bank, 3, m.BLEND, m.PP, np.ones(m.N, bool), 8)
    assert sorted(m.u.ids[i] for i in s) == sorted(foer['permanent'])


def test_wildcard_troppen_er_minst_like_god_som_et_direkte_heltallsforslag(motor):
    """Troppen banen bygger, mot heltallsforslag laget direkte for den rundens tilstand, med eksakte autobytter."""
    m = motor
    for g in ALLE:
        cols = list(range(g - 6, 4))
        m.FH = None
        s = m.wc_tropp(g, m.ORIG, m.SALES, m.u.bank, m.BLEND, m.PP, np.ones(m.N, bool))
        m.legal(s)
        assert m.SALES[s].sum() <= m.u.budsjett
        direkte = np.array(m.wc_forslag(list(range(g, 10)), fra=g) + m.wc_forslag(list(range(g, 10))) + [m.ORIG])
        maal = m.wc_maal(m.BLEND, g)
        assert maal[:, cols] == pytest.approx(m.BLEND[:, cols] * .8 ** np.arange(len(cols)), abs=1e-12)
        v = obj_batch(np.concatenate([s[None, :], direkte]), maal, m.PP, np.array(cols), INGEN, m.POS, LUT, PERMS)
        assert v[0] >= v[1:].max() - 1e-9, g


def test_wildcard_troppen_ser_bort_fra_free_hit_runden(liga):
    """Free Hit-laget spiller den runden, så poengene der skal ikke påvirke hvem Wildcarden kjøper. Uten Free Hit gjør de det."""
    u, pr = liga
    tropp = {}
    for navn, faktor in (('vanlig', 1.), ('endret', 5.)):
        q = SimpleNamespace(**vars(pr))
        q.XP, q.REPO = pr.XP.copy(), pr.REPO.copy()
        svake = np.argsort(pr.XP[:, 2] + pr.REPO[:, 2])[:60]          # R8: de 60 svakeste blir mye bedre, bare den runden
        q.XP[svake, 2] *= faktor
        q.REPO[svake, 2] *= faktor
        for fh in (8, None):
            m = Motor(u, q, ft=1, bb_runder=[], fh_runder=[8], wc_runder=[7])
            tropp[navn, fh] = m.bane(u.ORIG, fh=fh, wc=7)['rows'][1]['permanent']
    assert tropp['vanlig', 8] == tropp['endret', 8] and tropp['vanlig', None] != tropp['endret', None]


def test_maler_tilpasses_fravaer_og_budsjett(motor):
    """`tilpass`: spillere som er ute og ikke eies, erstattes, og en for dyr mal byttes ned til budsjettet."""
    m = motor
    mal = m.WC_MALER[7][0]
    friske = np.ones(m.N, bool)
    verdi = m.BLEND.sum(axis=1)
    gikk = 0
    for i in set(mal) - set(m.ORIG):
        av = friske.copy()
        av[i] = False
        a = m.tilpass(mal, m.ORIG, m.SALES, m.u.budsjett, verdi, av)
        if a is not None:                    # i den lille ligaen finnes det ikke alltid en lovlig erstatter
            m.legal(a)
            assert i not in a and m.SALES[a].sum() <= m.u.budsjett and len(set(mal) - set(a)) >= 1
            gikk += 1
    assert gikk >= 2
    eid = next(iter(set(mal) & set(m.ORIG)))
    av = friske.copy()
    av[eid] = False
    assert np.array_equal(m.tilpass(mal, m.ORIG, m.SALES, m.u.budsjett, verdi, av), m.ordered(mal))   # eide kan stå
    trangt = int(m.SALES[mal].sum()) - 12
    b = m.tilpass(mal, m.ORIG, m.SALES, trangt, verdi, friske)
    m.legal(b)
    assert m.SALES[b].sum() <= trangt
    assert m.tilpass(mal, m.ORIG, m.SALES, 100, verdi, friske) is None      # umulig budsjett


def test_wildcard_i_skadeverdener(motor):
    """Fravær som er kjent når Wildcarden spilles: ingen som er ute, kjøpes, og regnskapet holder i hver runde."""
    m = motor
    U, D = skadesim.trekk_verdener(m.N, m.H, 5, 7089878)
    for d in range(5):
        w = skadesim.verden(U[d], D[d], .3)
        p = m.bane(m.ORIG, fh=None, wc=8, world=w)
        r = p['rows'][2]
        assert all(w[2][m.u.ix[i]] <= 2 for i in r['inn']) and r['trekk'] == 0 and r['bank'] >= 0


def test_behold_gjelder_wildcard_senere(liga):
    """Ødegaard-regelen: et Wildcard senere beholder spilleren så lenge han er tilgjengelig, og kan selge ham når han er ute."""
    u, pr = liga
    fri = Motor(u, pr, ft=1, bb_runder=[], fh_runder=[], wc_runder=[8])
    solgt = fri.bane(u.ORIG, wc=8)['rows'][2]['ut']
    assert solgt
    m = Motor(u, pr, ft=1, bb_runder=[], fh_runder=[], wc_runder=[8], behold=[solgt[0]])
    p = m.bane(u.ORIG, wc=8)
    assert all(solgt[0] in r['permanent'] for r in p['rows'])
    w = np.zeros((m.H, m.N), dtype=np.int16)
    w[1:, u.ix[solgt[0]]] = m.H
    assert solgt[0] not in m.bane(u.ORIG, wc=8, world=w)['rows'][3]['permanent']


def test_motor_avviser_ulovlig_wildcard(liga, motor):
    u, pr = liga
    with pytest.raises(AssertionError, match='WC-runde \\[10\\] ligger utenfor horisonten'):
        Motor(u, pr, wc_runder=[10])
    with pytest.raises(AssertionError, match='Wildcard i runde 7 er ikke tilgjengelig'):
        Motor(u, pr, wc_runder=[6, 8]).bane(u.ORIG, wc=7)
    assert Motor(u, pr).WC_NAA is None and Motor(u, pr).wc_runder == []       # ikke tilgjengelig uten at det er sagt
    assert motor.WC_NAA == 'A_WC6'
    with pytest.raises(AssertionError, match='Wildcard og Free Hit kan ikke brukes i samme runde'):
        motor.bane(u.ORIG, fh=8, wc=8)
    with pytest.raises(AssertionError, match='Wildcard i inneværende runde med 0 gratisbytter'):
        motor.bane(u.ORIG, ft0=0, wc=6)
    p = motor.bane(u.ORIG, fh=9, wc=8)
    with pytest.raises(AssertionError, match='Bench Boost og Wildcard kan ikke brukes i samme runde'):
        motor.alternativ('feil', p, 8)
    with pytest.raises(AssertionError, match='Triple Captain og Wildcard kan ikke brukes i samme runde'):
        motor.alternativ('feil', p, 7, tc=8)
    assert np.isnan(motor.total(p, 8)).all() and np.isnan(motor.total(p, None, 8)).all()


def test_neighbors_som_foer(motor):
    """Det raskere nabosøket gir de samme troppene i samme rekkefølge som den enkle utgaven fra gw10."""
    m = motor

    def enkel(s, ps, sv, liquid):
        ss = []
        clubs = np.bincount(m.TEAM[s], minlength=int(m.TEAM.max()) + 1)
        spent = sv[s].sum()
        for slot, out in enumerate(s):
            inc = ps[m.POS[out] - 1]
            inc = inc[~np.isin(inc, s)]
            inc = inc[(spent - sv[out] + sv[inc] <= liquid) & (clubs[m.TEAM[inc]] - (m.TEAM[inc] == m.TEAM[out]) < 3)]
            for p in inc:
                new = s.copy()
                new[slot] = p
                ss.append(m.ordered(new))
        return np.array(ss, dtype=np.int64) if ss else np.empty((0, 15), dtype=np.int64)

    av = np.ones(m.N, bool)
    for s in [m.ORIG] + m.WC_MALER[6]:
        for cols in ([0], [0, 1, 2, 3]):
            for liquid in (int(m.SALES[s].sum()), int(m.SALES[s].sum()) + 15, 100):
                ps = m.pools(m.BLEND, cols, av)
                a, b = m.neighbors(s, ps, m.SALES, liquid), enkel(s, ps, m.SALES, liquid)
                assert a.dtype == b.dtype and np.array_equal(a, b)
