#!/usr/bin/env python3
"""B'_all: a portable helper pool for an original-price buyer family B(t) = A + S*t  (price e = 30).

usage: python3 -I bprime_all.py LEDGER_DIR A S > helpers.tsv      (one 'X<TAB>Y' per line: helper X + Y*R)

LEDGER_DIR = Collatz/Community/Ledger of the Principia Collatz ledger; only three landed files are read
(as text): Row314InteriorBooks*.lean, Row314JointInteriorCore.lean, Row314DirectSupport.lean.

Rule (everything below is computed from (A, S) and the landed catalogue only):
 1. Roots.  T(a, S): while 2 | S: if a odd then (a, S) := (3a+1, 3S); a //= 2; S //= 2.
    The two arms are h=0: (a_0, s_0) = T(A, S) and h=1: (a_1, s_1) = T(9A-1, 9S).
 2. Catalogue classes.  Interior books (kind I): every receipt <<a, m>, ..> in a Row314InteriorBooks* list whose
    key has a `Path : PathData` in Row314JointInteriorCore gives the class x = a mod m, modulus y = m, start st = 0.
    Direct gates (kind D): every `gate i (t) : Donors (a + m*t)` in Row314DirectSupport gives x = a mod m, y = m, st = a.
    Each class is intersected (CRT) with X = 2098 mod 2304, giving X = R0 mod M.
 3. Slopes.  Y = y * 2^u * 3^w  with  2^20 * 9 | Y  and  Y <= 2^30 * S.
 4. Templates.  For each arm h in {0,1} and offset d in {0, 1, -1, -5, -17}, the target is
    X* = Y * (a_h - d) / s_h.  Take the two class elements f <= X* < f + M (f = R0 mod M) and keep the one
    TRULY nearest to X* (ties -> lower).  The nearest is chosen before filtering.
 5. Filter (cheap Fit prefilter).  Keep (X, Y) iff  st <= X,  0 < X < 2^30 * A,  X = x mod y,  X = 2098 mod 2304,
    and X avoids every Raised class: not (X = r mod gcd(Y, P)) for (r, P) in
    (1522, 2304), (370, 4608), (2674, 9216), (6010930, 9437184).
    If the nearest element fails, that (class, Y, h, d) key contributes nothing.
 Every helper a forest actually uses is then re-priced with the full FactoryWitness.Fit at e = 30.
"""
import sys, re, math
from math import gcd
from pathlib import Path

RAISED = [(1522, 2304), (370, 4608), (2674, 9216), (6010930, 9437184)]

def T(a, S):
    while S % 2 == 0:
        if a % 2: a, S = 3 * a + 1, 3 * S
        a //= 2; S //= 2
    return a, S

def crt(r1, m1, r2, m2):
    g = gcd(m1, m2)
    if (r1 - r2) % g: return None
    l = m1 // g * m2; t = ((r2 - r1) // g * pow(m1 // g, -1, m2 // g)) % (m2 // g)
    return (r1 + m1 * t) % l, l

def catalogue(cat):
    cat = Path(cat)
    gate = r'⟨⟨(\d+),(\d+)⟩,\d+,(?:true|false)⟩'
    inside = {}
    for p in sorted(cat.glob('Row314InteriorBooks*.lean')):
        for k, rhs in re.findall(r'def (\w+) : List Receipt := \[([^\n]+)', p.read_text()):
            inside[k] = [tuple(map(int, v)) for v in re.findall('⟨' + gate + ',', rhs)]
    valid = set(re.findall(r'(?:Path) : PathData (b\w+)', (cat / 'Row314JointInteriorCore.lean').read_text()))
    cls = set()
    for k in valid:
        for a, m in inside[k]: cls.add((a % m, m, 0))
    for i, a, m in re.findall(r'\| gate(\d+) \(t : ℕ\) : Donors \((\d+)\+(\d+)\*t\)', (cat / 'Row314DirectSupport.lean').read_text()):
        a, m = int(a), int(m); cls.add((a % m, m, a))
    return sorted(cls)

def bprime_all(cat, A, S):
    SB, BB = 2**30 * S, 2**30 * A
    arms = [T(A, S), T(9 * A - 1, 9 * S)]
    smooth = sorted({2**u * 3**w for u in range(90) for w in range(60) if 2**u * 3**w <= SB})
    out = set()
    for x, y, st in catalogue(cat):
        c = crt(x, y, 2098, 2304)
        if not c: continue
        R0, M = c
        def ok(X, Y):
            if X <= 0 or X >= BB or X < st or X % y != x % y or X % 2304 != 2098: return False
            return not any((X - r) % gcd(Y, P) == 0 for r, P in RAISED)
        for m in smooth:
            Y = y * m
            if Y > SB: break
            if Y % 9437184: continue          # 2^20 * 9 | Y
            for a, s in arms:
                for d in (0, 1, -1, -5, -17):
                    num = Y * (a - d)
                    f = R0 + M * ((num // s - R0) // M); g = f + M
                    X = f if abs(f * s - num) <= abs(g * s - num) else g
                    if ok(X, Y): out.add((X, Y))
    return sorted(out)

if __name__ == '__main__':
    cat, A, S = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    H = bprime_all(cat, A, S)
    sys.stdout.write(''.join('%d\t%d\n' % h for h in H))
    print('helpers=%d slopes=%d' % (len(H), len({Y for _, Y in H})), file=sys.stderr)
