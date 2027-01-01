"""Wildcard og Triple Captain sammen med Bench Boost og Free Hit: chipkalender, chipvalg og chipdatoer per alternativ.

Bygget 1. januar 2027, før R20 (samarbeid/modell/wc-tc/rapport.md). Brukes bare når WC eller TC er tilgjengelig; ellers regner
kjor.py nøyaktig som før. Bygger videre på `Motor.standardanalyse`, som er uten WC og TC.

Begreper:
  handling : det som gjøres nå: A (rull), B, C, D3, D4 (1-4 bytter) eller `A_WC<runde>` (Wildcard nå)
  kalender : {'WC': runde, 'FH': runde, 'BB': runde, 'TC': runde}, None = ikke brukt i horisonten. Høyst én chip per runde.
  celle    : én bane (handling, WC-runde, FH-runde). BB og TC endrer ikke banen, så alle par av dem leses av samme bane.

Motoren gir ingen verdi til en chip som er spart når horisonten slutter. Derfor er «ikke brukt i horisonten» et eget
alternativ for hver chip i `chipvalg`: gevinsten mot det er det chipen må være verdt senere for at det skal lønne seg å spare den.
"""
import numpy as np

from motor import WC_BENK

CHIPS = ['WC', 'FH', 'BB', 'TC']
IKKE_BRUKT = 'ikke brukt'


class Kalender:
    """Alle cellene for en analyse, med mellomlager slik at samme bane aldri regnes to ganger."""

    def __init__(self, m):
        self.m = m
        self.lager = {}
        self.celler = []

    def celle(self, s, wc, fh, handling=''):
        """Banen fra troppen s (etter rundens bytter) med Wildcard i runde wc og Free Hit i runde fh, som totaler og gevinster."""
        m = self.m
        nokkel = (tuple(int(i) for i in s), wc, fh)
        if nokkel not in self.lager:
            p = m.bane(s, fh=fh, wc=wc)
            bb, tc = np.array(p['boost']), np.array(p.get('trippel', np.full((m.H, 2), np.nan)))
            ledig = [g for g in m.GWS if g not in (wc, fh)]
            # Gevinst i blandingen per runde; siste plass er «ikke brukt». Ulovlige runder har -inf.
            B, T = np.full(m.H + 1, -np.inf), np.full(m.H + 1, -np.inf)
            B[m.H] = T[m.H] = 0.
            for g in ledig:
                if g in m.bb_runder:
                    B[g - m.g0] = m.bland(bb[g - m.g0])
                if g in m.tc_runder:
                    T[g - m.g0] = m.bland(tc[g - m.g0])
            self.lager[nokkel] = dict(tropp=s, WC=wc, FH=fh, uten=np.array(p['total_uten_BB']), bb=bb, tc=tc, B=B, T=T,
                                      trekk=[r['trekk'] for r in p['rows']], ut=p['rows'][0]['ut'], inn=p['rows'][0]['inn'])
        return dict(self.lager[nokkel], handling=handling)

    def total(self, c, bb, tc):
        """[codex, repo_hybrid] for cellen c med BB i runde bb og TC i runde tc (None = ikke brukt)."""
        g0 = self.m.g0
        return c['uten'] + (0 if bb is None else c['bb'][bb - g0]) + (0 if tc is None else c['tc'][tc - g0])

    def beste_par(self, c, krav):
        """Beste (blanding, BB, TC) for cellen c. krav: {'BB': runde eller None, 'TC': ...}; en chip som ikke står der, er fri."""
        H, g0 = self.m.H, self.m.g0
        B, T = c['B'], c['T']
        v = []
        for chip, x in (('BB', B), ('TC', T)):
            if chip in krav:
                i = H if krav[chip] is None else krav[chip] - g0
                x = np.where(np.arange(H + 1) == i, x, -np.inf)
            v.append(x)
        M = v[0][:, None] + v[1][None, :]
        M[np.arange(H), np.arange(H)] = -np.inf          # BB og TC i samme runde
        b, t = np.unravel_index(M.argmax(), M.shape)
        if M[b, t] == -np.inf:
            return None
        return float(self.m.bland(c['uten']) + M[b, t]), None if b == H else g0 + int(b), None if t == H else g0 + int(t)

    def beste(self, krav, celler=None):
        """Beste plan som oppfyller krav {chip: runde, eller None for ikke brukt}. Chips som ikke står i krav, er frie.

        Returnerer dict(celle, WC, FH, BB, TC, sum=[codex, repo_hybrid], blend), eller None når ingen plan er lovlig."""
        best = None
        for c in self.celler if celler is None else celler:
            if any(chip in krav and krav[chip] != c[chip] for chip in ('WC', 'FH')):
                continue
            r = self.beste_par(c, krav)
            if r is not None and (best is None or r[0] > best[0] + 1e-9):
                best = r + (c,)
        if best is None:
            return None
        blend, bb, tc, c = best
        return dict(celle=c, WC=c['WC'], FH=c['FH'], BB=bb, TC=tc, sum=self.total(c, bb, tc), blend=blend)


