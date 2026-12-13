# cylib.py: shared exact routines (pure Python, reads pool .lab files as data only).
# T(n)=n/2 (n even), (3n+1)/2 (n odd).  Forms on a rational thread t0=num/Q (Q=3^k) are keyed by (n,K) with value n/Q.
from fractions import Fraction
from collections import defaultdict
def T(n): return (3*n+1)//2 if n&1 else n//2
def cycle(c0):
    o=[c0]; n=T(c0)
    while n!=c0: o.append(n); n=T(n)
    return o
CYC={}            # value -> (cycle name, phase)
for c0 in (-1,-5,-17,1,0):
    for i,x in enumerate(cycle(c0)): CYC[x]=(c0,i)
ARM=[(123808502879,24),(371425508633,25)]   # line nine arms rho0, rho1 (labels 0,1)
def load(lab):
    f=open(lab); NV,NC=map(int,f.readline().split())
    return NC,[tuple(map(int,l.split())) for l in f]
class Thread:
    """exact thread of the forest of a pool along t0 with rho_h(t0)=u (u integer)."""
    def __init__(self,NC,rows,h,u):
        a,k=ARM[h]; t0=Fraction(u-a,3**k); self.num,self.Q=t0.numerator,t0.denominator; self.t0=t0
        self.par=list(range(NC)); self.d=0; self.newid=0
        self.forms={}
        for i,(A,K,c) in enumerate(rows): self._add((A*self.Q+3**K*self.num,K),c,i,self.forms)
    def root(self,x):
        p=self.par
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    def _add(self,key,c,l,D):
        if key in D:
            r1,r2=self.root(c),self.root(D[key][0])
            if r1!=r2: self.par[r1]=r2; self.newid+=1
        else: D[key]=(c,l)
    def step(self):
        G={}; Q=self.Q
        for (n,K),(c,l) in self.forms.items():
            self._add(((3*n+Q)//2,K+1) if n&1 else (n//2,K),c,l,G)
        self.forms=G; self.d+=1
    def joined(self): return self.root(0)==self.root(1)
    def periodic(self):
        Q=self.Q
        return all(n%Q==0 and n//Q in CYC for (n,K) in self.forms)
    def cycle_forms(self,want=None):
        """list of ((value,K),class root) for forms whose value is an integer on a cycle in want (None=all cycles)"""
        Q=self.Q; out=[]
        for (n,K),(c,l) in self.forms.items():
            if n%Q==0 and n//Q in CYC and (want is None or CYC[n//Q][0] in want):
                out.append(((n//Q,K),self.root(c),l))
        return out
# ---- sibling forest on forms v + 3^K s (s odd), exact (n,K) identification ----
def fstep(F,e):
    out={}
    for (n,K),c in F:
        y=n+e*3**K
        out.setdefault(((3*y+1)//2,K+1) if y&1 else (y//2,K),[]).append(c)
    return out
def find(P,x):
    while P.get(x,x)!=x: x=P[x]
    return x
def sib(forms0,a,b,M,CAP):
    """BFS over the bits of s (bit0 = 1).  forms0: list of ((n,K),class).  Returns dict with 'closed', 'maxj' and the
    open widths per relative depth j=1..; relative depth 1 = the sibling node itself (after reading bit0 = 1)."""
    level=[(forms0,{},1)]; widths=[]
    for j in range(1,M+1):
        nxt=[]; opened=0
        for F,P,e in level:
            G=fstep(F,e); P=dict(P)
            for key,cs in G.items():
                r=find(P,cs[0])
                for c in cs[1:]:
                    r2=find(P,c)
                    if r2!=r: P[r2]=r
            if find(P,a)==find(P,b): continue
            opened+=1
            if j<M:
                F2=list({(k,find(P,cs[0])) for k,cs in G.items()})
                nxt.append((F2,P,0)); nxt.append((F2,P,1))
        widths.append(opened)
        if opened==0: return {'closed':True,'maxj':j,'widths':widths}
        if len(nxt)>CAP: return {'closed':False,'maxj':j,'widths':widths,'cap':True}
        level=nxt
    return {'closed':False,'maxj':M,'widths':widths}
