# deepsample/est.py FILE [n]: unbiased leaf-count estimate E[2^depth] over first n (uniform random) samples
import sys, math
L = [l.split() for l in open(sys.argv[1]) if l.strip()]; n = int(sys.argv[2]) if len(sys.argv) > 2 else len(L)
d = [int(x[1]) for x in L[:n] if x[1] != 'OPEN']
e = sum(2**x for x in d) / len(d); print('n %d leaves~2^%.1f (%.3g)' % (len(d), math.log2(e), e))