# ---------------------------------------------------------------- handlinger nå

def wc_naa(m, logg=print):
    """Wildcard i inneværende runde. Returnerer ({navn: tropp}, rader til byttesok_wc.csv).

    Kandidatene er heltallsforslag over de fire første rundene og hele horisonten (med og uten rundevekter), i begge poengsett
    og blandingen, og troppen `wc_tropp` ville bygget. De rangeres på hele banen, som byttekandidatene i `standardanalyse`.
    Med `behold` beholder `A_WC<runde>` de spillerne; `A_WC<runde>_fri` er beste tropp uten det kravet, når den selger noen.
    """
    m.lag_maler()
    fh = m.fh_start
    beholdt = [int(i) for i in m.ORIG if i in m.BEHOLD]
    fire, alle = ([g for g in runder if g != fh] for runder in (m.GWS[:4], m.GWS))
    tilgjengelig = np.ones(m.N, dtype=bool)
    tropper, rader = {}, []
    for navn, med in [(m.WC_NAA, beholdt)] + ([(m.WC_NAA + '_fri', [])] if beholdt else []):
        m.FH = fh
        kand = list(m.WC_MALER[m.g0]) + m.wc_forslag(fire, med) + m.wc_forslag(alle, med, benk=WC_BENK[:1])
        kand.append(m.wc_tropp(m.g0, m.ORIG, m.SALES, m.u.bank, m.BLEND, m.PP, tilgjengelig, behold=med))
        kand = np.unique(np.array(kand), axis=0)
        kand = kand[np.isin(kand, med).sum(axis=1) == len(med)]
        rangert = []
        for s in kand:
            p = m.bane(s, fh=fh, wc=m.g0)
            bb, tc = m.velg_bb_tc(p)
            rangert.append((float(m.bland(m.total(p, bb, tc))), s))
            rader.append(sokrad(m, navn, s, m.g0, fh, bb, tc, rangert[-1][0]))
        best = max(rangert, key=lambda z: z[0])[1]
        if not any(np.array_equal(best, s) for s in tropper.values()):
            tropper[navn] = best
        logg('Wildcard nå (%s): %d kandidater' % (navn, len(kand)))
    return tropper, rader


def sokrad(m, handling, s, wc, fh, bb, tc, score):
    """Rad til byttesok_wc.csv."""
    return dict(handling=handling, WC=wc, FH='' if fh is None else fh, BB='' if bb is None else bb, TC='' if tc is None else tc,
                bytter=len(set(s) - set(m.ORIG)), ut=m.u.navn(sorted(set(m.ORIG) - set(s))),
                inn=m.u.navn(sorted(set(s) - set(m.ORIG))), score=score)


def handlinger_for(m, sok, wc, antall=3):
    """Beste bytter nå når Wildcard kommer i runde wc (etter inneværende): {antall bytter: tropp}, og rader til søkefilen.

    Byttene nå trenger bare å virke fram til runden før. Kandidatene fra standardsøket sorteres derfor på poengene fram til
    dit, og de `antall` beste (og standardvalget) rangeres på hele banen med Wildcard.
    """
    fh = m.fh_start if m.fh_start != wc else next((g for g in m.fh_runder if g not in (m.g0, wc)), None)
    k = wc - m.g0
    valgt, rader = {}, []
    for n, rangert in sok.items():
        fram = sorted(rangert, key=lambda z: -m.bland(np.array(z[2]['normal'])[:k].sum(axis=0)))
        kand = {tuple(z[1]): z[1] for z in fram[:antall] + rangert[:1]}
        vurdert = []
        for s in kand.values():
            p = m.bane(s, fh=fh, wc=wc)
            bb, tc = m.velg_bb_tc(p)
            vurdert.append((float(m.bland(m.total(p, bb, tc))), s))
            rader.append(sokrad(m, m.etikett(n), s, wc, fh, bb, tc, vurdert[-1][0]))
        valgt[n] = max(vurdert, key=lambda z: z[0])[1]
    return valgt, rader


