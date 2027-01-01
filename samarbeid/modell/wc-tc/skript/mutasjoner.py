"""Mutasjonstester: legg inn bevisste feil i en kopi av motoren og se at testene fanger dem.

    python mutasjoner.py <tom arbeidsmappe>

Kopierer samarbeid/motor og det testene leser (gw10/data/bootstrap.json), endrer én linje om gangen og kjører test_tc, test_wc og
test_chips med stopp på første feil. En feil som ikke blir fanget, betyr at testene mangler noe.
"""
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
MAL = Path(sys.argv[1])
FEIL = [
    ('WC-runden gir +1 gratisbytte', 'motor.py', 'if g != fh and g != wc:      #', 'if g != fh:      #'),
    ('WC nå koster poengtrekk', 'motor.py', 'hit = 0 if g == wc else 4 * max(0, n - ft)', 'hit = 4 * max(0, n - ft)'),
    ('byttene før WC ser forbi runden', 'motor.py', 'pred, pp, av, wc)\n                active = s', 'pred, pp, av)\n                active = s'),
    ('WC-troppen tar med Free Hit-runden', 'motor.py',
     'cols = [t for t in range(g - self.g0, self.H) if self.FH is None or t != self.FH - self.g0]\n        tcols', 'cols = list(range(g - self.g0, self.H))\n        tcols'),
    ('behold gjelder ikke WC', 'motor.py', 'vern = [i for i in (self.BEHOLD if behold is None else behold) if i in s and avail[i]]', 'vern = []'),
    ('BB-totalen er ikke sperret i WC-runden', 'motor.py', 'for g in (fh, wc):\n            if g is not None:', 'for g in (fh,):\n            if g is not None:'),
    ('visen arver bare én kopi med TC', 'lag.py', 'weights[vice] += kopier * (1 - pp[s[cap]])', 'weights[vice] += 1 - pp[s[cap]]'),
    ('TC teller fire ganger', 'motor.py', 'PERMS, full, False, 2.)', 'PERMS, full, False, 3.)'),
    ('TC-gevinsten tar ikke hensyn til trekket', 'motor.py', '.sum(axis=1) - hit - points', '.sum(axis=1) - points'),
    ('BB og TC tillates i samme runde', 'chips.py', 'M[np.arange(H), np.arange(H)] = -np.inf', 'M[:0, :0] = -np.inf'),
    ('BB og TC tillates i WC-runden', 'chips.py', 'ledig = [g for g in m.GWS if g not in (wc, fh)]', 'ledig = [g for g in m.GWS if g != fh]'),
    ('«ikke brukt» mangler for WC', 'chips.py', "if any(chip in krav and krav[chip] != c[chip] for chip in ('WC', 'FH')):",
     "if any(chip in krav and krav[chip] is not None and krav[chip] != c[chip] for chip in ('WC', 'FH')):"),
    ('kolliderende felles dato meldes ikke', 'chips.py', 'flyttet.append(annen)', 'pass'),
    ('skadesimuleringen glemmer WC', 'skadesim.py', 'record=False, wc=per_navn(wc, k))', 'record=False)'),
    ('skadesimuleringen glemmer TC', 'skadesim.py', 'ut[k].append(rader if tck is None else', 'ut[k].append(rader if True else'),
    ('brukt chip stoppes ikke', 'kjor.py', "if (o.get('chips') or {}).get(c)]\n    if feil:", "if False]\n    if feil:"),
]
ok = True
for navn, fil, fra, til in FEIL:
    if MAL.exists():
        shutil.rmtree(MAL)
    (MAL / 'samarbeid/gw10/data').mkdir(parents=True)
    shutil.copytree(REPO / 'samarbeid/motor', MAL / 'samarbeid/motor', ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copy(REPO / 'samarbeid/gw10/data/bootstrap.json', MAL / 'samarbeid/gw10/data/')
    p = MAL / 'samarbeid/motor' / fil
    t = p.read_text()
    assert t.count(fra) == 1, (navn, t.count(fra))
    p.write_text(t.replace(fra, til))
    start = time.time()
    r = subprocess.run([sys.executable, '-m', 'pytest', 'tester/test_tc.py', 'tester/test_wc.py', 'tester/test_chips.py', '-q', '-x', '-p', 'no:cacheprovider'],
                       cwd=MAL / 'samarbeid/motor', capture_output=True, text=True)
    fanget = re.findall(r'FAILED (\S+)', r.stdout) or re.findall(r'ERROR (\S+)', r.stdout)
    ok &= bool(fanget)
    print('%-45s %s (%.0f s)' % (navn, 'fanget av ' + fanget[0].split('/')[-1] if fanget else 'IKKE FANGET', time.time() - start), flush=True)
print('ALLE FANGET' if ok else 'MANGLER I TESTENE')
