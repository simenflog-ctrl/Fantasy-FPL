"""Kjør de samme tre oppsettene med en gitt motorversjon: python referanse.py <motormappe> <utmappe>"""
import sys, json, copy, time
from pathlib import Path
motor, ut = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(motor))
import kjor
W = Path('/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/.claude/worktrees/agent-a771365e850923642')
S = Path('/private/tmp/claude-501/s/661032352232/scratchpad')
stille = dict(logg=lambda s: None)
o10 = json.load(open(W / 'samarbeid/motor/tester/gw10_oppsett.json')); o10['ft_folsomhet'] = [1, 3]; o10['skadesim'] = dict(trekk=6, rater=[.01, .02])
o20 = json.load(open(S / 'proverun/gw20_proj/motor/oppsett.json'))
o20.update(fh_start=25, alternativer=[dict(navn='Claude_1', ut=[249], inn=[138]), dict(navn='Claude_0', ut=[], inn=[])], skadesim=dict(trekk=6, rater=[.01, .02]))
o20b = copy.deepcopy(o20); o20b.update(chips=dict(BB=[], FH=[]), felles_chip={}, behold=[]); o20b.pop('fh_start')
o19 = json.load(open(W / 'samarbeid/gw19/motor/oppsett.json'))
for navn, uke, o in [('gw10', W / 'samarbeid/gw10', o10), ('gw20', S / 'proverun/gw20_proj', o20), ('gw20_uten', S / 'proverun/gw20_proj', o20b), ('gw19', W / 'samarbeid/gw19', o19)]:
    t = time.time(); kjor.kjor(uke, ut=ut / navn, oppsett=o, **stille); print(navn, round(time.time() - t, 1), 's', flush=True)
