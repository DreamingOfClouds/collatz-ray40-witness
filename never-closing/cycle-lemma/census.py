# census.py LAB D h:u ... : at depth D (reported whether it is a snapshot: all values periodic) list the smaller root
# class by cycle, with (value, K - K_min) of its forms on each cycle and the number of opposite-root forms on that cycle.
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cylib import *
lab=sys.argv[1]; D=int(sys.argv[2]); NC,rows=load(lab)
for hu in sys.argv[3:]:
    h,u=map(int,hu.split(':')); th=Thread(NC,rows,h,u)
    while th.d<D and not th.joined(): th.step()
    if th.joined(): print(hu,'CLOSES at',th.d,flush=True); continue
    Q=th.Q; r0,r1=th.root(0),th.root(1)
    C={'R0':defaultdict(list),'R1':defaultdict(list)}
    for (n,K),(c,l) in th.forms.items():
        r=th.root(c)
        if r in (r0,r1):
            v=n//Q if n%Q==0 else None
            C['R0' if r==r0 else 'R1'][CYC[v][0] if v in CYC else '?'].append((v,K))
    sz=lambda k: sum(map(len,C[k].values()))
    small='R0' if sz('R0')<=sz('R1') else 'R1'; other='R1' if small=='R0' else 'R0'
    Kref=min(K for v in C[small].values() for (_,K) in v)
    det=['%s%s/opp%d'%(cy_,sorted((v,K-Kref) for v,K in C[small][cy_])[:6],len(C[other].get(cy_,[]))) for cy_ in (-1,-5,-17,0,1) if cy_ in C[small]]
    print('%s periodic=%s small=%s(%s) | %s'%(hu,th.periodic(),small,' '.join('%s:%d'%(k,len(v)) for k,v in sorted(C[small].items(),key=str)),' ; '.join(det)),flush=True)
