# avoid.py: never-merging points for a single form.
# X = c + 3^K s (c on a cycle) at the point where X takes the value x (sigma = x - c = 3^K s must be odd).
# A partner Y = c' + 3^(K+delta) s takes the value y = c' + 3^delta * sigma.  X and Y are identified (as affine maps on a
# cylinder) iff at some step j: T^j x = T^j y and K + o_x(j) = K + delta + o_y(j)  (value + slope; AC Thm 4).
# meets(x, y, delta) decides this exactly for rational x, y in Z[1/3] (both orbits are followed until periodic).
# Lemma used for the finite window: if X's orbit reaches -1 after e_x even steps then a merge forces delta >= -e_x,
# and if x < 0 < y no merge is possible (T preserves sign).
import sys
from fractions import Fraction as Fr
def Tq(v):
    return (3*v+1)/2 if v.numerator%2 else v/2
def T(n): return (3*n+1)//2 if n&1 else n//2
def cycle(c0):
    o=[c0]; n=T(c0)
    while n!=c0: o.append(n); n=T(n)
    return o
CYCV={x:c0 for c0 in (-1,-5,-17,0,1) for x in cycle(c0)}
def orbit_info(v,cap=200000):
    """follow v until it is an integer on a known cycle; return list of (value, odd-count) up to and including entry"""
    v=Fr(v); o=0; tr=[(v,0)]
    for j in range(cap):
        if v.denominator==1 and int(v) in CYCV: return tr
        if v.numerator%2: o+=1
        v=Tq(v); tr.append((v,o))
    raise RuntimeError('cap')
def meets(x,y,delta):
    """exact: are X (value x, K=0) and Y (value y, K=delta) ever identified?"""
    tx=orbit_info(x); ty=orbit_info(y)
    n=max(len(tx),len(ty))+40   # after both are periodic, the pair state is periodic with period dividing lcm(lengths)<=11*3
    vx,ox=tx[0]; vy,oy=ty[0]; ox=0; oy=0
    vx=Fr(x); vy=Fr(y)
    for j in range(n+70):
        if vx==vy and ox==delta+oy: return j
        if vx.numerator%2: ox+=1
        if vy.numerator%2: oy+=1
        vx=Tq(vx); vy=Tq(vy)
    return None
def e_count(x):
    """number of even steps of x before reaching -1 (None if it does not reach -1)"""
    v=Fr(x); e=0
    for j in range(100000):
        if v==-1: return e
        if v.denominator==1 and int(v) in CYCV: return None
        if v.numerator%2==0: e+=1
        v=Tq(v)
    return None
ALLC=sorted(CYCV)
def singleton_check(c,x,verbose=False):
    """X=c+sigma at value x (x<0 reaching -1, sigma=x-c odd and >0). Check every partner c' on every known cycle and
       every delta in the finite window [-e_x, delta_+(c')) (below: slope balance impossible; from delta_+ on y>0>x)."""
    sigma=x-c; assert sigma%2==1 and sigma>0 and x<0
    ex=e_count(x); assert ex is not None
    bad=[]; checked=0
    for cp in ALLC:
        d=-ex
        while True:
            y=Fr(cp)+Fr(3)**d*sigma
            if y>0: break
            if not (cp==c and d==0):
                checked+=1
                j=meets(x,y,d)
                if j is not None: bad.append((cp,d,j))
            d+=1
    return ex,checked,bad
if __name__=='__main__':
    for c0 in (-5,-17):
        for c in cycle(c0):
            found=None
            for sigma in range(1,-c,2):
                x=c+sigma
                if x>=0 or e_count(x) is None: continue
                ex,checked,bad=singleton_check(c,x)
                if not bad: found=(sigma,x,ex,checked); break
                else: print('   c=%d sigma=%d x=%d: merging partners (c\',delta,step) %s'%(c,sigma,x,bad[:5]))
            print('cycle %d phase c=%d: never-merging point sigma=%s (x=%s, e_x=%s), partners checked in window: %s'%((c0,c)+(found if found else (None,None,None,None))),flush=True)
