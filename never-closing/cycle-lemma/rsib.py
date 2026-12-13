# rsib.py LAB h:u D0 NDEP CYCLES M CAP : C-restricted sibling test (see cylib.sib).
# Thread to depth D0 (checked: all values periodic, so classes are final by DC4 Thm S), then for d=D0..D0+NDEP-1 the
# sibling at depth d restricted to forms on CYCLES (comma list like -5,-17, or 'all').
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cylib import *
lab=sys.argv[1]; h,u=map(int,sys.argv[2].split(':')); D0=int(sys.argv[3]); ND=int(sys.argv[4])
cyc=sys.argv[5]; M=int(sys.argv[6]); CAP=int(sys.argv[7])
want=None if cyc=='all' else set(int(x) for x in cyc.split(','))
NC,rows=load(lab); th=Thread(NC,rows,h,u)
while th.d<D0:
    th.step()
    if th.joined(): print('CLOSES at',th.d); sys.exit()
print('# %d:%d t0=%s D0=%d periodic=%s'%(h,u,th.t0,D0,th.periodic()))
for dd in range(D0,D0+ND):
    r0,r1=th.root(0),th.root(1)
    sel=th.cycle_forms(want)
    Km=min(K for (v,K),c,l in sel)
    F=[((v,K-Km),c) for (v,K),c,l in sel]
    cl=set(c for k,c in F)
    if r0 not in cl or r1 not in cl:
        print('d',dd,'forms',len(F),'root class without forms on these cycles:',['R0'] if r0 not in cl else [],['R1'] if r1 not in cl else [],flush=True)
    else:
        s=sib(F,r0,r1,M,CAP)
        print('d',dd,'forms',len(F),'n0',sum(c==r0 for k,c in F),'n1',sum(c==r1 for k,c in F),'->',
              ('CLOSED at rel %d'%s['maxj']) if s['closed'] else ('OPEN to rel %d%s'%(s['maxj'],' (cap)' if s.get('cap') else '')),'widths',s['widths'],flush=True)
    b=th.newid; th.step()
    if th.newid!=b: print('WARNING: new identification after D0 at depth',th.d)
