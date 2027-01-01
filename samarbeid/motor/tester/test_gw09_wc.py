"""Wildcard mot runde 9, da Codex regnet Wildcard med sine egne skript (samarbeid/gw09/codex/, oktober 2026).

Fasit er `alternativer_r2.csv` og `planer_r2.json`: Wildcard i R9, R10 og R11 med Bench Boost i R19 og Free Hit i R16. De skriptene deler
ikke kode med motoren, men byttepolitikken er nesten den samme (den så 9 i stedet for 12 kandidater per posisjon og tok hensyn til
Bench Boost). Derfor er første runde og banene spilt på nytt eksakte kontroller, mens hele motorbanen bare skal ligge nær.
Krever samarbeid/gw09/data/element_summary/ (ligger ikke i git; kopier fra hovedmappen).
"""
import numpy as np
import pytest

import poeng
from conftest import MOTOR
from fasit_bane import spill
from motor import Motor
from uke import Uke, les_csv, les_json

GW09 = MOTOR.parent / 'gw09'
C = GW09 / 'codex'
SETT = ('codex', 'repo_hybrid')


@pytest.fixture(scope='module')
def gw09():
    """(uke, motor, Codex' planer, Codex' tabell)"""
    if not (GW09 / 'data' / 'element_summary').exists():
        pytest.skip('samarbeid/gw09/data/element_summary mangler (ligger ikke i git; kopier fra hovedmappen)')
    u = Uke.fra_mappe(GW09, 9, 19, bank=16, input_mappe=C / 'input')
    md, _ = poeng.lag_minutter(u, minuttabell=C / 'minutter_antatt_r2.csv')
    m = Motor(u, poeng.prognose(u, md), ft=2, bb_runder=[19], fh_runder=[16], wc_runder=[9, 10, 11])
    return u, m, les_json(C / 'planer_r2.json'), {r['alternativ']: r for r in les_csv(C / 'alternativer_r2.csv')}


def tropp(u, m, plan):
    return m.ordered(u.ix[i] for i in plan['rows'][0]['tropp'])


def test_spillerpoeng_gw09(gw09):
    u, m, _, _ = gw09
    feil = [abs(float(r[s]) - m.M[k][u.ix[int(r['id'])], int(r['gw']) - 9])
            for fn in ('spillerpoeng_r2.csv', 'spillerpoeng_sen_r2.csv') for r in les_csv(C / fn) for k, s in enumerate(SETT)]
    assert len(feil) == 2 * u.N * 11 and max(feil) < 1e-6


@pytest.mark.parametrize('navn', ['E', pytest.param('F_WC10', marks=pytest.mark.langsom), pytest.param('A', marks=pytest.mark.langsom)])
def test_codex_wildcardbaner_spilt_paa_nytt(gw09, navn):
    """Codex' eierbane (Wildcard i R9, R10 eller R11) i det uavhengige regnskapet: samme total i begge poengsett, samme bank og
    gratisbytter. Det kontrollerer fasiten og spillerpoengene mot tall motoren aldri har sett."""
    u, m, planer, tabell = gw09
    p, f = planer[navn], tabell[navn]
    hent = lambda M: {(q, g): float(M[u.ix[q], g - 9]) for q in u.ids for g in u.GWS}
    total, logg = spill(p['rows'], [u.ids[i] for i in u.ORIG], {u.ids[i]: int(u.SALES[i]) for i in u.ORIG},
                        {q: int(u.COST[u.ix[q]]) for q in u.ids}, u.bank, 2, {q: int(u.POS[u.ix[q]]) for q in u.ids},
                        {q: int(u.TEAM[u.ix[q]]) for q in u.ids}, [hent(M) for M in m.M], hent(m.PP), dict(WC=p['WC'], FH=16, BB=19, TC=None))
    assert total == pytest.approx([float(f[s + '_R9_R19']) for s in SETT], abs=.006)
    assert (logg[0]['bank'] / 10, logg[0]['FT'], sum(x['trekk'] for x in logg)) == (float(f['bank_R9']), int(f['FT_R10']), int(f['trekk']))


def test_wildcard_naa_mot_codex(gw09):
    """Codex' anbefalte Wildcard-tropp i R9 i motorens bane: R9-poengene eksakt, 11 bytter uten trekk, bank 0,4 og fortsatt to
    gratisbytter. Motorens egen Wildcard-tropp er minst like god som Codex' på motorens bane (1 poeng slingringsmonn for søket)."""
    u, m, planer, tabell = gw09
    f = tabell['E']
    p = m.bane(tropp(u, m, planer['E']), fh=16, wc=9, full=True)
    r = p['rows'][0]
    assert r['poeng'] == pytest.approx([float(f[s + '_R9']) for s in SETT], abs=.006)
    assert (len(r['inn']), r['trekk'], r['bank'], r['FT_etter']) == (11, 0, .4, 2)
    assert m.total(p, 19) == pytest.approx([float(f[s + '_R9_R19']) for s in SETT], abs=2)
    egen = m.wc_tropp(9, m.ORIG, m.SALES, u.bank, m.BLEND, m.PP, np.ones(m.N, bool))
    assert m.bland(m.total(m.bane(egen, fh=16, wc=9), 19)) >= m.bland(m.total(m.bane(tropp(u, m, planer['E']), fh=16, wc=9), 19)) - 1


@pytest.mark.parametrize('navn, start, wc', [('A', None, 11), ('F_WC10_samme_C', 'C', 10), ('F_WC11_samme_C', 'C', 11)])
def test_wildcard_senere_mot_codex(gw09, navn, start, wc):
    """Wildcard i R10 og R11 med samme bytter nå: første runde eksakt som Codex', og hele horisonten innen to poeng."""
    u, m, planer, tabell = gw09
    f = tabell[navn]
    p = m.bane(m.ORIG if start is None else tropp(u, m, planer[start]), fh=16, wc=wc, full=True)
    assert p['rows'][0]['poeng'] == pytest.approx([float(f[s + '_R9']) for s in SETT], abs=.006)
    assert (p['rows'][0]['bank'], p['rows'][0]['FT_etter']) == (float(f['bank_R9']), int(f['FT_R10']))
    assert p['rows'][wc - 9]['chip'] == 'WC' and p['rows'][wc - 9]['trekk'] == 0
    assert m.total(p, 19) == pytest.approx([float(f[s + '_R9_R19']) for s in SETT], abs=2)
