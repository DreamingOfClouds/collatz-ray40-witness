# walk.py: the pair-state walk.  For forms X and Y = 3^delta * X + r (as affine maps in the free variable), one T-step
# with X's parity bit b (a fresh fair bit on the sibling) maps (delta, r) to:
#   r even, b=0: (delta, r/2)                 r even, b=1: (delta, (3r+1-3^delta)/2)
#   r odd,  b=1: (delta-1, (r-3^(delta-1))/2) r odd,  b=0: (delta+1, (3r+1)/2)
# X and Y are identified iff the state is (0,0).  r lies in Z[1/3] (2-adic parity = parity of the numerator).
# Usage: python3 walk.py check C M      -> pair merge measures within M steps, compared with sym.py
#        python3 walk.py sat C M D      -> saturated singleton test: X=c_i+sigma (each phase i) against ALL partners
#                                          c_j+3^delta*sigma, |delta|<=D, on cycles C (comma list, e.g. -5 or -5,-1,-17,1,0)
import sys
from fractions import Fraction as Fr
def T(n): return (3*n+1)//2 if n&1 else n//2
def cycle(c0):
    o=[c0]; n=T(c0)
    while n!=c0: o.append(n); n=T(n)
    return o
def p3(e): return Fr(3)**e
def even(r): return r.numerator%2==0
def wstep(st,b):
    d,r=st
    if even(r):
        return (d,r/2) if b==0 else (d,(3*r+1-p3(d))/2)
    else:
        return (d-1,(r-p3(d-1))/2) if b==1 else (d+1,(3*r+1)/2)
def start(ci,cj,d): return (d,Fr(cj)-p3(d)*ci)
def measure(ci,cj,d,M):
    b0=(ci+1)%2   # X=ci+sigma, sigma odd: parity of X is forced
    m=0.0; stack=[(start(ci,cj,d),0,b0)]
    while stack:
        st,j,b=stack.pop()
        st=wstep(st,b); j+=1
        if st==(0,Fr(0)): m+=2.0**(-(j-1)); continue
        if j<M:
            stack.append((st,j,0)); stack.append((st,j,1))
    return m
def sat(ci,partners,M,CAP=4000000):
    """singleton X=ci+sigma vs list of partner start states. BFS over X's bits; node closes when some partner hits (0,0).
       returns open widths per step (step 1 = forced first step)."""
    b0=(ci+1)%2
    level=[(tuple(partners),b0)]; widths=[]
    for j in range(1,M+1):
        nxt=[]; op=0
        for S,b in level:
            S2=[wstep(s,b) for s in S]
            if any(s==(0,Fr(0)) for s in S2): continue
            op+=1
            # prune partners that can no longer merge within the remaining steps: |delta| > M-j
            S2=tuple(s for s in set(S2) if abs(s[0])<=M-j)
            if j<M: nxt.append((S2,0)); nxt.append((S2,1))
        widths.append(op)
        if op==0 or len(nxt)>CAP: break
        level=nxt
    return widths
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='check':
        C=cycle(int(sys.argv[2])); M=int(sys.argv[3])
        for ci in C:
            for cj in C:
                for d in range(-3,4):
                    if ci==cj and d==0: continue
                    print('X=%d+s Y=%d+3^%d s  measure(<=%d steps) %.6f'%(ci,cj,d,M,measure(ci,cj,d,M)))
    elif mode=='sat':
        cyc=[int(x) for x in sys.argv[2].split(',')]; M=int(sys.argv[3]); D=int(sys.argv[4])
        allc=[c for c0 in cyc for c in cycle(c0)]
        for ci in cycle(cyc[0]):
            P=[start(ci,cj,d) for cj in allc for d in range(-D,D+1) if not (cj==ci and d==0)]
            w=sat(ci,P,M)
            print('X=%d+sigma vs %d partners (|delta|<=%d, cycles %s): open widths'%(ci,len(P),D,cyc),w,flush=True)
