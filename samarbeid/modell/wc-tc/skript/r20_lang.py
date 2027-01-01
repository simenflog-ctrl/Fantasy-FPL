import sys, json, time
from pathlib import Path
sys.path.insert(0, '/Users/simenflogstad/Documents/GitHub/Fantasy-FPL/.claude/worktrees/agent-a771365e850923642/samarbeid/motor')
import kjor
S = Path('/private/tmp/claude-501/s/661032352232/scratchpad')
o = json.load(open(S / 'proverun/gw20_proj/motor/oppsett.json'))
o.update(horisont_til=38, chips=dict(WC=[20, 22, 24, 26, 28, 30, 32, 34, 36], FH=[21, 26, 31, 36], BB=list(range(20, 39)), TC=list(range(20, 39))),
         fh_start=21, maks_bytter=3, skadesim=dict(trekk=0), ft_folsomhet=[])
t0 = time.time()
kjor.kjor(S / 'proverun/gw20_proj', ut=S / 'r20_lang', oppsett=o, logg=lambda s: print('%6.0f s  %s' % (time.time() - t0, s), flush=True))
