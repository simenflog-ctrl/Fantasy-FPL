"""Triple Captain (bygget 1. januar 2027): kapteinen teller tre ganger i én runde, og visen arver hvis han ikke spiller.

Fasiten (`fasit_autobytter.forventet` med triple_captain=True) går gjennom alle utfall av hvem som spiller og deler ingen kode med
motoren. Den syntetiske ligaen har runde 6-9, med dobbel og blank runde i R7.
"""
import json

import numpy as np
import pytest

import poeng
import syntetisk
from fasit_autobytter import forventet
from lag import LUT, PERMS, evaluate_selection, select
from motor import Motor


@pytest.fixture(scope='module')
def liga():
    u = syntetisk.bygg()
    md, retur = poeng.lag_minutter(u)
    return u, poeng.prognose(u, md, retur)


def fasit(u, s, xp, pp, xi, benk, kap, vise, **chip):
    return forventet([u.POS[i] for i in s], [xp[i] for i in s], [pp[i] for i in s], [int(j) for j in xi], [int(j) for j in benk],
                     int(kap), int(vise), **chip)


# ------------------------------------------------------------------ lagpoengene

@pytest.mark.parametrize('t', [0, 1, 2])
def test_tc_mot_uttommende_fasit(liga, t):
    """Forventet lagpoeng med Triple Captain = gjennomgang av alle utfall, også i runden med både dobbel og blank."""
    u, pr = liga
    xp, pp, s = pr.XP[:, t], pr.PP[:, t], u.ORIG
    verdi, vekter, xi, benk, kap, vise = select(s, xp, pp, u.POS, LUT, PERMS, True, False, 2.)
    assert verdi == pytest.approx(fasit(u, s, xp, pp, xi, benk, kap, vise, triple_captain=True), abs=1e-9)
    # Elleveren er valgt for Triple Captain: minst like god som den vanlige elleveren med kapteinen tredoblet.
    _, _, xi1, benk1, _, _ = select(s, xp, pp, u.POS, LUT, PERMS, True, False)
    assert verdi >= evaluate_selection(s, xi1, benk1[1:], benk1[0], xp, pp, u.POS, LUT, False, 2.)[0] - 1e-12


def test_tc_visekapteinen_arver(liga):
    """Kapteinen spiller i 60 % av tilfellene: han teller tre ganger da, og visen teller tre ganger i resten."""
    u, _ = liga
    s = u.ORIG
    xp, pp = np.zeros(u.N), np.zeros(u.N)
    xp[s], pp[s] = 3., 1.
    xp[s[12]], pp[s[12]] = 9., .6
    xp[s[7]] = 5.
    verdi, vekter, xi, benk, kap, vise = select(s, xp, pp, u.POS, LUT, PERMS, True, False, 2.)
    assert (kap, vise) == (12, 7)
    assert vekter[12] == 3 and vekter[7] == pytest.approx(1 + 2 * .4)
    assert verdi == pytest.approx(fasit(u, s, xp, pp, xi, benk, kap, vise, triple_captain=True), abs=1e-9)
    vanlig = select(s, xp, pp, u.POS, LUT, PERMS, True, False)[0]
    assert verdi - vanlig == pytest.approx(9 + .4 * 5)            # én ekstra kopi av kapteinen, arvet av visen
    # Kapteinen har blank runde: visen får alle tre. Regnet for hånd: åtte på 3, visen 3 x 5, innbytter 3, og keeperen 3.
    xp[s[12]] = pp[s[12]] = 0.
    xi = np.array([0, 2, 3, 4, 7, 8, 9, 10, 12, 13, 14])
    benk = np.array([1, 5, 6, 11])
    assert fasit(u, s, xp, pp, xi, benk, 12, 7, triple_captain=True) == pytest.approx(9 * 3 + 3 * 5 + 3)
    assert evaluate_selection(s, xi, benk[1:], 1, xp, pp, u.POS, LUT, False, 2.)[0] >= 9 * 3 + 3 * 5 + 3 - 1e-9


def test_uten_tc_er_lagpoengene_uendret(liga):
    u, pr = liga
    for t in range(4):
        a = select(u.ORIG, pr.XP[:, t], pr.PP[:, t], u.POS, LUT, PERMS, True, False)
        b = select(u.ORIG, pr.XP[:, t], pr.PP[:, t], u.POS, LUT, PERMS, True, False, 1.)
        assert a[0] == b[0] and np.array_equal(a[1], b[1])        # bit for bit


# ------------------------------------------------------------------ banen

