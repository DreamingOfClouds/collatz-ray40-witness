# rotpar.py C D M : the parity split R0={(c,delta): delta even}, R1={delta odd}, |delta|<=D, at every phase rotation
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cylib import *
C=cycle(int(sys.argv[1])); D=int(sys.argv[2]); M=int(sys.argv[3])
R0=[(c,d) for c in C for d in range(-D,D+1) if d%2==0]; R1=[(c,d) for c in C for d in range(-D,D+1) if d%2]
for r in range(len(C)):
    allf=R0+R1; mn=min(d for c,d in allf)
    s=sib([((c,d-mn),0) for c,d in R0]+[((c,d-mn),1) for c,d in R1],0,1,M,200000)
    print('rotation',r,'closed' if s['closed'] else 'open','rel',s['maxj'],s['widths'],flush=True)
    rot=lambda f: (T(f[0]), f[1]+(f[0]&1)); R0=[rot(f) for f in R0]; R1=[rot(f) for f in R1]
