# minpat.py C K DMAX M : search minimal two-class patterns on cycle C: K forms (c,delta), |delta|<=DMAX, split 2+ / 2+,
# whose sibling closes on every child within M levels at EVERY phase rotation (rotation = one thread step:
# c -> T(c), delta -> delta + [c odd]).  Singleton classes are skipped (never isolating, avoid.py).
import sys, os, itertools
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cylib import *
c0=int(sys.argv[1]); k=int(sys.argv[2]); DM=int(sys.argv[3]); M=int(sys.argv[4])
C=cycle(c0); L=len(C)
grid=[(c,d) for c in C for d in range(-DM,DM+1)]
def closes(R0,R1):
    cur0,cur1=list(R0),list(R1)
    worst=0
    for r in range(L):
        allf=cur0+cur1; mn=min(d for c,d in allf)
        F=[((c,d-mn),0) for c,d in cur0]+[((c,d-mn),1) for c,d in cur1]
        s=sib(F,0,1,M,600)
        if not s['closed']: return None
        worst=max(worst,s['maxj'])
        rot=lambda f: (T(f[0]), f[1]+(f[0]&1))
        cur0=[rot(f) for f in cur0]; cur1=[rot(f) for f in cur1]
    return worst
found=0
for S in itertools.combinations(grid,k):
    if min(d for c,d in S)!=0: continue          # normalise: min delta = 0
    for m in range(2,k-1):
        for R0 in itertools.combinations(S,m):
            if S[0] not in R0: continue           # each split once
            R1=[f for f in S if f not in R0]
            w=closes(R0,R1)
            if w is not None:
                found+=1
                if found<=40: print('R0',sorted(R0),'R1',sorted(R1),'closes within',w,'at every rotation',flush=True)
print('total closing patterns',found)
