# fullw.py LAB h:u D1,D2,.. X1,X2,... [ANCHOR_CYCLE]: exact never-closing witnesses in the sibling at depth D.
# Anchor: the smaller root class at depth D (thread past the snapshot); its form X on -1 if it has one, else its first form.
# For each target value x (sigma = x - c_X must be odd): s = sigma / 3^{K_X(D)}, t* = t0 + 2^D s (rational, denominator a
# power of 3).  Every form at t* after D steps is v_F + 3^{K_F - K_X} sigma (same first D parities as t0).  The full forest
# is then followed exactly from depth D with the depth-D classes until every value is an integer on a known cycle
# (snapshot; DC4 Thm S): NEVER iff the root classes are still apart.  Independent of any lemma.
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cylib import *
from fractions import Fraction as Fr
def Tq(v): return (3*v+1)/2 if v.numerator%2 else v/2
def run_star(forms,par,r0,r1,cap=100000):
    """forms: dict key=(value Fraction, Krel) -> class id; par: dict union-find. Returns ('NEVER',steps) or ('CLOSE',steps)."""
    def f(x):
        while par.get(x,x)!=x: x=par[x]
        return x
    for j in range(cap):
        if f(r0)==f(r1): return ('CLOSE',j)
        if all(v.denominator==1 and int(v) in CYC for (v,K) in forms): return ('NEVER',j)
        G={}
        for (v,K),c in forms.items():
            key=(Tq(v),K+1) if v.numerator%2 else (v/2,K)
            if key in G:
                a,b=f(c),f(G[key])
                if a!=b: par[a]=b
            else: G[key]=c
        forms=G
    return ('CAP',cap)
if __name__=='__main__':
    lab=sys.argv[1]; h,u=map(int,sys.argv[2].split(':')); Ds=[int(x) for x in sys.argv[3].split(',')]
    xs=[int(x) for x in sys.argv[4].split(',')]
    NC,rows=load(lab); th=Thread(NC,rows,h,u)
    for D in sorted(Ds):
        while th.d<D:
            th.step()
            if th.joined(): print('thread closes',th.d); sys.exit()
        Q=th.Q; r0,r1=th.root(0),th.root(1)
        cls={}
        for (n,K),(c,l) in th.forms.items(): cls.setdefault(th.root(c),[]).append((n,K))
        small=r0 if len(cls[r0])<=len(cls[r1]) else r1
        sm=cls[small]
        acyc=int(sys.argv[5]) if len(sys.argv)>5 else -1   # optional: anchor on the small-class form lying on this cycle
        anc=[(n,K) for n,K in sm if n%Q==0 and n//Q in CYC and CYC[n//Q][0]==acyc] or sm
        an,aK=anc[0]; cX=Fr(an,Q)
        out=[]
        for x in xs:
            sig=Fr(x)-cX
            if sig.denominator!=1 or sig.numerator%2==0: out.append('%d:skip'%x); continue
            forms={}; par={}
            for (n,K),(c,l) in th.forms.items():
                key=(Fr(n,Q)+Fr(3)**(K-aK)*sig,K-aK)
                rc=th.root(c)
                if key in forms:
                    if forms[key]!=rc: par[rc]=forms[key]
                else: forms[key]=rc
            st,j=run_star(forms,par,r0,r1)
            out.append('x=%d:%s@+%d'%(x,st,j))
            if st=='NEVER' and os.environ.get('FIRST'): break
        print('%d:%d D=%d periodic=%s small=%s(%d forms) anchor value %s | %s'%(h,u,D,th.periodic(),'R0' if small==r0 else 'R1',len(sm),cX,' '.join(out)),flush=True)