def test_tc_endrer_ikke_banen_og_gevinsten_stemmer_med_fasiten(liga):
    """Alle TC-runder leses av samme bane, også inneværende. Gevinsten = fasit med TC minus fasit uten, i begge poengsett."""
    u, pr = liga
    valg = dict(ft=2, bb_runder=[6, 7, 8, 9], fh_runder=[7, 9])
    uten, m = Motor(u, pr, **valg), Motor(u, pr, tc_runder=[6, 7, 8, 9], **valg)
    for x in (uten, m):
        x.lag_maler()
    p0, p = uten.bane(u.ORIG, fh=7, full=True), m.bane(u.ORIG, fh=7, full=True)
    renset = [{k: v for k, v in r.items() if not k.startswith('tc_')} for r in p['rows']]
    assert json.dumps(renset) == json.dumps(p0['rows']) and 'trippel' not in p0
    assert json.dumps([p[k] for k in p0]) == json.dumps([dict(p0, rows=p['rows'])[k] for k in p0])
    assert np.isnan(p['trippel'][1]).all() and 'tc_gevinst' not in p['rows'][1]       # Free Hit-runden er opptatt
    for t in (0, 2, 3):
        r = p['rows'][t]
        s = m.ordered(u.ix[i] for i in r['tropp'])
        sted = {u.ids[i]: j for j, i in enumerate(s)}
        for k, mat in enumerate((pr.XP, pr.REPO)):
            def v(pre, **chip):
                return fasit(u, s, mat[:, t], pr.PP[:, t], [sted[i] for i in r[pre + 'elleve']], [sted[i] for i in r[pre + 'benk']],
                             sted[r[pre + 'kaptein']], sted[r[pre + 'visekaptein']], **chip)
            assert p['trippel'][t][k] == pytest.approx(v('tc_', triple_captain=True) - v(''), abs=1e-9)
        assert m.total(p, 8 if t != 2 else 6, 6 + t) == pytest.approx(
            np.array(p['total_uten_BB']) + p['boost'][2 if t != 2 else 0] + p['trippel'][t])
    assert m.kontroller_bane(p) < 1e-9


def test_tc_gevinsten_er_kapteinens_ekstrakopi(liga):
    """Med samme ellever er gevinsten ekstrakopien i kapteintabellen: kaptein + (1 - P(spiller)) x vise."""
    u, pr = liga
    m = Motor(u, pr, ft=1, bb_runder=[], fh_runder=[], tc_runder=[6])
    p = m.bane(u.ORIG, full=True)
    r, k = p['rows'][0], m.kapteintabell(p, None)[0]
    assert r['tc_elleve'] == r['elleve'] and r['tc_kaptein'] == r['kaptein'] == k['id']
    assert p['trippel'][0] == pytest.approx([k['ekstrakopi_codex'], k['ekstrakopi_repo']], abs=1e-9)


def test_tc_ulovlige_kombinasjoner_stoppes(liga):
    u, pr = liga
    with pytest.raises(AssertionError, match='TC-runde \\[10\\] ligger utenfor horisonten'):
        Motor(u, pr, tc_runder=[9, 10])
    m = Motor(u, pr, ft=2, bb_runder=[6, 8], fh_runder=[7], tc_runder=[6, 7, 8])
    m.lag_maler()
    p = m.bane(u.ORIG, fh=7)
    with pytest.raises(AssertionError, match='Bench Boost og Triple Captain kan ikke brukes i samme runde'):
        m.total(p, 8, 8)
    with pytest.raises(AssertionError, match='Triple Captain i runde 9 er ikke tilgjengelig'):
        m.total(p, 8, 9)
    for bb, tc, tekst in [(8, 7, 'Free Hit'), (8, 8, 'Bench Boost'), (8, 9, 'ikke tilgjengelig')]:
        with pytest.raises(AssertionError, match=tekst):
            m.alternativ('feil', p, bb, tc=tc)
    rad = m.alternativ('ok', p, 8, tc=6)
    assert (rad['BB'], rad['FH'], rad['TC'], rad['WC']) == (8, 7, 6, '')
    assert [rad['codex_horisont'], rad['repo_hybrid_horisont']] == pytest.approx(m.total(p, 8, 6))


def test_beste_par_av_bb_og_tc(liga):
    """`velg_bb_tc` mot alle lovlige par skrevet rett fram; og når bare én runde er ledig, brukes én av chipsene."""
    u, pr = liga
    m = Motor(u, pr, ft=2, bb_runder=[6, 7, 8], fh_runder=[7], tc_runder=[6, 7, 8, 9])
    m.lag_maler()
    for fh in (7, None):
        p = m.bane(u.ORIG, fh=fh)
        par = {(b, t): m.bland(m.total(p, b, t)) for b in (6, 7, 8) for t in (6, 7, 8, 9) if b != t and fh not in (b, t)}
        assert m.velg_bb_tc(p) == max(par, key=par.get)
    en = Motor(u, pr, ft=2, bb_runder=[8], fh_runder=[], tc_runder=[8])
    p = en.bane(u.ORIG)
    b, t = en.velg_bb_tc(p)
    assert (b, t) in ((8, None), (None, 8))
    assert en.bland(en.total(p, b, t)) == max(en.bland(en.total(p, 8)), en.bland(en.total(p, None, 8)))
    assert Motor(u, pr, ft=2, bb_runder=[8], fh_runder=[]).velg_bb_tc(p) == (8, None)        # TC ikke tilgjengelig
