# r3x/mklab77.py SRC DST A S : SRC's gen pool (helpers.tsv) restricted to helpers whose normal forms T(h), T(9h-1)
# both have constant a < 2^77 (they fit the frozen 96-bit label slot); writes DST/{helpers.tsv, labels.txt}.
import sys, os, hashlib
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import factory
src, dst, A, S = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
os.makedirs(os.path.join(HERE, dst), exist_ok=True)
rows = [l for l in open(os.path.join(HERE, src, 'helpers.tsv'))]
keep = []
for l in rows:
    X, Y = map(int, l.split('\t')[:2])
    if factory.T(X, Y)[0] < 2**77 and factory.T(*factory.up((X, Y)))[0] < 2**77: keep.append(l)
open(os.path.join(HERE, dst, 'helpers.tsv'), 'w').write(''.join(keep))
h = [tuple(map(int, l.split('\t')[:2])) for l in keep]
txt, nc = factory.labels(A, S, h)
open(os.path.join(HERE, dst, 'labels.txt'), 'w').write(txt)
print(dst, 'helpers', len(h), 'of', len(rows), 'labels', txt.split()[0], 'comps', nc, 'sha', hashlib.sha256(txt.encode()).hexdigest()[:16])
