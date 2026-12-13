import sys
# sibpy.py LAB NUM QEXP D1 D2 [DS...]: exact thread along t*=NUM/3^QEXP (pure Python, independent of nb.c);
# at selected depths d, sibling S = {t' = t'_d + w, w odd}; DFS 2 more levels; report closure and the merge joining roots.
lab,num,qe=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ds=set(int(x) for x in sys.argv[4:])
Q=3**qe
f=open(lab); NV,NC=map(int,f.readline().split())
par=list(range(NC))
def root(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
forms={}  # (n,K)->(comp,labelid)
LC=[]
for i,l in enumerate(f):
    a,k,c=l.split(); a=int(a);k=int(k);c=int(c); LC.append(c)
    key=(a*Q+3**k*num,k)
    if key in forms:
        c2=forms[key][0]; r1,r2=root(c),root(c2)
        if r1!=r2: par[r1]=r2
    else: forms[key]=(c,i)
def step_forms(F,bit,P):
    """F: dict (n,K)->(comp,lid) ; forms n/Q + 3^K w; read bit of w. P: union-find list (copied). returns new dict, merges list"""
    G={}; merges=[]
    def rt(x):
        while P[x]!=x: P[x]=P[P[x]]; x=P[x]
        return x
    for (n,K),(c,lid) in F.items():
        y=n+bit*Q*3**K
        if y&1: key=((3*y+Q)//2,K+1)
        else: key=(y//2,K)
        if key in G:
            c2,l2=G[key]; r1,r2=rt(c),rt(c2)
            if r1!=r2: P[r1]=r2; merges.append((lid,l2,key))
        else: G[key]=(c,lid)
    return G,merges
def rt(P,x):
    while P[x]!=x: x=P[x]
    return x
maxd=max(ds)
d=0
while d<=maxd:
    # forms at depth d are 'forms' with thread-centred numerators: value = n/Q, and as functions of w: n/Q + 3^K w
    if d in ds:
        P=par[:]
        S1,m1=step_forms(forms,1,P)   # sibling node: w odd
        out=[]
        if rt(P,0)==rt(P,1): out.append('closes at d+1')
        else:
            for b in (0,1):
                P2=P[:]; S2,m2=step_forms(S1,b,P2)
                if rt(P2,0)==rt(P2,1):
                    # find which merge joined roots: replay merges m1+m2 on a fresh copy
                    PP=par[:]; info=''
                    for (l1,l2,key) in m1+m2:
                        a,bb=rt(PP,LC[l1]),rt(PP,LC[l2])
                        if a!=bb:
                            PP[a]=bb
                            if rt(PP,0)==rt(PP,1): info='joined by labels %d,%d'%(l1,l2); break
                    out.append('child%d closes at d+2 [%s]'%(b,info)); continue
                ok=[]
                for b2 in (0,1):
                    P3=P2[:]; S3,m3=step_forms(S2,b2,P3); ok.append(rt(P3,0)==rt(P3,1))
                out.append('child%d: grandchildren close %s'%(b,ok))
        print('d',d,'nforms',len(forms),'|',' ; '.join(out),flush=True)
        r0,r1=root(0),root(1)
        c1=[(n,K,lid) for (n,K),(c,lid) in forms.items() if root(c)==r1]
        Km=min(K for (n,K) in forms)
        def fv(n): return str(n//Q) if n%Q==0 else '%d/3^%d'%(n, qe)
        print('   root1 class: %d forms:'%len(c1), [(fv(n),K-Km,lid) for n,K,lid in c1][:6])
        lids=set(int(x) for o in out for x in __import__('re').findall(r'labels (\d+),(\d+)',o) for x in x)
        for (n,K),(c,lid) in forms.items():
            if lid in lids: print('   label',lid,'value',fv(n),'K-Kmin',K-Km,'class', 'R0' if root(c)==r0 else ('R1' if root(c)==r1 else 'other'))
    # thread step: value n/Q, parity of n
    G={}
    for (n,K),(c,lid) in forms.items():
        key=((3*n+Q)//2,K+1) if n&1 else (n//2,K)
        if key in G:
            c2,l2=G[key]; r1,r2=root(c),root(c2)
            if r1!=r2: par[r1]=r2
        else: G[key]=(c,lid)
    forms=G; d+=1
    if root(0)==root(1): print('THREAD CLOSES at',d); break
