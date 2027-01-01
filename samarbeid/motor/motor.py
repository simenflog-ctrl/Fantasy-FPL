"""Motor: byttesøk, rullerende byttepolitikk, Free Hit, eierbane og alternativtabeller.

Flyttet fra samarbeid/gw10/codex/modell.py linje 292-475 og 482-559 (uten rapporttekst). Algoritmene er uendret;
tall som sto i koden (runde 10, slutt 19, budsjett 995, bank 4, FH 16) er blitt parametre.

Begreper:
  tropp s      : 15 interne indekser sortert på (posisjon, indeks), se lag.py
  sv           : salgsverdi per spiller (tideler); for spillere som ikke eies = kjøpspris
  eierbane     : én gjennomkjøring av hele horisonten med samme byttepolitikk (`bane`)
  byttepolitikk: hver runde vurderes bytter ut fra de neste fire rundene; et gratisbytte må gi mer enn 1 poeng,
                 et betalt bytte mer enn 5 (`rullering`)
  poengsett    : kolonne 0 = codex, kolonne 1 = repo_hybrid. Blanding = vekt*codex + (1-vekt)*repo_hybrid.
  Free Hit nå  : Free Hit i inneværende runde (bygget 1. des 2026). Eget lag for runden, deretter tilbake til dagens
                 tropp. Byttene i runden blir en del av Free Hit-laget, så bare planen uten faste bytter nå kan bruke
                 den; den heter `FH_NAA` (f.eks. «A_FH14») i tabellene der alternativene sammenlignes.
  Wildcard     : varig ny tropp i én runde, uten trekk (bygget 1. jan 2027). Gratisbyttene står uendret gjennom runden.
                 I inneværende runde er WC-troppen banens `initial` (planen `WC_NAA`, f.eks. «A_WC20»); senere i horisonten
                 bygger `wc_tropp` den inne i banen. Byttepolitikken før runden ser bare fram til den.
  Triple Captain: kapteinen teller tre ganger i én runde. Påvirker verken eierskap eller bytter, så én bane gir
                 gevinsten for alle TC-runder (`trippel`), slik den gir totalen for alle BB-runder.
  Uten wc_runder og tc_runder er alle tall de samme som før 1. januar 2027. Valg av chipdatoer på tvers av alle fire
  chipsene ligger i chips.py.
"""
import tempfile
from collections import Counter

import numpy as np
import pulp

from lag import LUT, PERMS, FORMS, select, obj_batch
from uke import heltall, vindu_slutt

SETT = ['codex', 'repo_hybrid']
INGEN = -1          # «ingen Bench Boost-kolonne» i funksjonene som tar en BB-kolonne
BLOKK = {1: (0, 2), 2: (2, 7), 3: (7, 12), 4: (12, 15)}     # plassene i troppen per posisjon, se lag.py
CHIPNAVN = {'WC': 'Wildcard', 'FH': 'Free Hit', 'BB': 'Bench Boost', 'TC': 'Triple Captain'}
# Benkevekter (keeper, utespiller) i heltallsmalene for Wildcard: omtrent hvor ofte en benkespiller teller. De lager bare
# forslag; troppen velges med eksakte autobytter.
WC_BENK = [(.03, .08), (.05, .15)]
# Wildcard-troppen velges som om den blir stående, men det byttes videre hver uke. Runder langt fram teller derfor mindre:
# 0,8 per runde ga i snitt 0,56 poeng (SE 0,24) bedre baner enn like vekter (samarbeid/modell/wc-tc/rapport.md).
WC_VEKT = .8


def per_navn(v, navn):
    """Chiprunden for alternativet `navn`: v er én runde (eller None) for alle, eller {navn: runde}."""
    return v[navn] if isinstance(v, dict) else v


