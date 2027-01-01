import sys, json, time
from pathlib import Path
W = Path('/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/.claude/worktrees/agent-a771365e850923642')
sys.path.insert(0, str(W / 'samarbeid/motor'))
import kjor
S = Path('/private/tmp/claude-501/s/661032352232/scratchpad')
o = json.load(open(S / 'proverun/gw20_proj/motor/oppsett.json'))
o.update(chips={c: list(range(20, 30)) for c in ('BB', 'FH', 'WC', 'TC')}, fh_start=int(sys.argv[1]) if len(sys.argv) > 1 else 25, skadesim=dict(trekk=0))
t0 = time.time()
kjor.kjor(S / 'proverun/gw20_proj', ut=S / ('r20_' + (sys.argv[2] if len(sys.argv) > 2 else 'a')), oppsett=o, logg=lambda s: print('%6.0f s  %s' % (time.time() - t0, s), flush=True))