# ---------------------------------------------------------------- hele analysen

def analyser(m, res, fast=None, logg=print):
    """Chipkalenderen for WC, FH, BB og TC. res: resultatet fra `standardanalyse`. fast: `felles_chip` fra oppsettet.

    Returnerer dict med kalender (Kalender-objektet), wc_naa {navn: tropp}, handlinger {WC-runde: {antall bytter: tropp}},
    felles (kalenderen alternativene sammenlignes på), felles_plan (beste plan på den), sok (rader).
    """
    g0 = m.g0
    K = Kalender(m)
    handlinger = {None: dict(res['valgt'])}
    naa, sokrader = (wc_naa(m, logg) if m.WC_NAA else ({}, []))
    for w in m.wc_runder:
        if w == g0:
            handlinger[w] = {'WC': naa[m.WC_NAA]}
        else:
            handlinger[w], rader = handlinger_for(m, res['sok'], w)
            sokrader += rader
    logg('Handlinger per Wildcard-runde ferdig')
    for w, valgt in handlinger.items():
        for n, s in valgt.items():
            navn = m.WC_NAA if n == 'WC' else m.etikett(n)
            fhs = [f for f in m.fh_runder if f != w and (f != g0 or (n != 'WC' and m.uten_bytter(s)))]
            for f in fhs + [None]:
                K.celler.append(K.celle(s, w, f, navn))
    logg('Chipkalender ferdig: %d baner' % len(K.lager))
    # Felles kalender: beste plan som ikke har Wildcard eller Free Hit nå (de er egne alternativer). Faste valg går foran.
    krav = {k: v for k, v in (fast or {}).items()}
    senere = [c for c in K.celler if c['WC'] != g0 and c['FH'] != g0]
    plan = K.beste(krav, senere)
    if plan is None:
        raise ValueError('felles_chip %s gir ingen lovlig chipkalender' % (krav,))
    return dict(kalender=K, wc_naa=naa, handlinger=handlinger, sok=sokrader, felles_plan=plan,
                felles={c: plan[c] for c in CHIPS})


def datoer(K, s, egne, felles):
    """Chipkalenderen for ett alternativ med troppen s: de felles datoene, men alternativets egne chips går foran.

    egne: f.eks. {'WC': 20} for Wildcard nå, eller {'TC': None} for ikke brukt. En felles dato som havner i samme runde som en
    egen chip, flyttes til den beste ledige runden for dette alternativet (None når det ikke finnes noen).
    """
    m = K.m
    opptatt = {g for g in egne.values() if g is not None}
    krav = dict(egne)
    for chip in CHIPS:
        if chip not in krav and felles[chip] not in opptatt:
            krav[chip] = felles[chip]
    valg = {}
    for chip, runder in (('WC', m.wc_runder), ('FH', m.fh_runder)):
        valg[chip] = [krav[chip]] if chip in krav else [g for g in runder if g != m.g0 and g not in opptatt] + [None]
    celler = [K.celle(s, w, f) for w in valg['WC'] for f in valg['FH'] if w is None or w != f]
    plan = K.beste(krav, celler)
    if plan is None:
        raise ValueError('Chipdatoene %s er ikke lovlige sammen' % (krav,))
    return {c: plan[c] for c in CHIPS}


# ---------------------------------------------------------------- tabeller

def kalenderrader(K):
    """chipkalender.csv: én rad per bane (handling, WC, FH) med beste BB og TC, best først."""
    m, rader = K.m, []
    for c in K.celler:
        r = K.beste([], [c])
        rader.append(dict(handling=c['handling'], **{k: tom(r[k]) for k in CHIPS}, codex=r['sum'][0], repo_hybrid=r['sum'][1],
                          blend=r['blend'], blend_uten_BB_TC=float(m.bland(c['uten'])),
                          gevinst_BB=0. if r['BB'] is None else float(c['B'][r['BB'] - m.g0]),
                          gevinst_TC=0. if r['TC'] is None else float(c['T'][r['TC'] - m.g0]),
                          trekk_totalt=sum(c['trekk']), ut=m.u.navn(m.u.ix[i] for i in c['ut']),
                          inn=m.u.navn(m.u.ix[i] for i in c['inn'])))
    return sorted(rader, key=lambda r: -r['blend'])


def tom(v):
    return '' if v is None else v


