# r3x/mklab.py NAME A S: helpers (+provenance) and labels for one ray; asserts the helper set equals factory.gen_helpers.
import sys, os, json, hashlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import factory, prov
nm, A, S = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
d = os.path.join(HERE, nm); os.makedirs(d, exist_ok=True)
pv, org = prov.gen_prov(A, S)
h = factory.gen_helpers(A, S, 0, 99)
assert sorted(pv) == h, 'provenance generator differs from factory.gen_helpers'
txt, nc = factory.labels(A, S, h)
open(os.path.join(d, 'labels.txt'), 'w').write(txt)
with open(os.path.join(d, 'helpers.tsv'), 'w') as f:
    for X, Y in h:
        x, y, st = pv[(X, Y)]; o = org[(x, y, st)][0]
        f.write('%d\t%d\t%d\t%d\t%d\t%s\n' % (X, Y, x, y, st, ':'.join(map(str, o))))
print(nm, 'helpers', len(h), 'labels', txt.split()[0], 'comps', nc, 'sha', hashlib.sha256(txt.encode()).hexdigest()[:16])
