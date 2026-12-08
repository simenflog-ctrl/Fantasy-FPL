"""Valgfri `behold` (motorpunkt 3 fra R13, Ødegaard-regelen): byttepolitikken selger ikke disse spillerne i senere runder
så lenge de er tilgjengelige. Søket og Claudes alternativer kan fortsatt selge dem nå. Uten `behold` er tallene som før.
"""
import json

import numpy as np
import pytest

import kjor
import poeng
import syntetisk
from conftest import MOTOR
from motor import Motor
from uke import les_json

GYLDIG = les_json(MOTOR / 'tester' / 'gw10_oppsett.json')


@pytest.fixture(scope='module')
def liga():
    u = syntetisk.bygg()
    md, retur = poeng.lag_minutter(u)
    return u, poeng.prognose(u, md, retur)


def solgt_senere(p):
    """Spillere de faste byttene selger etter første runde."""
    return [i for r in p['rows'][1:] if r['chip'] != 'FH' for i in r['ut']]


@pytest.fixture(scope='module')
def solgt(liga):
    """Den første spilleren byttepolitikken selger senere når ingen er beskyttet, og banen uten behold."""
    u, pr = liga
    fri = Motor(u, pr, ft=2, bb_runder=[], fh_runder=[])
    p = fri.bane(u.ORIG, full=True)
    assert solgt_senere(p), 'politikken selger ingen senere; testen trenger et annet oppsett'
    return solgt_senere(p)[0], p


def test_behold_selges_ikke_senere(liga, solgt):
    u, pr = liga
    x, fri = solgt
    m = Motor(u, pr, ft=2, bb_runder=[], fh_runder=[], behold=[x])
    p = m.bane(u.ORIG, full=True)
    assert x not in solgt_senere(p) and all(x in r['permanent'] for r in p['rows'])
    assert m.kontroller_bane(p) < 1e-9
    # Tom liste og ingen liste gir nøyaktig de samme tallene som før.
    tom = Motor(u, pr, ft=2, bb_runder=[], fh_runder=[], behold=[]).bane(u.ORIG, full=True)
    assert json.dumps(tom) == json.dumps(fri)


def test_behold_kan_selges_naar_han_er_ute(liga, solgt):
    """I en skadeverden der spilleren er ute resten av horisonten, gjelder ikke vernet: banen er lik banen uten behold."""
    u, pr = liga
    x, _ = solgt
    fri = Motor(u, pr, ft=2, bb_runder=[], fh_runder=[])
    m = Motor(u, pr, ft=2, bb_runder=[], fh_runder=[], behold=[x])
    w = np.zeros((m.H, m.N), dtype=np.int16)
    w[1:, u.ix[x]] = m.H                             # ute fra runde to og ut horisonten
    assert json.dumps(m.bane(u.ORIG, world=w, full=True)) == json.dumps(fri.bane(u.ORIG, world=w, full=True))


def test_behold_gjelder_ogsaa_etter_free_hit_naa(liga):
    """Free Hit-laget kan stå over spilleren (det er midlertidig), men den faste banen etterpå selger ham ikke."""
    u, pr = liga
    fri = Motor(u, pr, ft=2, bb_runder=[], fh_runder=[6, 8])
    fri.lag_maler()
    solgt = solgt_senere(fri.bane(u.ORIG, fh=6, full=True))
    assert solgt, 'banen etter Free Hit nå selger ingen; testen trenger et annet oppsett'
    x = solgt[0]
    m = Motor(u, pr, ft=2, bb_runder=[], fh_runder=[6, 8], behold=[x])
    m.lag_maler()
    p = m.bane(u.ORIG, fh=6, full=True)
    assert x not in solgt_senere(p) and all(x in r['permanent'] for r in p['rows'])


def test_behold_i_oppsettet(liga, tmp_path):
    u, pr = liga
    kjor.kontroller_oppsett(dict(GYLDIG, behold=[15]))
    for darlig in (['Ødegaard'], [1.5], [0]):
        with pytest.raises(ValueError, match='behold'):
            kjor.kontroller_oppsett(dict(GYLDIG, behold=darlig))
    with pytest.raises(AssertionError, match='behold: ukjente spiller-ID-er'):
        Motor(u, pr, behold=[99999])
    w = syntetisk.skriv_uke(u, tmp_path / 'uke')
    o = dict(runde=6, horisont_til=9, gratisbytter=1, chips={'BB': [], 'FH': [8]}, maks_bytter=1, behold=[3],
             skadesim=dict(trekk=0))
    k = kjor.kjor(w, oppsett=o, logg=lambda s: None)['kontroll']
    assert k['status'] == 'OK' and k['behold'] == [3]
