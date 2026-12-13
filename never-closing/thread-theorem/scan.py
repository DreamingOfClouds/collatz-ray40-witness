import sys
from fractions import Fraction
# scan.py LAB DMAX h:u ... : per NEVER point t0 (rho_h(t0)=u), exact thread to DMAX; report the "two-sided -1" configuration
# (arm h at value -1 with slope K; opposite root class holds (-1,K-1) and (-1,K+1)), its first depth d1, and 2-level sibling closure at sampled d.
lab=sys.argv[1]; DMAX=int(sys.argv[2])
rows=[l.split() for l in open(lab)][1:]
NC=int(open(lab).readline().split()[1])
ARM=[(123808502879,24),(371425508633,25)]
def run(h,u):
    a,k=ARM[h]; t0=Fraction(u-a,3**k); num,den=t0.numerator,t0.denominator
    qe=0
    while 3**qe<den: qe+=1
    assert 3**qe==den
    Q=den
    par=list(range(NC))
    def root(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    forms={}
    for i,(A,K,c) in enumerate(rows):
        A=int(A);K=int(K);c=int(c); key=(A*Q+3**K*num,K)
        if key in forms:
            r1,r2=root(c),root(forms[key][0])
            if r1!=r2: par[r1]=r2
        else: forms[key]=(c,i)
    ai=[i for i,r in enumerate(rows) if int(r[0])==a and int(r[1])==k][0]; armkey=(a*Q+3**k*num,k)
    d1=None; res=[]
    for d in range(DMAX+1):
        # locate arm form: the form whose lid==h may have merged; track by stepping its key
        r0,r1=root(0),root(1); rh=root(h); ro=r1 if h==0 else r0
        n,K=armkey
        if d1 is None:
            M=[(KK,root(c)) for (nn,KK),(c,l) in forms.items() if nn==-Q]
            ok=[]
            for p in (0,1):
                P={}
                def rr(x):
                    while P.get(x,x)!=x: x=P[x]
                    return x
                byK={}
                for KK,c in M: byK.setdefault(KK,set()).add(c)
                for KK in byK:
                    if KK%2==p:
                        cs=list(byK.get(KK,set())|byK.get(KK+1,set()))
                        for c in cs[1:]:
                            a_,b_=rr(cs[0]),rr(c)
                            if a_!=b_: P[a_]=b_
                ok.append(rr(r0)==rr(r1))
            if all(ok): d1=d
            elif d==DMAX: res.append(('blocks connect for parity p=0/1:',ok))
        if d in (DMAX-1,DMAX):
            vals=sorted(set(nn//Q for (nn,KK),(c,l) in forms.items() if root(c)==ro and nn==-Q), key=abs)
            offs=sorted(KK-K for (nn,KK),(c,l) in forms.items() if root(c)==ro and nn==n)
            res.append((d, 'arm value %s'%(Fraction(n,Q)), 'opp-class forms at arm value, offsets in [-4,4]: %s'%[o for o in offs if abs(o)<=4]))
        # thread step
        G={}
        for (nn,KK),(c,l) in forms.items():
            key=((3*nn+Q)//2,KK+1) if nn&1 else (nn//2,KK)
            if key in G:
                r1_,r2_=root(c),root(G[key][0])
                if r1_!=r2_: par[r1_]=r2_
            else: G[key]=(c,l)
        forms=G; armkey=((3*n+Q)//2,K+1) if n&1 else (n//2,K)
        if root(0)==root(1): return ('CLOSES at',d+1)
    return (d1,res)
for hu in sys.argv[3:]:
    h,u=map(int,hu.split(':'))
    print(h,u,run(h,u),flush=True)
