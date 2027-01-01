"""Uavhengig regnskap for en hel plan: spill runde for runde etter FPL-reglene, skrevet rett fram.

Deler ingen kode med motor.py, chips.py eller lag.py, og leser bare det som står i planen (slik planer.json har den): hvem som er i
laget, hvem som starter, benkerekkefølge, kaptein og vise. Alt annet regnes her: lovlig tropp, priser, bank, gratisbytter, trekk,
hvilke chips som kan brukes når, og poengene (med autobyttene i fasit_autobytter.py). Brukes i testene og i prøvekjøringen
(samarbeid/modell/wc-tc/).

Regler (2026/27):
  * Tropp: 2 keepere, 5 forsvar, 5 midtbane, 3 spisser, høyst 3 fra samme klubb.
  * Kjøp koster nåpris. Salg gir salgsverdien. En spiller som er kjøpt, har salgsverdi lik kjøpsprisen (prisene står stille).
  * Ett nytt gratisbytte per runde, høyst 5 lagret. Hvert bytte ut over gratisbyttene koster 4 poeng.
  * Wildcard: rundens bytter er frie og varige. Free Hit: eget lag for én runde, kjøpt for salgsverdi + bank; deretter tilbake til
    troppen, banken og prisene fra før. Gratisbyttene står uendret gjennom en Wildcard- eller Free Hit-runde.
  * Bench Boost: alle 15 teller. Triple Captain: kapteinen teller tre ganger.
  * Høyst én chip per runde, og hver chip høyst én gang.
"""
import itertools

from fasit_autobytter import forventet

KVOTE = {1: 2, 2: 5, 3: 5, 4: 3}


def lovlig(tropp, pos, lag):
    assert len(tropp) == 15 and len(set(tropp)) == 15, 'ikke 15 ulike spillere'
    for k, n in KVOTE.items():
        assert sum(1 for p in tropp if pos[p] == k) == n, 'feil antall i posisjon %d' % k
    for l in {lag[p] for p in tropp}:
        assert sum(1 for p in tropp if lag[p] == l) <= 3, 'mer enn tre fra klubb %s' % l


def spill(rader, start, salg, pris, bank, gratisbytter, pos, lag, xp, pp, chips):
    """Spill planen og returner (totalpoeng per poengsett, logg).

    rader: planens runder. start: de 15 i dagens tropp. salg: {id: salgsverdi}, pris: {id: nåpris}, bank: alle i tideler.
    pos, lag: {id: posisjon / klubb}. xp: liste med ett {(id, runde): forventet poeng} per poengsett. pp: {(id, runde): P(spiller)}.
    chips: {'WC': runde eller None, 'FH': ..., 'BB': ..., 'TC': ...}.
    """
    brukt = [g for g in chips.values() if g is not None]
    assert len(brukt) == len(set(brukt)), 'to chips i samme runde: %s' % chips
    assert set(brukt) <= {r['gw'] for r in rader}, 'chip utenfor planen'
    eid = {p: salg[p] for p in start}          # {id: salgsverdi}
    ft = gratisbytter
    total = [0. for _ in xp]
    logg = []
    for r in rader:
        g = r['gw']
        chip = next((c for c, n in chips.items() if n == g), '')
        laget, fast = list(r['tropp']), list(r['permanent'])
        lovlig(laget, pos, lag)
        lovlig(fast, pos, lag)
        trekk = 0
        if chip == 'FH':
            assert set(fast) == set(eid), 'den faste troppen er endret i en Free Hit-runde'
            kost = sum(eid[p] if p in eid else pris[p] for p in laget)
            assert kost <= sum(eid.values()) + bank, 'Free Hit-laget er for dyrt'
        else:
            assert set(laget) == set(fast), 'laget er ikke den faste troppen'
            ut = [p for p in eid if p not in fast]
            inn = [p for p in fast if p not in eid]
            bank += sum(eid[p] for p in ut) - sum(pris[p] for p in inn)
            assert bank >= 0, 'ikke råd i runde %d' % g
            eid = {p: eid[p] if p in eid else pris[p] for p in fast}
            if chip != 'WC':
                trekk = 4 * max(0, len(inn) - ft)
                ft = min(5, max(0, ft - len(inn)) + 1)
        # Poengene: plassene i laget, med elleveren (keeper først), benken [keeper, 1, 2, 3], kaptein og vise fra planen.
        trippel = chip == 'TC'
        ellever, benk = (r['tc_elleve'], r['tc_benk']) if trippel else (r['elleve'], r['benk'])
        kap, vise = (r['tc_kaptein'], r['tc_visekaptein']) if trippel else (r['kaptein'], r['visekaptein'])
        assert sorted(ellever + benk) == sorted(laget) and kap in ellever and vise in ellever and kap != vise
        assert pos[ellever[0]] == 1 and pos[benk[0]] == 1
        runde = []
        for x in xp:
            if chip == 'BB':       # alle teller: beste kaptein og vise velges fritt blant de 15 etter blandingen av settene
                snitt = {p: sum(y[p, g] for y in xp) / len(xp) for p in laget}
                kap, vise = max(itertools.permutations(laget, 2), key=lambda z: snitt[z[0]] + (1 - pp[z[0], g]) * snitt[z[1]])
            runde.append(forventet([pos[p] for p in laget], [x[p, g] for p in laget], [pp[p, g] for p in laget],
                                   [laget.index(p) for p in ellever], [laget.index(p) for p in benk], laget.index(kap),
                                   laget.index(vise), chip == 'BB', trippel) - trekk)
        total = [a + b for a, b in zip(total, runde)]
        logg.append(dict(gw=g, chip=chip, poeng=runde, trekk=trekk, bank=bank, FT=ft))
    return total, logg
