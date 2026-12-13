# pairwit.py : pool-independent never-merging point for the two-form class {(-10,K),(-7,K)} on the -5 cycle
# (the -5 forms of the small class at m70 (0,-3)); same machinery as wit.py (finite window, exact meets()).
# arg only-5: partners restricted to the -5 cycle (the C-restricted forest of (P_c)).
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from wit import Bset, e_count
R=[-10,-7]
for sigma in list(range(-1,-200,-2))+list(range(1,200,2)):
    xs=[c+sigma for c in R]
    if any(x>=0 or e_count(x) is None for x in xs): continue
    ok=True; info=[]
    for c,x in zip(R,xs):
        ex,B,n=Bset(c,x)
        B={b for b in B if not (b[0] in R and b[1]==0)}     # the other class member is not a partner
        if len(sys.argv)>1 and sys.argv[1]=="only-5": B={b for b in B if b[0] in (-5,-7,-10)}
        info.append((c,x,ex,n,sorted(B)))
        if B: ok=False; break
    if ok: print('sigma=%d: both forms never merge with any outside form; details'%sigma,info); break
    else: print('sigma=%d fails'%sigma,info[-1][:2],info[-1][4][:4])
