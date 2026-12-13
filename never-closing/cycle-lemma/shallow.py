# shallow.py C S : every same-cycle pair X=c_i+sigma (sigma = 3^{K_X} s odd), Y=c_j+3^delta*sigma, |delta|<=2, that is
# identified within S steps, with the merge cylinders written in X's own coordinate sigma (mod 2^step) and the forced
# common image.  Exact integer DFS (delta<0 handled by scaling sigma=3^|delta|*tau).
import sys
def T(n): return (3*n+1)//2 if n&1 else n//2
def cycle(c0):
    o=[c0]; n=T(c0)
    while n!=c0: o.append(n); n=T(n)
    return o
def step(f,e):
    n,K=f; y=n+e*3**K
    return ((3*y+1)//2,K+1) if y&1 else (y//2,K)
C=cycle(int(sys.argv[1])); S=int(sys.argv[2])
for ci in C:
    for cj in C:
        for d in range(-2,3):
            if ci==cj and d==0: continue
            a,b=(0,d) if d>=0 else (-d,0)
            X=step((ci,a),1); Y=step((cj,b),1); stack=[(X,Y,1,1)]; hits=[]
            while stack:
                X,Y,j,r=stack.pop()
                if X==Y: hits.append((j,r,X)); continue
                if j<S:
                    for e in (0,1): stack.append((step(X,e),step(Y,e),j+1,r|(e<<j)))
            for j,r,(n,K) in sorted(hits):
                sx=(r*3**a)%(2**j)        # sigma_X = 3^a tau
                print('X=%d+sigma, Y=%d+3^%d*sigma: identified after %d steps on sigma = %d mod 2^%d (common image %d + 3^%d*w in tau-units, K gain %d)'%(ci,cj,d,j,sx,j,n,K,K-a))
