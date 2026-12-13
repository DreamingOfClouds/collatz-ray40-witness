import sys
from fractions import Fraction
# sibleaf.py LAB h u D MAXREL: thread to depth D, then DFS sibling S (w odd) to MAXREL levels; per leaf print path and the merge joining roots
lab,h,u,D,MR=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
ARM=[(123808502879,24),(371425508633,25)]
a,k=ARM[h]; t0=Fraction(u-a,3**k); num=t0.numerator; Q=t0.denominator
rows=[l.split() for l in open(lab)]; NC=int(rows[0][1]); rows=rows[1:]
par=list(range(NC))
def rt(P,x):
    while P[x]!=x: x=P[x]
    return x
forms={}
for i,(A,K,c) in enumerate(rows):
    A=int(A);K=int(K);c=int(c); key=(A*Q+3**K*num,K)
    if key in forms:
        r1,r2=rt(par,c),rt(par,forms[key][0])
        if r1!=r2: par[r1]=r2
    else: forms[key]=(c,i)
def step(F,bit,P,sib):
    G={}; ev=[]
    for (n,K),(c,lid) in F.items():
        y=n+bit*Q*3**K if sib else n
        key=((3*y+Q)//2,K+1) if y&1 else (y//2,K)
        if key in G:
            c2,l2=G[key]; r1,r2=rt(P,c),rt(P,c2)
            if r1!=r2: P[r1]=r2; ev.append((lid,l2))
        else: G[key]=(c,lid)
    return G,ev
for d in range(D):
    forms,_=step(forms,0,par,False)
armK=[K for (n,K),(c,l) in forms.items() if rt(par,c)==rt(par,h if h==0 else 1)]
thr={l:(Fraction(n,Q),K) for (n,K),(c,l) in forms.items()}
cls={l:('R0' if rt(par,c)==rt(par,0) else 'R1' if rt(par,c)==rt(par,1) else 'o') for (n,K),(c,l) in forms.items()}
Km=min(K for _,K in thr.values())
def dfs(F,P,path,evs):
    if rt(P,0)==rt(P,1):
        # find joining merge
        PP=par[:]; lc={l:c for (n,K),(c,l) in forms.items()}
        for (l1,l2) in evs:
            pass
        last=evs[-1]
        print('leaf',path,'last merge',[(l,str(thr[l][0]),thr[l][1]-Km,cls[l]) for l in last if l in thr]); return
    if len(path)>=MR: print('open',path); return
    for b in (0,1) if path else (1,):
        P2=P[:]; G,ev=step(F,b,P2,True); dfs(G,P2,path+str(b),evs+ev)
dfs(forms,par[:],'',[])