class Motor:
    def __init__(self, u, pr, ft=2, vekt=.5, bb_runder=None, fh_runder=None, fh_start=None, tmp=None, behold=None,
                 wc_runder=None, tc_runder=None):
        """u: Uke. pr: resultat fra poeng.prognose. ft: gratisbytter nå.

        bb_runder / fh_runder: runder der chipen lovlig kan brukes (tom liste = ikke tilgjengelig), alle i horisonten.
        Standard: BB i alle runder i horisonten, FH fra og med neste runde. FH kan også stå i inneværende runde
        (Free Hit nå, se modulteksten og `bane`); den kommer da i tillegg til planene, den endrer ikke tallene deres.
        fh_start: FH-runden som antas mens byttekandidater lages og rangeres (rutenettet finner den beste etterpå).
                  Aldri inneværende runde: kandidatene har bytter nå. Standard: første tilgjengelige runde etter den.
        behold: spiller-ID-er byttepolitikken ikke selger i senere runder så lenge de er tilgjengelige (Ødegaard-regelen,
                motorpunkt 3 fra R13). Søket og Claudes alternativer kan selge dem nå. Standard: ingen, og da er tallene
                de samme som før. Et Wildcard senere i horisonten beholder dem også.
        wc_runder / tc_runder: runder der Wildcard og Triple Captain lovlig kan brukes, alle i horisonten. Standard: ingen
                (i motsetning til BB og FH), slik at eldre kall gir de samme tallene.
        """
        # Samme grenser som kjor.kontroller_oppsett, slik at direkte bruk av Motor heller ikke regner stille på
        # ugyldige verdier (Codex' kontroll 21. nov, F1, F2 og F7).
        assert u.slutt <= vindu_slutt(u.g0), \
            'Horisonten (til runde %d) går forbi chipvinduet, som slutter i runde %d' % (u.slutt, vindu_slutt(u.g0))
        assert heltall(ft) is not None and 0 <= heltall(ft) <= 5, 'Gratisbytter må være et heltall 0-5, ikke %r' % (ft,)
        assert np.isfinite(float(vekt)) and 0 <= float(vekt) <= 1, 'Vekten på codex må ligge i [0, 1], ikke %r' % (vekt,)
        self.u = u
        self.g0, self.slutt, self.H, self.N, self.GWS = u.g0, u.slutt, u.H, u.N, u.GWS
        self.POS, self.TEAM, self.COST, self.SALES, self.ORIG = u.POS, u.TEAM, u.COST, u.SALES, u.ORIG
        self.M = np.array([pr.XP, pr.REPO])
        self.vekt = float(vekt)
        self.BLEND = self.bland(self.M)
        self.PP = pr.PP.copy()
        self.UI = pr.UI
        # Kjøpsuniverset for Free Hit-laget nå ser på inneværende runde (Codex' kontroll 1. des, F2); UI ser på neste.
        self.UI_NAA = getattr(pr, 'UI_naa', pr.UI)
        self.ft = heltall(ft)
        # En oppgitt chiprunde utenfor horisonten ble før filtrert bort uten melding (Codex' kontroll 23. nov, F7).
        for navn, runder in (('BB', bb_runder), ('FH', fh_runder), ('WC', wc_runder), ('TC', tc_runder)):
            utenfor = sorted(set(g for g in (runder or []) if g not in u.GWS))
            assert not utenfor, '%s-runde %s ligger utenfor horisonten %d-%d' % (navn, utenfor, u.g0, u.slutt)
        self.bb_runder = list(u.GWS) if bb_runder is None else list(bb_runder)
        self.fh_runder = list(u.GWS[1:]) if fh_runder is None else list(fh_runder)
        self.wc_runder = sorted(wc_runder or [])
        self.tc_runder = sorted(tc_runder or [])
        senere = [g for g in self.fh_runder if g != u.g0]
        self.fh_start = fh_start if fh_start is not None else (senere[0] if senere else None)
        assert self.fh_start is None or self.fh_start in self.fh_runder, \
            'fh_start %s er ikke blant de tilgjengelige FH-rundene %s' % (self.fh_start, self.fh_runder)
        assert self.fh_start != u.g0, ('fh_start kan ikke være inneværende runde (%d): søket rangerer planer med bytter '
                                       'nå, og de kan ikke ha Free Hit nå' % u.g0)
        # Free Hit nå: egen plan uten faste bytter nå, med dette navnet i tabellene (None = ikke tilgjengelig).
        self.FH_NAA = 'A_FH%d' % u.g0 if u.g0 in self.fh_runder else None
        # Wildcard nå: egen plan der rundens bytter er frie (None = ikke tilgjengelig).
        self.WC_NAA = 'A_WC%d' % u.g0 if u.g0 in self.wc_runder else None
        self.FH = None
        self.TEMPLATES = []
        self.MALER_NAA = []
        self.WC_MALER = {}
        self.tmp = tmp or tempfile.gettempdir()
        ukjent = [p for p in (behold or []) if heltall(p) is None or heltall(p) not in u.ix]
        assert not ukjent, 'behold: ukjente spiller-ID-er %s' % ukjent
        self.BEHOLD = frozenset(u.ix[heltall(p)] for p in (behold or []))

    # ------------------------------------------------------------ små hjelpere

    def bland(self, v):
        """Blanding av de to poengsettene langs første akse (v[0] = codex, v[1] = repo_hybrid)."""
        return self.vekt * v[0] + (1 - self.vekt) * v[1]

    def ordered(self, ss):
        return np.array(sorted(set(int(i) for i in ss), key=lambda i: (self.POS[i], i)), dtype=np.int64)

    def legal(self, s):
        assert len(s) == len(set(s)) == 15
        assert [int(sum(self.POS[s] == k)) for k in range(1, 5)] == [2, 5, 5, 3]
        assert max(Counter(self.TEAM[s]).values()) <= 3

    def maske(self, s):
        """Boolsk oppslag over alle spillere: sann for dem i troppen s."""
        m = np.zeros(self.N, dtype=bool)
        m[s] = True
        return m

    def uten_bytter(self, s):
        """Sann når troppen s er dagens tropp (ingen faste bytter nå)."""
        return set(int(i) for i in s) == set(int(i) for i in self.ORIG)

    def fh_valg(self, s):
        """FH-rundene en plan som starter med troppen s kan bruke, i fh_runder-rekkefølge (None = ingen Free Hit).

        Inneværende runde bare når s er dagens tropp: byttene i runden blir en del av Free Hit-laget og går tilbake
        etter runden, så faste bytter nå og Free Hit nå kan ikke kombineres. Uten Free Hit nå er listen den samme som
        før 1. desember (fh_runder, eller [None] når FH ikke er tilgjengelig).
        """
        senere = [g for g in self.fh_runder if g != self.g0]
        naa = [self.g0] if self.FH_NAA and self.uten_bytter(s) else []
        return naa + (senere or [None])

    def bb_valg(self, fh):
        """BB-rundene en bane med Free Hit i runde fh kan bruke (None = ingen BB). BB og FH kan ikke stå i samme runde, og
        er det ingen BB-runde igjen, regnes banen uten BB. Før 1. desember falt banen da ut av rutenettet (Codex'
        kontroll, F3); ellers er listen den samme som før."""
        return [b for b in self.bb_runder if b != fh] or [None]

    def tropp_etter(self, ut, inn):
        """Troppen etter å ha solgt `ut` og kjøpt `inn` (ID-er eller entydige navn)."""
        ut = {self.u.finn(x, self.ORIG) for x in ut}
        inn = {self.u.finn(x) for x in inn}
        assert ut <= set(self.ORIG), 'Selger en spiller som ikke er i troppen'
        s = self.ordered((set(self.ORIG) - ut) | inn)
        self.transact(self.ORIG, s, self.SALES, self.u.bank)      # feiler hvis ulovlig eller for dyrt
        return s

    # ------------------------------------------------------------ rask tilnærming og nabosøk

    def approx(self, ss, pred, pp, cols, bb=INGEN):
        """Rask, omtrentlig verdi av mange tropper (brukes bare til å sile kandidater; aldri til sluttall)."""
        ss = np.atleast_2d(ss)
        v = pred[ss][:, :, cols]
        ap = pp[ss][:, :, cols]
        cs = []
        chosenpp = []
        for sl in [slice(0, 2), slice(2, 7), slice(7, 12), slice(12, 15)]:
            order = np.argsort(-v[:, sl, :], axis=1)
            a = np.take_along_axis(v[:, sl, :], order, axis=1)
            p = np.take_along_axis(ap[:, sl, :], order, axis=1)
            cs.append(np.concatenate([np.zeros((len(ss), 1, len(cols))), np.cumsum(a, axis=1)], axis=1))
            chosenpp.append(np.concatenate([np.zeros((len(ss), 1, len(cols))), np.cumsum(1 - p, axis=1)], axis=1))
        best = np.zeros((len(ss), len(cols)))
        tot = v.sum(axis=1)
        cap = v.max(axis=1)
        for d, m, f in FORMS:
            xi = cs[0][:, 1] + cs[1][:, d] + cs[2][:, m] + cs[3][:, f]
            absent = chosenpp[1][:, d] + chosenpp[2][:, m] + chosenpp[3][:, f]
            benchpts = tot - xi - (cs[0][:, 2] - cs[0][:, 1])
            gain = benchpts * np.minimum(absent, 3) / 3 + (cs[0][:, 2] - cs[0][:, 1]) * chosenpp[0][:, 1]
            z = xi + cap + gain
            if bb in cols:
                z[:, cols.index(bb)] = tot[:, cols.index(bb)] + cap[:, cols.index(bb)]
            best = np.maximum(best, z)
        return best.sum(axis=1)

    def pools(self, pred, cols, avail, univers=None):
        """Kjøpskandidater per posisjon: de 12 beste over `cols` og de 4 billigste. univers: standard UI."""
        UI, POS, COST = self.UI if univers is None else univers, self.POS, self.COST
        result = []
        for k in range(1, 5):
            q = UI[(POS[UI] == k) & avail[UI]]
            v = pred[q][:, cols].sum(axis=1)
            top = q[np.argsort(-v, kind='stable')[:12]]
            cheap = q[np.lexsort((q, COST[q]))[:4]]
            result.append(np.array(sorted(set(top) | set(cheap)), dtype=np.int64))
        return result

    def neighbors(self, s, ps, sv, liquid):
        """Alle lovlige tropper som er ett bytte unna s, med kjøp fra ps (liste per posisjon).

        s må være sortert som `ordered` gir. Et bytte endrer bare blokken til én posisjon, så det holder å sortere den.
        Samme tropper i samme rekkefølge som før 1. januar 2027, bare raskere (`test_neighbors_som_foer`).
        """
        POS, TEAM = self.POS, self.TEAM
        ss = []
        clubs = np.bincount(TEAM[s], minlength=int(TEAM.max()) + 1)
        spent = sv[s].sum()
        eid = self.maske(s)
        for slot, out in enumerate(s):
            inc = ps[POS[out] - 1]
            inc = inc[~eid[inc]]
            inc = inc[(spent - sv[out] + sv[inc] <= liquid) & (clubs[TEAM[inc]] - (TEAM[inc] == TEAM[out]) < 3)]
            if len(inc):
                nye = np.repeat(s[None, :], len(inc), axis=0)
                nye[:, slot] = inc
                a, b = BLOKK[POS[out]]
                nye[:, a:b] = np.sort(nye[:, a:b], axis=1)
                ss.append(nye)
        return np.concatenate(ss) if ss else np.empty((0, 15), dtype=np.int64)

    def transact(self, s, new, sv, cash):
        """Gjennomfør byttene fra s til new. Returnerer (ny tropp, nye salgsverdier, ny bank)."""
        self.legal(new)
        out = set(s) - set(new)
        inn = set(new) - set(s)
        cash = int(cash + sum(sv[i] for i in out) - sum(self.COST[i] for i in inn))
        assert cash >= 0, 'Ikke råd til byttene'
        sv = sv.copy()
        for i in out | inn:
            sv[i] = self.COST[i]
        return new, sv, cash

    # ------------------------------------------------------------ byttepolitikk

    def rullering(self, g, s, sv, cash, ft, pred, pp, avail, wc=None):
        """Byttepolitikken i runde g: se fire runder fram, gjør bytter som lønner seg. (gw10: `rolling`)

        Returnerer (tropp, salgsverdier, bank, antall bytter, poengtrekk).
        """
        g0, S = self.g0, self.slutt
        end = min(S, g + 3, wc - 1 if (wc and wc > g) else S)
        cols = [h - g0 for h in range(g, end + 1) if h != self.FH]
        n = hits = 0
        if not cols:
            return s, sv, cash, n, hits
        for _ in range(min(5, ft + 1)):
            ps = self.pools(pred, cols, avail)
            liquid = int(cash + sv[s].sum())
            # behold: selges ikke så lenge de er i troppen og tilgjengelige (i en skadeverden kan de selges når de er ute).
            vern = [i for i in self.BEHOLD if i in s and avail[i]]
            nn = self.beholder(self.neighbors(s, ps, sv, liquid), vern)
            if not len(nn):
                break
            ap = self.approx(nn, pred, pp, cols)
            first = np.argsort(-ap)[:3]
            # Par der det første byttet finansierer det andre.
            ny = ~self.maske(s)
            if n < ft:
                extra = [q[ny[q].sum(axis=1) == 2] for q in (self.neighbors(nn[j], ps, sv, liquid) for j in first)]
                nn = np.concatenate([nn] + extra)
            nn = self.beholder(np.unique(nn, axis=0), vern)
            ap = self.approx(nn, pred, pp, cols)
            counts = ny[nn].sum(axis=1)
            valid = counts <= ft - n + 1
            nn = nn[valid]
            ap = ap[valid]
            counts = counts[valid]
            costhit = 4 * np.maximum(0, counts - (ft - n))
            rank = np.argsort(-(ap - costhit))
            short = nn[rank[:3]]
            counts = counts[rank[:3]]
            base = obj_batch(s[None, :], pred, pp, np.array(cols), INGEN, self.POS, LUT, PERMS)[0]
            vv = obj_batch(short, pred, pp, np.array(cols), INGEN, self.POS, LUT, PERMS)
            scores = vv - 4 * np.maximum(0, counts - (ft - n))
            j = scores.argmax()
            cnt = int(counts[j])
            gain = vv[j] - base
            paid = max(0, cnt - (ft - n))
            free = cnt - paid
            threshold = (0 if ft - n == 5 or g == S else free) + 5 * paid
            if gain <= threshold + 1e-7:
                break
            s, sv, cash = self.transact(s, short[j], sv, cash)
            n += cnt
            hits += 4 * paid
            if paid:
                break
        return s, sv, cash, n, hits

    @staticmethod
    def beholder(nn, vern):
        """Troppene i nn som har med alle spillerne i vern (uendret når vern er tom)."""
        return nn[np.isin(nn, vern).sum(axis=1) == len(vern)] if vern and len(nn) else nn

    def fh_tropp(self, g, s, sv, cash, pred, pp, avail):
        """Free Hit-laget i runde g: et helt nytt lag der bare runde g teller. (gw10: `renew` med fh=True)

        Free Hit nå (inneværende runde) kjøper fra UI_NAA, som ser på spilletiden i inneværende runde, og en spiller fra en
        annen rundes mal som ikke er i det universet, byttes ut som en utilgjengelig (Codex' kontroll, F2).
        Wildcard-grenen av `renew` ble aldri brukt i motoren og er erstattet av `wc_tropp` (1. jan 2027).
        """
        naa = g == self.g0
        POS, TEAM = self.POS, self.TEAM
        UI = self.UI_NAA if naa else self.UI
        kan = set(int(z) for z in UI)
        cols = [g - self.g0]
        ps = self.pools(pred, cols, avail, UI)
        liquid = int(cash + sv[s].sum())
        seeds = []

        def repair(template):
            cur = list(template)
            used = set(cur)
            clubs = Counter(TEAM[cur])
            for slot, i in enumerate(cur):
                if (avail[i] and (not naa or i in kan)) or i in s:
                    continue
                used.remove(i)
                clubs[TEAM[i]] -= 1
                cand = [int(z) for z in UI if avail[z] and POS[z] == POS[i] and z not in used and clubs[TEAM[z]] < 3]
                if not cand:
                    return None
                z = min(cand, key=lambda j: (sv[j], j))
                cur[slot] = z
                used.add(z)
                clubs[TEAM[z]] += 1
            a = self.ordered(cur)
            if sv[a].sum() > liquid:
                return None
            return a

        # Malene for inneværende runde brukes bare der, så Free Hit senere får de samme frøene som før 1. desember.
        for q in [s] + self.TEMPLATES + (self.MALER_NAA if naa else []):
            a = repair(q)
            if a is not None:
                seeds.append(a)
        cheap = []
        clubs = Counter()
        for k, n in [(1, 2), (2, 5), (3, 5), (4, 3)]:
            for i in sorted([int(z) for z in UI if POS[z] == k and avail[z]], key=lambda z: (sv[z], z)):
                if clubs[TEAM[i]] < 3:
                    cheap.append(i)
                    clubs[TEAM[i]] += 1
                    if sum(POS[z] == k for z in cheap) == n:
                        break
        if len(cheap) == 15 and sv[cheap].sum() <= liquid:
            seeds.append(self.ordered(cheap))
        assert seeds
        ss = np.unique(np.array(seeds), axis=0)
        ap = self.approx(ss, pred, pp, cols)
        ss = ss[np.argsort(-ap)[:4]]
        vv = obj_batch(ss, pred, pp, np.array(cols), INGEN, POS, LUT, PERMS)
        best = ss[vv.argmax()].copy()
        value = vv.max()
        for _ in range(3):
            nn = self.neighbors(best, ps, sv, liquid)
            if not len(nn):
                break
            ap = self.approx(nn, pred, pp, cols)
            nn = nn[np.argsort(-ap)[:3]]
            vv = obj_batch(nn, pred, pp, np.array(cols), INGEN, POS, LUT, PERMS)
            j = vv.argmax()
            if vv[j] <= value + 1e-7:
                break
            best = nn[j].copy()
            value = vv[j]
        self.legal(best)
        assert all(avail[i] or i in s for i in best)
        return self.ordered(best)

    def tilpass(self, mal, s, sv, liquid, verdi, avail):
        """Gjør en Wildcard-mal lovlig i tilstanden banen er i: erstatt spillere som er ute og ikke eies, og bytt deretter ned
        til kostnaden er innenfor `liquid`. verdi: forventet sum per spiller over rundene som teller. None hvis det ikke går.

        Malene er laget med dagens salgsverdier og uten fravær. Er en spiller solgt siden, koster han nåpris, så en mal kan
        bli noen tideler for dyr.
        """
        POS, TEAM = self.POS, self.TEAM
        cur = np.array(mal, dtype=np.int64)

        def valg(slot):
            """Lovlige erstattere for plassen (samme posisjon, klubbgrensen, tilgjengelig, ikke alt i laget)."""
            andre = np.delete(cur, slot)
            klubber = np.bincount(TEAM[andre], minlength=int(TEAM.max()) + 1)
            c = self.UI[(POS[self.UI] == POS[cur[slot]]) & avail[self.UI]]
            return c[~self.maske(cur)[c] & (klubber[TEAM[c]] < 3)]

        for slot in range(15):
            if avail[cur[slot]] or cur[slot] in s:
                continue
            c = valg(slot)
            if not len(c):
                return None
            raad = c[sv[c] <= liquid - (sv[cur].sum() - sv[cur[slot]])]
            cur[slot] = raad[np.argmax(verdi[raad])] if len(raad) else c[np.argmin(sv[c])]
        for _ in range(15):
            over = sv[cur].sum() - liquid
            if over <= 0:
                return self.ordered(cur)
            best = None
            for slot in range(15):
                c = valg(slot)
                c = c[sv[c] < sv[cur[slot]]]
                for z in c:
                    spart = min(over, sv[cur[slot]] - sv[z])      # først dem som dekker hele overskridelsen, så minst tap
                    rang = (-spart, verdi[cur[slot]] - verdi[z], int(z))
                    if best is None or rang < best[0]:
                        best = (rang, slot, z)
            if best is None:
                return None
            cur[best[1]] = best[2]
        return None

    def wc_maal(self, pred, g):
        """Prognosen vektet slik Wildcard-troppen i runde g velges: WC_VEKT^k for runde g + k, 0 for rundene før g."""
        k = np.arange(self.H) - (g - self.g0)
        return pred * np.where(k >= 0, WC_VEKT ** np.maximum(k, 0), 0.)[None, :]

    def wc_tropp(self, g, s, sv, cash, pred, pp, avail, behold=None):
        """Wildcard-troppen i runde g: de 15 som gir flest poeng fra runde g og ut horisonten (uten Free Hit-runden, og med
        rundene vektet som i `wc_maal`) hvis de blir stående, kjøpt for salgsverdi + bank. Byttepolitikken bytter videre
        etterpå.

        Frøene er troppen s og heltallsmalene for runden (`lag_wc_maler`), tilpasset fravær og budsjett. Den beste etter
        eksakte autobytter forbedres med ett og to bytter så lenge det hjelper. Spillere i `behold` som eies og er
        tilgjengelige, blir med (behold=() slår det av). Malene, ikke nabosøket, bærer kvaliteten
        (samarbeid/modell/wc-tc/rapport.md).
        """
        pred = self.wc_maal(pred, g)
        cols = [t for t in range(g - self.g0, self.H) if self.FH is None or t != self.FH - self.g0]
        tcols = np.array(cols)
        ps = self.pools(pred, cols, avail)
        liquid = int(cash + sv[s].sum())
        vern = [i for i in (self.BEHOLD if behold is None else behold) if i in s and avail[i]]
        verdi = pred[:, cols].sum(axis=1)

        def eksakt(ss):
            return obj_batch(ss, pred, pp, tcols, INGEN, self.POS, LUT, PERMS)

        maler = [self.tilpass(q, s, sv, liquid, verdi, avail) for q in self.WC_MALER[g]]
        ss = self.beholder(np.unique(np.array([s] + [a for a in maler if a is not None]), axis=0), vern)
        vv = eksakt(ss)
        best, value = ss[vv.argmax()], vv.max()
        for _ in range(15):
            en = self.beholder(self.neighbors(best, ps, sv, liquid), vern)
            if not len(en):
                break
            ap = self.approx(en, pred, pp, cols)
            kort = en[np.argsort(-ap)[:5]]
            vv = eksakt(kort)
            if vv.max() <= value + 1e-7:
                # Ingen enkeltbytter hjelper: prøv par, der det første er blant de beste eller frigjør minst 0,5 mill.
                rang = np.argsort(-ap)
                frigjor = rang[sv[best].sum() - sv[en[rang]].sum(axis=1) >= 5]
                forste = np.unique(np.concatenate([rang[:8], frigjor[:8]]))
                to = self.beholder(np.unique(np.concatenate([self.neighbors(en[j], ps, sv, liquid) for j in forste]),
                                             axis=0), vern)
                kort = to[np.argsort(-self.approx(to, pred, pp, cols))[:5]]
                vv = eksakt(kort)
                if vv.max() <= value + 1e-7:
                    break
            best, value = kort[vv.argmax()], vv.max()
        self.legal(best)
        assert sv[best].sum() <= liquid and all(avail[i] or i in s for i in best)
        return best.copy()

    def heltallsforslag(self, runder, nmoves=None, model=2, bb=None, univers=None, benk=None, med=(), fra=None):
        """Heltallsoptimering som FORESLÅR en tropp (gw10: `seed`). Alle sluttall regnes med eksakte autobytter.

        runder: rundene som teller. nmoves: nøyaktig antall bytter fra dagens tropp (None = fri tropp, for Free Hit).
        model: 0 = codex, 1 = repo_hybrid, 2 = blanding. univers: kjøpsuniverset for en fri tropp (standard UI).
        benk: (vekt for reservekeeper, vekt for utespillere på benken), for Wildcard-malene. med: spillere som skal være med.
        fra: Wildcard-runden når rundene skal vektes som i `wc_maal`.
        """
        POS, TEAM, ORIG, g0 = self.POS, self.TEAM, self.ORIG, self.g0
        candidates = sorted(set(self.UI) | set(ORIG)) if nmoves is not None else \
            list(self.UI if univers is None else univers)
        pred = self.BLEND if model == 2 else self.M[model]
        if fra is not None:
            pred = self.wc_maal(pred, fra)
        prob = pulp.LpProblem('motor', pulp.LpMaximize)
        x = pulp.LpVariable.dicts('s', candidates, cat='Binary')
        price = self.SALES.copy()
        for k, n in [(1, 2), (2, 5), (3, 5), (4, 3)]:
            prob += pulp.lpSum(x[i] for i in candidates if POS[i] == k) == n
        for t in self.u.T:
            prob += pulp.lpSum(x[i] for i in candidates if TEAM[i] == t) <= 3
        prob += pulp.lpSum(int(price[i]) * x[i] for i in candidates) <= self.u.budsjett
        if nmoves is not None:
            prob += pulp.lpSum(x[i] for i in candidates if i not in ORIG) == nmoves
        for i in med:
            prob += x[i] == 1
        obj = []
        for g in runder:
            y = pulp.LpVariable.dicts('xi' + str(g), candidates, cat='Binary')
            c = pulp.LpVariable.dicts('c' + str(g), candidates, cat='Binary')
            prob += pulp.lpSum(y.values()) == 11
            prob += pulp.lpSum(c.values()) == 1
            for i in candidates:
                prob += y[i] <= x[i]
                prob += c[i] <= y[i]
            for k, lo, hi in [(1, 1, 1), (2, 3, 5), (3, 2, 5), (4, 1, 3)]:
                prob += pulp.lpSum(y[i] for i in candidates if POS[i] == k) >= lo
                prob += pulp.lpSum(y[i] for i in candidates if POS[i] == k) <= hi
            obj.extend(float(pred[i, g - g0]) * ((x[i] if bb == g else y[i]) + c[i]) for i in candidates)
            if benk is not None:
                obj.extend(float(pred[i, g - g0]) * benk[0 if POS[i] == 1 else 1] * (x[i] - y[i]) for i in candidates)
        prob += pulp.lpSum(obj)
        solver = pulp.PULP_CBC_CMD(msg=False, timeLimit=8, gapRel=.0001, threads=1)
        solver.tmpDir = str(self.tmp)
        prob.solve(solver)
        s = self.ordered(i for i in candidates if x[i].value() is not None and x[i].value() > .5)
        self.legal(s)
        assert self.SALES[s].sum() <= self.u.budsjett
        if nmoves is not None:
            assert len(set(s) - set(ORIG)) == nmoves
        return s

    def lag_maler(self):
        """Free Hit-maler: beste frie tropp per runde i hvert poengsett. Må kjøres før `bane` med FH.

        TEMPLATES (runde 2 og utover i horisonten) er de samme som før 1. desember. Malene for inneværende runde
        (MALER_NAA) lages bare når Free Hit nå er tilgjengelig. Sett listen(e) til [] for å lage dem på nytt.
        Lager også Wildcard-malene når Wildcard er tilgjengelig.
        """
        self.lag_wc_maler()
        if not self.fh_runder:
            return
        if not self.TEMPLATES:
            for g in self.GWS[1:]:
                self.TEMPLATES.extend([self.heltallsforslag([g], model=m) for m in [0, 1, 2]])
        if self.FH_NAA and not self.MALER_NAA:
            self.MALER_NAA = [self.heltallsforslag([self.g0], model=m, univers=self.UI_NAA) for m in [0, 1, 2]]

    def wc_forslag(self, runder, med=(), modeller=(2, 0, 1), benk=WC_BENK, fra=None):
        """Frie heltallstropper for rundene i `runder`, én per poengsett og benkevekt. Dagens spillere kan alltid beholdes."""
        univers = sorted(set(int(i) for i in self.UI) | set(int(i) for i in self.ORIG))
        return [self.heltallsforslag(runder, model=m, univers=univers, benk=b, med=med, fra=fra) for m in modeller for b in benk]

    def lag_wc_maler(self):
        """WC_MALER {runde: [tropper]}: heltallsforslag for Wildcard i hver lovlige runde, over rundene fra og med den og ut
        horisonten (og uten `fh_start`, der Free Hit ventes). Med `behold` lages også maler der de spillerne er med."""
        beholdt = [int(i) for i in self.ORIG if i in self.BEHOLD]
        for g in self.wc_runder:
            if g in self.WC_MALER:
                continue
            alle = [h for h in self.GWS if h >= g]
            uten = [h for h in alle if h != self.fh_start]
            maler = []
            for med in [[]] + ([beholdt] if beholdt else []):
                maler += self.wc_forslag(alle, med, (2,), fra=g) + self.wc_forslag(alle, med, (0, 1), WC_BENK[:1], g)
                if uten and uten != alle:
                    maler += self.wc_forslag(uten, med, (2,), WC_BENK[:1], g)
            self.WC_MALER[g] = list(np.unique(np.array(maler), axis=0))

    # ------------------------------------------------------------ eierbane

    def bane(self, initial, ft0=None, fh=None, world=None, full=False, arrays=None, record=True, wc=None):
        """Kjør hele horisonten fra troppen `initial` (troppen ETTER rundens bytter). (gw10: `trajectory`)

        Samme byttepolitikk i alle senere runder. Bench Boost påvirker verken eierskap eller bytter, så én
        bane gir totalen for ALLE BB-runder (`alle_BB[runde - g0]` = [codex, repo_hybrid] med BB den runden).
        fh    : Free Hit-runde eller None. I inneværende runde (Free Hit nå) må `initial` være dagens tropp, fordi
                byttene i runden går tilbake etter den. Laget for runden bygges som ved Free Hit senere (`ny_tropp`), og
                tropp, salgsverdier, bank og gratisbytter står uendret til neste runde, også her som ved Free Hit senere
                (motorens antakelse om gratisbytter, se README).
        world : skadeverden (H, N): world[t, i] = første kolonne spilleren igjen er tilgjengelig, sett fra runde t
        full  : True = uttømmende elleversøk (hovedtabeller), False = kort liste (simulering)
        arrays: alternative poengsett (2, N, H), ellers motorens
        wc    : Wildcard-runde eller None. I inneværende runde er `initial` Wildcard-troppen: rundens bytter er frie. Senere
                bygger `wc_tropp` troppen ut fra det som er kjent da. Ingen trekk, og gratisbyttene står uendret til neste
                runde (sjekket 8. des 2026, samarbeid/gw15/claude/gratisbytter_etter_chip.py).

        Triple Captain påvirker heller ikke eierskapet: `trippel[runde - g0]` er gevinsten [codex, repo_hybrid] av å bruke den
        i runden, for rundene i tc_runder (NaN ellers, og i Free Hit- og Wildcard-runden).
        """
        g0, H, N, GWS, POS = self.g0, self.H, self.N, self.GWS, self.POS
        assert fh is None or fh in GWS, 'FH må ligge i horisonten'
        assert fh is None or fh in self.fh_runder, 'Free Hit i runde %s er ikke tilgjengelig (FH: %s)' % (fh, self.fh_runder)
        assert wc is None or wc in self.wc_runder, 'Wildcard i runde %s er ikke tilgjengelig (WC: %s)' % (wc, self.wc_runder)
        assert wc is None or wc != fh, 'Wildcard og Free Hit kan ikke brukes i samme runde (%s)' % wc
        if ft0 is None:
            ft0 = self.ft
        else:
            assert heltall(ft0) is not None and 0 <= heltall(ft0) <= 5, 'Gratisbytter må være et heltall 0-5, ikke %r' % (ft0,)
            ft0 = heltall(ft0)
        if fh == g0:
            assert self.uten_bytter(initial), ('Free Hit i inneværende runde: troppen går tilbake etter runden, så planen '
                                               'kan ikke ha faste bytter nå')
            assert ft0 >= 1, ('Free Hit i inneværende runde med 0 gratisbytter er ikke definert (0 betyr at byttene alt '
                              'er gjort i runden)')
        if wc == g0:
            assert ft0 >= 1, ('Wildcard i inneværende runde med 0 gratisbytter er ikke definert (0 betyr at byttene alt er '
                              'gjort i runden)')
        elif wc is not None:
            self.lag_wc_maler()
        self.FH = fh
        mats = self.M if arrays is None else arrays
        blend = self.bland(mats)
        s = self.ORIG.copy()
        sv = self.SALES.copy()
        cash = self.u.bank
        ft = ft0
        rr = []
        normal = []
        boost = []
        trippel = np.full((H, 2), np.nan)
        if world is None:
            world = np.zeros((H, N), dtype=np.int16)
        for t, g in enumerate(GWS):
            release = world[t]
            av = release <= t
            known = (np.arange(H)[None, :] >= release[:, None]) | av[:, None]
            pred = blend * known
            pp = self.PP * known
            before = s.copy()
            ftbefore = ft
            hit = n = 0
            if t == 0 and g == fh:
                # Free Hit nå: eget lag for runden; den faste troppen står (ingen transact, ingen trekk).
                active = self.fh_tropp(g, s, sv, cash, pred, pp, av)
            elif t == 0:
                n = len(set(initial) - set(s))
                s, sv, cash = self.transact(s, initial, sv, cash)
                active = s
                hit = 0 if g == wc else 4 * max(0, n - ft)
            elif g == fh:
                active = self.fh_tropp(g, s, sv, cash, pred, pp, av)
            elif g == wc:
                # Wildcard senere: fri, varig ombygging (ingen trekk).
                s, sv, cash = self.transact(s, self.wc_tropp(g, s, sv, cash, pred, pp, av), sv, cash)
                active = s
            else:
                s, sv, cash, n, hit = self.rullering(g, s, sv, cash, ft, pred, pp, av, wc)
                active = s
            z = select(active, pred[:, t], pp[:, t], POS, LUT, PERMS, full, False)
            zb = select(active, pred[:, t], pp[:, t], POS, LUT, PERMS, False, True)
            points = (mats[:, active, t] * known[active, t][None, :] * z[1][None, :]).sum(axis=1) - hit
            boosted = (mats[:, active, t] * known[active, t][None, :] * zb[1][None, :]).sum(axis=1) - hit
            rawbench = (mats[:, active[z[3]], t] * known[active[z[3]], t][None, :]).sum(axis=1)
            normal.append(points)
            boost.append(boosted - points)
            if g in self.tc_runder and g not in (fh, wc):
                zt = select(active, pred[:, t], pp[:, t], POS, LUT, PERMS, full, False, 2.)
                trippel[t] = (mats[:, active, t] * known[active, t][None, :] * zt[1][None, :]).sum(axis=1) - hit - points
            if g != fh and g != wc:      # en runde med Free Hit eller Wildcard gir ikke +1
                ft = min(5, max(0, ft - n) + 1)
            if record:
                ids = self.u.ids
                rr.append(dict(gw=g, chip='FH' if g == fh else 'WC' if g == wc else '', tropp=[ids[i] for i in active],
                               permanent=[ids[i] for i in s], elleve=[ids[active[j]] for j in z[2]],
                               benk=[ids[active[j]] for j in z[3]], kaptein=ids[active[z[4]]],
                               visekaptein=ids[active[z[5]]], vekter=z[1].tolist(), bb_vekter=zb[1].tolist(),
                               poeng=points.tolist(), bb_gevinst=(boosted - points).tolist(),
                               benk_brutto=rawbench.tolist(), inn=[ids[i] for i in sorted(set(active) - set(before))],
                               ut=[ids[i] for i in sorted(set(before) - set(active))], bank=cash / 10,
                               FT_for=ftbefore, FT_etter=ft, trekk=hit))
                if g in self.tc_runder and g not in (fh, wc):
                    rr[-1].update(tc_gevinst=trippel[t].tolist(), tc_vekter=zt[1].tolist(),
                                  tc_elleve=[ids[active[j]] for j in zt[2]], tc_benk=[ids[active[j]] for j in zt[3]],
                                  tc_kaptein=ids[active[zt[4]]], tc_visekaptein=ids[active[zt[5]]])
            self.legal(s)
            assert cash >= 0 and 1 <= ft <= 5
        normal = np.array(normal)
        boost = np.array(boost)
        totals = normal.sum(axis=0)[None, :] + boost
        for g in (fh, wc):
            if g is not None:
                totals[g - g0] = np.nan
        resultat = dict(FH=fh, FT=ft0, total_uten_BB=normal.sum(axis=0).tolist(), alle_BB=totals.tolist(),
                        normal=normal.tolist(), boost=boost.tolist(), rows=rr)
        if self.wc_runder:
            resultat['WC'] = wc
        if self.tc_runder:
            resultat['trippel'] = trippel.tolist()
        return resultat

    def total(self, p, bb, tc=None):
        """[codex, repo_hybrid] for banen p med Bench Boost i runde bb og Triple Captain i runde tc (None = uten).

        NaN hvis chipen ikke kan brukes i runden (den er opptatt av banens Free Hit eller Wildcard)."""
        v = np.array(p['total_uten_BB'] if bb is None else p['alle_BB'][bb - self.g0])
        if tc is None:
            return v
        assert tc in self.tc_runder, 'Triple Captain i runde %s er ikke tilgjengelig (TC: %s)' % (tc, self.tc_runder)
        assert tc != bb, 'Bench Boost og Triple Captain kan ikke brukes i samme runde (%s)' % tc
        return v + np.array(p['trippel'][tc - self.g0])

    def velg_bb(self, p):
        """Beste lovlige BB-runde for banen p etter blandingen, eller None hvis BB ikke er tilgjengelig."""
        kand = [g for g in self.bb_runder if g not in (p['FH'], p.get('WC'))]
        if not kand:
            return None
        return max(kand, key=lambda g: (self.bland(self.total(p, g)), -g))

    def velg_bb_tc(self, p):
        """Beste lovlige par (BB-runde, TC-runde) for banen p. None for en chip som ikke er tilgjengelig i noen ledig runde."""
        opptatt = (p['FH'], p.get('WC'))
        if not any(g not in opptatt for g in self.tc_runder):
            return self.velg_bb(p), None
        bbs = [g for g in self.bb_runder if g not in opptatt] or [None]
        par = [(b, t) for b in bbs for t in self.tc_runder if t not in opptatt and t != b]
        if not par:      # bare én ledig runde for begge: bruk den til det som er best, uten den andre chipen
            par = [(b, None) for b in bbs] + [(None, t) for t in self.tc_runder if t not in opptatt]
        return max(par, key=lambda z: (self.bland(self.total(p, *z)), -(z[0] or 0), -(z[1] or 0)))

    def alternativ(self, label, p, bb, gruppe=None, tc=None):
        """Én rad til alternativer.csv for banen p med BB i runde bb og TC i runde tc. (gw10: `alternative`)

        Kolonnene WC og TC er bare med når en av dem er tilgjengelig; tom = ikke brukt i horisonten."""
        g0, H = self.g0, self.H
        r = p['rows'][0]
        points = np.array(p['normal']).copy()
        if bb is not None:
            assert bb in self.bb_runder, 'Bench Boost i runde %s er ikke tilgjengelig' % bb
            assert bb != p['FH'], 'Bench Boost og Free Hit kan ikke brukes i samme runde (%s)' % bb
            assert bb != p.get('WC'), 'Bench Boost og Wildcard kan ikke brukes i samme runde (%s)' % bb
            points[bb - g0] += p['boost'][bb - g0]
        if tc is not None:
            assert tc in self.tc_runder, 'Triple Captain i runde %s er ikke tilgjengelig' % tc
            for navn, g in (('Free Hit', p['FH']), ('Wildcard', p.get('WC')), ('Bench Boost', bb)):
                assert tc != g, 'Triple Captain og %s kan ikke brukes i samme runde (%s)' % (navn, tc)
            points[tc - g0] += p['trippel'][tc - g0]
        z = dict(alternativ=label, gruppe=gruppe or label[0], FT=p['FT'], BB=bb if bb is not None else '',
                 FH=p['FH'] if p['FH'] is not None else '')
        if self.wc_runder or self.tc_runder:
            z.update(WC='' if p.get('WC') is None else p['WC'], TC='' if tc is None else tc)
        z.update(ut=self.u.navn(self.u.ix[i] for i in r['ut']), inn=self.u.navn(self.u.ix[i] for i in r['inn']),
                 ut_id=' '.join(str(i) for i in r['ut']), inn_id=' '.join(str(i) for i in r['inn']),
                 poengtrekk_runde=r['trekk'], poengtrekk_totalt=sum(q['trekk'] for q in p['rows']), bank_etter=r['bank'])
        for m, sett in enumerate(SETT):
            for suffix, n in [('runde', 1), ('4r', min(4, H)), ('horisont', H)]:
                z[sett + '_' + suffix] = float(points[:n, m].sum())
        z['blend_horisont'] = float(self.bland([z['codex_horisont'], z['repo_hybrid_horisont']]))
        z['modellspredning'] = abs(z['codex_horisont'] - z['repo_hybrid_horisont'])
        return z

    # ------------------------------------------------------------ sammensatte kjøringer

    def kandidater(self, maks_bytter=4):
        """Foreslå konkrete tropper med 0..maks_bytter bytter. Returnerer {antall bytter: [tropper]}.

        Heltallsforslag over tre horisonter og tre poengsett, pluss alle enkeltbytter og finansieringspar,
        silt med den raske tilnærmingen. Dette er forslag; rangeringen skjer i `standardanalyse`.
        """
        g0, H, GWS, POS, UI, ORIG, SALES = self.g0, self.H, self.GWS, self.POS, self.UI, self.ORIG, self.SALES
        budsjett = self.u.budsjett
        candidates = {0: [ORIG]}
        for n in range(1, maks_bytter + 1):
            seeds = []
            for runder in [[g0], GWS[:4], GWS]:
                for model in [0, 1, 2]:
                    seeds.append(self.heltallsforslag(runder, n, model))
            candidates[n] = list(np.unique(np.array(seeds), axis=0))
        allpools = [UI[POS[UI] == k] for k in range(1, 5)]
        fhcol = None if self.fh_start is None else self.fh_start - g0
        colsets = [[0], list(range(min(4, H))), [t for t in range(H) if t != fhcol]]
        singles = self.neighbors(ORIG, allpools, SALES, budsjett)
        if maks_bytter >= 1 and len(singles):
            for pred in [self.M[0], self.M[1], self.BLEND]:
                for cols in colsets:
                    ap = self.approx(singles, pred, self.PP, cols)
                    candidates[1].extend(singles[np.argsort(-ap)[:5]])
            candidates[1] = list(np.unique(np.array(candidates[1]), axis=0))
        if maks_bytter >= 2:
            pairs = []
            for one in candidates[1]:
                pairs.extend(q for q in self.neighbors(one, allpools, SALES, budsjett) if len(set(q) - set(ORIG)) == 2)
            if pairs:
                pairs = np.unique(np.array(pairs), axis=0)
                for pred in [self.M[0], self.M[1], self.BLEND]:
                    for cols in colsets:
                        ap = self.approx(pairs, pred, self.PP, cols)
                        candidates[2].extend(pairs[np.argsort(-ap)[:5]])
                candidates[2] = list(np.unique(np.array(candidates[2]), axis=0))
        return candidates

    @staticmethod
    def etikett(n):
        return 'A' if n == 0 else 'B' if n == 1 else 'C' if n == 2 else 'D' + str(n)

    def standardanalyse(self, maks_bytter=4, logg=print):
        """Hele den faste analysen (gw10 `main` uten rapport, Groß-test og skadesimulering).

        Returnerer dict med: kandidater, byttesok (rader), valgt {antall bytter: tropp}, rutenett (rader),
        fh (beste FH-runde i rutenettet blant dem alle planene kan bruke, altså ikke inneværende runde),
        fh_beste (beste FH-runde i hele rutenettet, også Free Hit nå), fh_naa (banen for Free Hit nå, eller None),
        planer {A, B, C, D3, D4: bane}, valg (beste etikett), bb, alternativer (rader, gruppe A-G), kapteiner (rader),
        fh_planer, kollisjon, sok ({antall bytter: [(poengsum, tropp, bane)], best først}).

        Wildcard og Triple Captain er ikke med her, også når de er tilgjengelige: chips.py bygger videre på resultatet.
        """
        g0, GWS, ORIG = self.g0, self.GWS, self.ORIG
        candidates = self.kandidater(maks_bytter)
        logg('Kandidater per antall bytter: ' + str({n: len(v) for n, v in candidates.items()}))
        self.lag_maler()
        chosen = {}
        sok = {}
        sokrader = []
        for n, ss in candidates.items():
            ranked = []
            for s in ss:
                p = self.bane(s, fh=self.fh_start)
                bb = self.velg_bb(p)
                score = self.bland(self.total(p, bb))
                ranked.append((score, s, p))
                sokrader.append(dict(bytter=n, ut=self.u.navn(set(ORIG) - set(s)), inn=self.u.navn(set(s) - set(ORIG)),
                                     BB=bb if bb is not None else '', score=score))
            ranked.sort(key=lambda z: -z[0])
            chosen[n] = ranked[0][1]
            sok[n] = ranked
        # Rutenett: alle lovlige par av FH- og BB-runde for hvert antall bytter, samme politikk i hver celle.
        # Free Hit nå er bare lovlig uten faste bytter nå, så den står bare i radene med 0 bytter (`fh_valg`).
        joint = []
        for n, s in chosen.items():
            for fh in self.fh_valg(s):
                p = self.bane(s, fh=fh)
                for bb in self.bb_valg(fh):
                    v = self.total(p, bb)
                    joint.append(dict(bytter=n, FH=fh if fh is not None else '', BB=bb if bb is not None else '',
                                      codex=v[0], repo_hybrid=v[1], blend=self.bland(v)))
        # Felles FH for A-D4: beste celle blant rundene alle planene kan bruke. Uten Free Hit nå er det alle cellene.
        fh = max((r for r in joint if r['FH'] != g0), key=lambda r: r['blend'])['FH']
        fh = None if fh == '' else fh
        fh_beste = max(joint, key=lambda r: r['blend'])['FH']
        fh_beste = None if fh_beste == '' else fh_beste
        logg('Rutenett ferdig; beste FH: ' + str(fh) +
             ('; beste i hele rutenettet er Free Hit nå (%d)' % g0 if fh_beste == g0 else ''))
        planer = {self.etikett(n): self.bane(s, fh=fh, full=True) for n, s in chosen.items()}
        valg = max(planer, key=lambda k: self.bland(self.total(planer[k], self.velg_bb(planer[k]))))
        valg_n = next(n for n in chosen if self.etikett(n) == valg)
        selected = planer[valg]
        bb = self.velg_bb(selected)
        alts = [self.alternativ(k, p, self.velg_bb(p)) for k, p in planer.items()]
        # E: valgt handling med hver BB-runde. F: valgt handling med hver FH-runde.
        for g in self.bb_runder:
            if g != fh:
                alts.append(self.alternativ('E_BB' + str(g), selected, g, 'E'))
        # Free Hit nå: dagens tropp med eget lag i inneværende runde. F-raden for inneværende runde er denne planen,
        # fordi de valgte byttene ikke kan kombineres med Free Hit nå.
        fh_naa = self.bane(ORIG, fh=g0, full=True) if self.FH_NAA else None
        fh_planer = {}
        for f in self.fh_runder:
            p = fh_naa if f == g0 else self.bane(chosen[valg_n], fh=f, full=True)
            fh_planer[str(f)] = p
            alts.append(self.alternativ('F_FH' + str(f), p, self.velg_bb(p), 'F'))
        # G: de fire beste kapteinsvalgene på nøyaktig den valgte elleveren.
        kapteiner = self.kapteintabell(selected, bb)
        for k in kapteiner:
            row = self.alternativ('G_' + k['navn'], selected, bb, 'G')
            for m, sett in enumerate(SETT):
                for suff in ['runde', '4r', 'horisont']:
                    row[sett + '_' + suff] += k['_delta'][m]
            row['blend_horisont'] = float(self.bland([row['codex_horisont'], row['repo_hybrid_horisont']]))
            row['modellspredning'] = abs(row['codex_horisont'] - row['repo_hybrid_horisont'])   # arvet gw10-feil
            alts.append(row)
        # BB i samme runde som beste FH: flytt FH til en reserverunde i begge sammenligningsbanene.
        # Reserverunden er aldri inneværende runde (den kan ikke kombineres med de valgte byttene).
        kollisjon = None
        andre = [g for g in self.fh_runder if g != fh and g != g0]
        if fh is not None and andre and fh in self.bb_runder:
            backup = self.fh_start if self.fh_start in andre else (fh - 1 if (fh - 1) in andre else andre[0])
            supplement = self.bane(chosen[valg_n], fh=backup, full=True)
            alts.append(self.alternativ('E_BB%d_FH%d' % (fh, backup), supplement, fh, 'E'))
            if g0 in self.bb_runder:
                alts.append(self.alternativ('E_BB%d_FH%d' % (g0, backup), supplement, g0, 'E'))
            kollisjon = dict(BB=fh, FH=backup, plan=supplement)
        for k in kapteiner:
            del k['_delta']
        return dict(kandidater=candidates, byttesok=sokrader, valgt=chosen, rutenett=joint, fh=fh, fh_beste=fh_beste,
                    fh_naa=fh_naa, planer=planer, valg=valg, valg_n=valg_n, bb=bb, alternativer=alts, kapteiner=kapteiner,
                    fh_planer=fh_planer, kollisjon=kollisjon, sok=sok)

    def kapteintabell(self, p, bb, antall=4):
        """De `antall` beste kapteinene (med beste vise) på elleveren i første runde av banen p."""
        u, M, PP, BLEND, g0 = self.u, self.M, self.PP, self.BLEND, self.g0
        r = p['rows'][0]
        s = self.ordered(u.ix[i] for i in r['tropp'])
        z = select(s, BLEND[:, 0], PP[:, 0], self.POS, LUT, PERMS, True, bb == g0)
        xi = z[2]
        caps = []
        for c in xi:
            v = max([j for j in xi if j != c], key=lambda j: BLEND[s[j], 0])
            extra = M[:, s[c], 0] + (1 - PP[s[c], 0]) * M[:, s[v], 0]
            caps.append((float(self.bland(extra)), int(c), int(v), extra))
        caps.sort(key=lambda t: t[:3], reverse=True)
        oldextra = M[:, s[z[4]], 0] + (1 - PP[s[z[4]], 0]) * M[:, s[z[5]], 0]
        rader = []
        for _, c, v, extra in caps[:antall]:
            e = u.E[u.ids[s[c]]]
            rader.append(dict(id=u.ids[s[c]], navn=e['web_name'], vise=u.E[u.ids[s[v]]]['web_name'],
                              codex=M[0, s[c], 0], repo_hybrid=M[1, s[c], 0], p_spiller=PP[s[c], 0],
                              ekstrakopi_codex=extra[0], ekstrakopi_repo=extra[1],
                              ekstrakopi_blend=float(self.bland(extra)), _delta=(extra - oldextra).tolist()))
        return rader

    def chipdatoer(self, tropper, bb, fh, plan_naa=None):
        """BB- og FH-runde per alternativ, som {navn: runde}: de felles rundene bb og fh for alle, men Free Hit nå
        (`FH_NAA`) har FH i inneværende runde. Står den felles BB-runden i inneværende runde, får Free Hit nå sin egen
        beste BB-runde i stedet (BB og FH kan ikke brukes i samme runde). plan_naa: banen for Free Hit nå, hvis den
        alt er regnet (`standardanalyse` gir den som `fh_naa`)."""
        bbs = {k: bb for k in tropper}
        fhs = {k: fh for k in tropper}
        if self.FH_NAA in tropper:
            fhs[self.FH_NAA] = self.g0
            if bb == self.g0:
                if plan_naa is None:
                    self.lag_maler()
                    plan_naa = self.bane(tropper[self.FH_NAA], fh=self.g0, full=True)
                bbs[self.FH_NAA] = self.velg_bb(plan_naa)
        return bbs, fhs

    def faste_planer(self, tropper, bb, fh, ft0=None, full=True, wc=None, tc=None):
        """Samme chipdatoer for alle alternativer (gw10 runde 2). tropper: {navn: tropp}. Returnerer (baner, rader).

        bb, fh, wc og tc: én runde (eller None) for alle, eller {navn: runde} fra `chipdatoer` eller chips.py (Free Hit nå og
        Wildcard nå har sine egne).
        """
        for k in tropper:
            assert per_navn(fh, k) is None or per_navn(fh, k) in self.fh_runder, \
                'Free Hit i runde %s er ikke tilgjengelig' % per_navn(fh, k)
        self.lag_maler()
        planer = {k: self.bane(s, ft0=ft0, fh=per_navn(fh, k), full=full, wc=per_navn(wc, k)) for k, s in tropper.items()}
        return planer, [self.alternativ(k, p, per_navn(bb, k), k, per_navn(tc, k)) for k, p in planer.items()]

    def rutenett_for(self, tropper):
        """Chiprutenett for vilkårlige tropper ({navn: tropp}), f.eks. Claudes egne alternativer.

        Samme regning som rutenettet i `standardanalyse`: alle lovlige par av FH- og BB-runde, samme byttepolitikk i
        hver celle. Gir hvert alternativ sin egen beste chipdato, ikke bare de felles datoene (Codex' kontroll, F11).
        Free Hit nå står bare med for et alternativ uten bytter nå (`fh_valg`).
        """
        self.lag_maler()
        rader = []
        for navn, s in tropper.items():
            n = len(set(s) - set(self.ORIG))
            for fh in self.fh_valg(s):
                p = self.bane(s, fh=fh)
                for bb in self.bb_valg(fh):
                    v = self.total(p, bb)
                    rader.append(dict(alternativ=navn, bytter=n, FH=fh if fh is not None else '',
                                      BB=bb if bb is not None else '', codex=v[0], repo_hybrid=v[1], blend=self.bland(v)))
        return rader

    def ft_folsomhet(self, tropper, bb, fh, ft_verdier, wc=None, tc=None):
        """Alternativtabellen på nytt for andre antall gratisbytter. bb, fh, wc og tc som i `faste_planer`."""
        rader = []
        for ft0 in ft_verdier:
            for k, s in tropper.items():
                p = self.bane(s, ft0=ft0, fh=per_navn(fh, k), full=True, wc=per_navn(wc, k))
                rader.append(self.alternativ(k, p, per_navn(bb, k), k, per_navn(tc, k)))
        return rader

    def kontroller_bane(self, p):
        """Regn banen på nytt fra spillerpoeng og vekter, og kontroller lovlighet. Returnerer største avvik."""
        u, g0 = self.u, self.g0
        feil = 0.
        for r in p['rows']:
            s = np.array([u.ix[i] for i in r['tropp']])
            self.legal(s)
            v = (self.M[:, s, r['gw'] - g0] * np.array(r['vekter'])[None, :]).sum(axis=1) - r['trekk']
            feil = max(feil, float(np.abs(v - np.array(r['poeng'])).max()))
            if 'tc_vekter' in r:
                v = (self.M[:, s, r['gw'] - g0] * np.array(r['tc_vekter'])[None, :]).sum(axis=1) - r['trekk']
                feil = max(feil, float(np.abs(v - np.array(r['poeng']) - np.array(r['tc_gevinst'])).max()))
        return feil
