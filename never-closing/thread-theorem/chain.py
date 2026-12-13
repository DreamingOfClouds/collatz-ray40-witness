import sys,collections
# chain.py LAB NUM QEXP D TARGETLABELS... : thread walk to depth D logging identification events (labelA,labelB,depth) that merged classes;
# then BFS over classes (lab comp ids) from comp of label 0 / label of arm to the targets' comps; print the event path.
lab,num,qe,D=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); tg=[int(x) for x in sys.argv[5:]]
Q=3**qe; rows=[l.split() for l in open(lab)]; rows=rows[1:]
LC=[int(r[2]) for r in rows]
forms={}; ev=[]  # events: (comp_a, comp_b, lidA, lidB, depth)
for i,(A,K,c) in enumerate(rows):
    key=(int(A)*Q+3**int(K)*num,int(K))
    if key in forms: ev.append((int(c),LC[forms[key]],i,forms[key],0))
    else: forms[key]=i
for d in range(1,D+1):
    G={}
    for (n,K),lid in forms.items():
        key=((3*n+Q)//2,K+1) if n&1 else (n//2,K)
        if key in G:
            if LC[lid]!=LC[G[key]]: ev.append((LC[lid],LC[G[key]],lid,G[key],d))
        else: G[key]=lid
    forms=G
adj=collections.defaultdict(list)
for e in ev: adj[e[0]].append((e[1],e)); adj[e[1]].append((e[0],e))
for t in tg:
    src=0; dst=LC[t]; prev={src:None}; dq=collections.deque([src])
    # BFS minimizing number of events; prefer earliest
    while dq:
        x=dq.popleft()
        if x==dst: break
        for y,e in sorted(adj[x],key=lambda z:z[1][4]):
            if y not in prev: prev[y]=(x,e); dq.append(y)
    path=[]; x=dst
    while prev.get(x): x0,e=prev[x]; path.append(e); x=x0
    path.reverse()
    print('target label',t,'comp',dst,': path from comp 0 via',len(path),'identifications:',[(e[2],e[3],'d=%d'%e[4]) for e in path], 'max depth',max([e[4] for e in path] or [0]))
print('total cross-comp identification events to depth',D,':',len(ev))