def chipvalg(K, felles):
    """chipvalg.csv: hver chip i hver lovlige runde, og «ikke brukt» i horisonten. Beste handling nå for hver rad.

    sammenligning = 'felles': de andre chipsene står på de felles datoene. Kolliderer en av dem med raden, flyttes den til sin
                    beste ledige runde (kolonnen `flyttet`).
    sammenligning = 'beste' : de andre chipsene står på sine beste datoer for raden.
    gevinst_*: mot «ikke brukt» i samme gruppe. Det er hva chipen må være verdt etter horisonten for at sparing skal lønne seg.
    runder_teller: antall runder i horisonten chipen virker i. En sen Wildcard får kreditt for færre runder enn en tidlig.
    """
    m, rader = K.m, []
    for gruppe in ('felles', 'beste'):
        for chip, runder in (('WC', m.wc_runder), ('FH', sorted(m.fh_runder)), ('BB', sorted(m.bb_runder)), ('TC', m.tc_runder)):
            if not runder:
                continue
            blokk = []
            for g in runder + [None]:
                krav, flyttet = {chip: g}, []
                if gruppe == 'felles':
                    for annen in CHIPS:
                        if annen != chip:
                            if felles[annen] is not None and felles[annen] == g:
                                flyttet.append(annen)
                            else:
                                krav[annen] = felles[annen]
                plan = K.beste(krav)
                if plan is None:        # f.eks. Free Hit nå når felles Wildcard bare finnes i planer med bytter nå
                    continue
                c = plan['celle']
                blokk.append(dict(
                    sammenligning=gruppe, chip=chip, runde=IKKE_BRUKT if g is None else g, handling=c['handling'],
                    **{k: tom(plan[k]) for k in CHIPS}, codex=plan['sum'][0], repo_hybrid=plan['sum'][1], blend=plan['blend'],
                    flyttet=' '.join(flyttet),
                    runder_teller=0 if g is None else m.slutt - g + 1 if chip == 'WC' else 1,
                    ut=m.u.navn(m.u.ix[i] for i in c['ut']), inn=m.u.navn(m.u.ix[i] for i in c['inn'])))
            uten = next(r for r in blokk if r['runde'] == IKKE_BRUKT)
            for r in blokk:
                gev = {'gevinst_' + k: r[k] - uten[k] for k in ('codex', 'repo_hybrid', 'blend')}
                rader.append({**{k: r[k] for k in list(r)[:11]}, **gev, **{k: r[k] for k in list(r)[11:]}})
    return rader


def trippeltabell(m, planer, kalendere):
    """trippel_kaptein.csv: gevinsten av Triple Captain i hver runde for hvert alternativ, med kaptein og vise.

    kalendere: {navn: {'WC','FH','BB','TC'}}. `opptatt_av`: chipen alternativet alt bruker i runden (da kan TC ikke brukes der).
    """
    u, rader = m.u, []
    for navn, p in planer.items():
        k = kalendere[navn]
        for r in p['rows']:
            if r['gw'] not in m.tc_runder:
                continue
            opptatt = next((c for c in ('WC', 'FH', 'BB') if k[c] == r['gw']), '')
            v = r.get('tc_gevinst')
            rader.append(dict(alternativ=navn, runde=r['gw'], valgt=int(k['TC'] == r['gw']), opptatt_av=opptatt,
                              kaptein=u.E[r['tc_kaptein']]['web_name'] if v else '', vise=u.E[r['tc_visekaptein']]['web_name'] if v else '',
                              gevinst_codex=v[0] if v else '', gevinst_repo_hybrid=v[1] if v else '',
                              gevinst_blend=float(m.bland(v)) if v else ''))
    return rader


def sammendrag(rader, g0):
    """Til kontroll.json: per chip gevinsten nå, beste senere runde og hva «ikke brukt» betyr, fra de «beste» radene."""
    ut = {}
    for chip in CHIPS:
        r = [x for x in rader if x['chip'] == chip and x['sammenligning'] == 'beste']
        if not r:
            continue
        naa = next((x for x in r if x['runde'] == g0), None)
        senere = [x for x in r if x['runde'] not in (g0, IKKE_BRUKT)]
        b = max(senere, key=lambda x: x['blend']) if senere else None
        ut[chip] = dict(gevinst_naa=None if naa is None else round(naa['gevinst_blend'], 2),
                        beste_senere=None if b is None else b['runde'],
                        gevinst_beste_senere=None if b is None else round(b['gevinst_blend'], 2))
    return ut
