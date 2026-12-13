# verify the negative cycles of T(n)=n/2 (n even), (3n+1)/2 (n odd)
def T(n): return (3*n+1)//2 if n&1 else n//2
for c0 in (-1,-5,-17):
    orb=[c0]; n=T(c0)
    while n!=c0: orb.append(n); n=T(n)
    odd=sum(x&1 for x in orb)
    print(c0,'length',len(orb),'odd',odd,'orbit',orb, 'product check 3^o vs 2^L:',3**odd,2**len(orb))
