# minimize.py C D M [START]: START=i phase split, START=-1 parity split; start from the closing synthetic split R0={(c_0,delta)}, R1={other phases}, |delta|<=D, and greedily
# delete forms while the sibling still closes within M levels at EVERY phase rotation.  Prints the minimal pattern found
# and its closure depth per rotation.
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cylib import *
c0=int(sys.argv[1]); D=int(sys.argv[2]); M=int(sys.argv[3]); start=int(sys.argv[4]) if len(sys.argv)>4 else 0
C=cycle(c0); L=len(C)
def rotations(R0,R1):
    out=[]; cur0,cur1=list(R0),list(R1)
    for r in range(L):
        allf=cur0+cur1; mn=min(d for c,d in allf)
        F=[((c,d-mn),0) for c,d in cur0]+[((c,d-mn),1) for c,d in cur1]
        s=sib(F,0,1,M,20000)
        out.append(s['maxj'] if s['closed'] else None)
        rot=lambda f: (T(f[0]), f[1]+(f[0]&1))
        cur0=[rot(f) for f in cur0]; cur1=[rot(f) for f in cur1]
    return out
if start>=0:
    R0=[(C[start],d) for d in range(-D,D+1)]; R1=[(c,d) for c in C if c!=C[start] for d in range(-D,D+1)]
else:   # start=-1: parity split
    R0=[(c,d) for c in C for d in range(-D,D+1) if d%2==0]; R1=[(c,d) for c in C for d in range(-D,D+1) if d%2]
print('start',rotations(R0,R1),flush=True)
changed=True
while changed:
    changed=False
    for f in list(R0)+list(R1):
        a=[g for g in R0 if g!=f]; b=[g for g in R1 if g!=f]
        if len(a)<1 or len(b)<1: continue
        r=rotations(a,b)
        if all(x is not None for x in r): R0,R1=a,b; changed=True; break
print('minimal R0',sorted(R0),'R1',sorted(R1),'closure depth per rotation',rotations(R0,R1))
