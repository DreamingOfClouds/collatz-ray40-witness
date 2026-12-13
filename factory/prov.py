# r3x/prov.py (agent OR): factory.gen_helpers with provenance. Same helper set (asserted against factory.gen_helpers);
# for each helper (X, Y) records the catalogue class (x mod y, start st) it was built from and that class's origins
# (Interior book key + receipt (a, m) admitted by Row314JointInteriorCore PathData, or Row314DirectSupport gate index).
import sys, os, re, json
from math import gcd
from pathlib import Path
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import factory
CAT = Path(factory.CAT)

def catalogue():
    gate = r'⟨⟨(\d+),(\d+)⟩,\d+,(?:true|false)⟩'
    inside = {}
    for path in sorted(CAT.glob('Row314InteriorBooks*.lean')):
        for k, rhs in re.findall(r'def (\w+) : List Receipt := \[([^\n]+)', path.read_text()):
            inside[k] = [(tuple(map(int, v)), path.name) for v in re.findall('⟨' + gate + ',', rhs)]
    valid = set(re.findall(r'(?:Path) : PathData (b\w+)', (CAT / 'Row314JointInteriorCore.lean').read_text()))
    org = {}
    for k in sorted(valid):
        for j, ((a, m), fn) in enumerate(inside[k]):
            org.setdefault((a % m, m, 0), []).append(('I', k, j, a, m, fn))
    direct = re.findall(r'\| gate(\d+) \(t : ℕ\) : Donors \((\d+)\+(\d+)\*t\)', (CAT / 'Row314DirectSupport.lean').read_text())
    for i, a, m in direct:
        a, m = int(a), int(m); org.setdefault((a % m, m, a), []).append(('D', 'gate' + i, int(i), a, m, 'Row314DirectSupport.lean'))
    return org

def gen_prov(b, s, UMAX=99, ALLOW=2**30):
    org = catalogue()
    RAISED = [(1522, 2304), (370, 4608), (2674, 9216), (6010930, 9437184)]
    def crt(r1, m1, r2, m2):
        g = gcd(m1, m2)
        if (r1 - r2) % g: return None
        l = m1 // g * m2
        t = ((r2 - r1) // g * pow(m1 // g, -1, m2 // g)) % (m2 // g)
        return (r1 + m1 * t) % l, l
    SB = ALLOW * s; BB = ALLOW * b
    base = []
    for (x, y, st) in org:
        c = crt(x, y, 2098, 2304)
        if c: base.append((c[0], c[1], y, st, (x, y, st)))
    smooth = sorted({2**u * 3**w for u in range(0, min(UMAX, 80)) for w in range(0, 40) if 2**u * 3**w <= SB})
    prov = {}
    r, dd = 0, 0
    B0, B1 = b, s
    for a, S3 in [factory.T(B0, B1), factory.T(9 * B0 - 1, 9 * B1)]:
        for R0, M, y, st, key in base:
            for m in smooth:
                Y = y * m
                if Y > SB or Y % 2304: continue
                for d in (0, 1, -1, -5, -17):
                    Xs = Y * (a - d) // S3
                    for o in (0, 1):
                        X = R0 + M * ((Xs - R0) // M + o)
                        if X <= 0 or X >= BB or X < st: continue
                        if X % y != R0 % y or X % 2304 != 2098: continue
                        if any((X - h) % gcd(Y, P) == 0 for h, P in RAISED): continue
                        prov.setdefault((X, Y), key)
    return prov, org
