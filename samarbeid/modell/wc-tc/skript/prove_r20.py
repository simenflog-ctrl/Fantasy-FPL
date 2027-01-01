"""Prøvekjøring av R20 på gw19-dataene (ukemappen fra lag_r20.py) med alle fire chipsene i R20-R29. Demonstrasjon, ikke beslutningsgrunnlag.

    python prove_r20.py <ukemappe> <utmappe> <fh_start> <antall skadeverdener>
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'motor'))
import kjor  # noqa: E402

uke, ut, fh_start, trekk = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
o = json.loads((uke / 'motor/oppsett.json').read_text())
o.update(chips={c: list(range(20, 30)) for c in ('BB', 'FH', 'WC', 'TC')}, fh_start=fh_start,
         # Barry (249) -> N.Jackson (166), første kandidat i gw19/beslutning.md, og det samme med Triple Captain nå
         alternativer=[dict(navn='Claude_Jackson', ut=[249], inn=[166]),
                       dict(navn='Claude_Jackson_TC20', ut=[249], inn=[166], chips={'TC': 20})],
         ft_folsomhet=[1, 3], skadesim=dict(trekk=trekk, rater=[.01, .02], fro=7089878))
ut.mkdir(parents=True, exist_ok=True)
(ut / 'oppsett.json').write_text(json.dumps(o, ensure_ascii=False, indent=1))
start = time.time()
kjor.kjor(uke, ut=ut, oppsett=o, logg=lambda s: print('%6.0f s  %s' % (time.time() - start, s), flush=True))
