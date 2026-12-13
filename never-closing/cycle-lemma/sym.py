# sym.py: for a cycle C of T, pairs X=c_i+3^a*tau, Y=c_j+3^b*tau (tau odd), delta=b-a.
# Exact DFS over the bits of tau (bit0=1), forms (n,K) on the remaining variable w: read bit e: y=n+e*3^K;
# odd -> ((3y+1)/2,K+1), even -> (y/2,K). Identified iff equal (n,K).  Reports, per (i,j,delta),
# the measure of odd tau on which X,Y are identified within M steps, and the list of merge cylinders.
import sys
def T(n): return (3*n+1)//2 if n&1 else n//2
def cyc(c0):
    o=[c0]; n=T(c0)
    while n!=c0: o.append(n); n=T(n)
    return o
def step(f,e):
    n,K=f; y=n+e*3**K
    return ((3*y+1)//2,K+1) if y&1 else (y//2,K)
def pair(cx,cy,delta,M):
    a,b=(0,delta) if delta>=0 else (-delta,0)
    X=(cx,a); Y=(cy,b)
    # first bit of tau is 1
    X=step(X,1); Y=step(Y,1)
    res=[]  # (depth j, residue r of tau mod 2^j)
    stack=[(X,Y,1,1)]
    while stack:
        X,Y,j,r=stack.pop()
        if X==Y: res.append((j,r)); continue
        if j>=M: continue
        for e in (0,1):
            stack.append((step(X,e),step(Y,e),j+1,r|(e<<j)))
    meas=sum(2.0**(-(j-1)) for j,r in res)
    return meas,sorted(res)
if __name__=='__main__':
    c0=int(sys.argv[1]); M=int(sys.argv[2]); D=int(sys.argv[3])
    C=cyc(c0); L=len(C)
    print('cycle',C)
    for i in range(L):
        for j in range(L):
            for d in range(-D,D+1):
                if i==j and d==0: continue
                m,res=pair(C[i],C[j],d,M)
                if m>0:
                    jm=min(x for x,_ in res)
                    print('X=%d+tau  Y=%d+3^%d tau : measure %.6f  first merge at step %d  cylinders(<=8): %s'%(C[i],C[j],d,m,jm,
                          ['tau=%d mod 2^%d'%(r,x) for x,r in res[:8]]))
