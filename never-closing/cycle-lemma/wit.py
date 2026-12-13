# wit.py: never-closing witnesses for a root class that is a single form X (value c on a cycle, slope 3^{K_X}).
# Point: X takes the value x (x negative, orbit reaches -1; sigma = x - c odd).  Partner Y (value c', slope K_X+delta)
# then takes y = c' + 3^delta * sigma.  B(c,x) = set of (c',delta) with which X is identified at that point.
# B is FINITE and computed exactly (meets() from avoid.py) over a window justified by:
#   (a) slope balance: a merge at step j needs delta = e_y(j) - e_x(j) >= -e_x  (e = number of even steps);
#   (b) sign: T preserves sign, x's orbit is negative, so y > 0 never meets;
#   (c) size: on negative integers |T n| >= |n| for odd n, so |y_j| >= |y| / 2^{e_y(j)}; a merge at step j needs
#       |y| <= Xmax * 2^{delta+e_x} (Xmax = max |x_j|); for sigma < 0, |y| >= 3^delta |sigma| - 2, so large delta is out.
# usage: python3 wit.py pool          -> B(c,x) = {} search for every phase of -5, -17, 0 and 1-2 (pool-independent)
#        python3 wit.py LAB D0 h:u ... -> per point (singleton small class at D0 >= snapshot): find x with
#           P(d) cap B(c,x) = {} for all d >= D0 (drift of the partners' delta followed until it leaves B's window)
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from avoid import meets, e_count, Tq, CYCV, cycle
from fractions import Fraction as Fr
def T(n): return (3*n+1)//2 if n&1 else n//2
ALLC=sorted(CYCV)
DENS={-1:Fr(1),-5:Fr(2,3),-17:Fr(7,11),1:Fr(1,2),0:Fr(0)}   # odd-step density per cycle
MARG=24   # > L_X + L_Y: delta oscillates by < L within a turn
def xorbit_max(x):
    v=Fr(x); m=abs(v)
    while v!=-1: v=Tq(v); m=max(m,abs(v))
    return m
def Bset(c,x):
    sigma=x-c; assert sigma%2==1 and x<0
    ex=e_count(x); assert ex is not None
    Xm=xorbit_max(x); B=[]; n=0
    for cp in ALLC:
        d=-ex
        while True:
            y=Fr(cp)+Fr(3)**d*sigma
            if sigma>0 and y>0: break                                   # (b), and y grows with delta
            if sigma<0 and d>=0 and Fr(3)**d*(-sigma)-2 > Xm*2**(d+ex): break   # (c), monotone in delta
            if not (cp==c and d==0) and y<0:
                n+=1
                j=meets(x,y,d)
                if j is not None: B.append((cp,d))
            d+=1
    return ex,set(B),n
def cands(c,lim=80):
    return [x for x in range(-1,-lim,-1) if (x-c)%2==1 and e_count(x) is not None]
if __name__=='__main__':
    if sys.argv[1]=='pool':
        for c0 in (-5,-17,0,1,-1):
            for c in cycle(c0):
                best=None
                for x in cands(c,60):
                    ex,B,n=Bset(c,x)
                    if best is None or len(B)<len(best[2]): best=(x,ex,B,n)
                    if not B: break
                x,ex,B,n=best
                print('cycle %d phase %d: x=%d (sigma=%d, e_x=%d) window partners %d, merging partners B=%s'%(c0,c,x,x-c,ex,n,sorted(B) if len(B)<12 else '%d of them'%len(B)),flush=True)
        sys.exit()
    from cylib import load, Thread, CYC
    lab=sys.argv[1]; D0=int(sys.argv[2]); NC,rows=load(lab)
    for hu in sys.argv[3:]:
        h,u=map(int,hu.split(':')); th=Thread(NC,rows,h,u)
        while th.d<D0: th.step()
        assert not th.joined()
        Q=th.Q; r0,r1=th.root(0),th.root(1)
        if not th.periodic(): print(hu,'not periodic at',D0); continue
        cls={}
        for (n,K),(cc,l) in th.forms.items(): cls.setdefault(th.root(cc),[]).append((n//Q,K))
        small=r0 if len(cls[r0])<=len(cls[r1]) else r1
        if len(cls[small])!=1: print('%s: small class has %d forms (not a singleton) -> see fullw'%(hu,len(cls[small]))); continue
        cX,KX=cls[small][0]
        P=[(v,K-KX) for (n,K),(cc,l) in th.forms.items() for v in [n//Q] if not (v==cX and K==KX)]
        Xc=CYC[cX][0]; phases=cycle(Xc)
        Bc={c:[(x,)+Bset(c,x)[1:2] for x in cands(c,30)] for c in phases}   # per phase: list of (x, B)
        frozen=lambda c_: CYC[c_][0]==Xc
        # settled regime: per phase choose x whose B avoids all frozen partners at every rotation of the cycle
        cur=list(P); cx=cX; choice={}
        for r in range(len(phases)):
            fr=set(p for p in cur if frozen(p[0]))
            for x,B in Bc[cx]:
                if not (fr & B): choice[cx]=(x,B); break
            ox=cx&1; cur=[(T(c_),d_+(c_&1)-ox) for c_,d_ in cur]; cx=T(cx)
        if len(choice)<len(phases):
            print('%s: singleton at %d: no settled witness (frozen partners hit every candidate x at some phase)'%(hu,cX),flush=True); continue
        lo=min(min((d for c_,d in B),default=0) for x,B in choice.values()); hi=max(max((d for c_,d in B),default=0) for x,B in choice.values())
        # transient regime: walk d upward; at each d need SOME candidate x clean against all partners
        cur=list(P); cx=cX; dd=D0; bad=[]; settled=None; used=set()
        while dd<D0+20000:
            Pset=set(cur)
            ok=[x for x,B in Bc[cx] if not (Pset & B)]
            if not ok: bad.append(dd)
            else: used.add(ok[0])
            drifting=[(c_,d_) for c_,d_ in cur if not frozen(c_)]
            # drifting partners have left [lo-1,hi+1] for good once all are on the side they drift to
            # a drifting partner is out for good once it is past the window on the side it drifts to (densities differ)
            def gone(c_,d_):
                if DENS[CYC[c_][0]]<DENS[Xc]: return d_<lo-MARG
                return d_>hi+MARG
            if all(gone(c_,d_) for c_,d_ in drifting) and not (Pset & choice[cx][1]):
                settled=dd; break
            ox=cx&1; cur=[(T(c_),d_+(c_&1)-ox) for c_,d_ in cur]; cx=T(cx); dd+=1
        res='settled at d=%s with x per phase %s; depths D0..settle without a clean candidate: %s; x used before settle: %s'%(settled,{c:v[0] for c,v in choice.items()},bad[:10] if bad else 'none',sorted(used))
        print('%s: singleton at value %d; %s'%(hu,cX,res),flush=True)
