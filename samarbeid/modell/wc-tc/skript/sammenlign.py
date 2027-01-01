"""Byte-sammenligning av to resultatmapper. kontroll.json: alt unntatt kjøretid og filstier."""
import json, sys
from pathlib import Path
a, b = Path(sys.argv[1]), Path(sys.argv[2]); ok = True
for d in sorted(p.name for p in a.iterdir() if p.is_dir()):
    fa, fb = {p.name for p in (a / d).iterdir()}, {p.name for p in (b / d).iterdir()}
    if fa != fb: print(d, 'ulike filer', fa ^ fb); ok = False
    ulike = []
    for f in sorted(fa & fb):
        x, y = (a / d / f).read_bytes(), (b / d / f).read_bytes()
        if f == 'kontroll.json':
            x, y = json.loads(x), json.loads(y)
            for z in (x, y): z.pop('sekunder', None); z.pop('overstyringsfil', None)
        if x != y: ulike.append(f); ok = False
    print(d, len(fa & fb), 'filer', 'ALLE LIKE' if not ulike else 'ULIKE: ' + str(ulike))
print('RESULTAT:', 'BYTE-LIKT' if ok else 'AVVIK')
