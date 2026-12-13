# synth.py C M D MODE : synthetic C-configurations (no pool) through cylib.sib.
# MODE 'single:i'  R0={(c_i,0)}, R1 = every other (c_j,delta), |delta|<=D   (saturated singleton)
# MODE 'phase:i'   R0={(c_i,delta): all delta}, R1 = all other phases, all delta
# MODE 'parity'    R0 = all (c_j,delta) with delta even, R1 = delta odd
# MODE 'pair:i,j,e' R0={(c_i,0),(c_j,e)}, R1 = all others
import sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cylib import *
C=cycle(int(sys.argv[1])); M=int(sys.argv[2]); D=int(sys.argv[3]); mode=sys.argv[4]
allf=[(c,d) for c in C for d in range(-D,D+1)]
if mode.startswith('single:'):
    i=int(mode[7:]); R0={(C[i],0)}
elif mode.startswith('phase:'):
    i=int(mode[6:]); R0={(C[i],d) for d in range(-D,D+1)}
elif mode=='parity':
    R0={(c,d) for c,d in allf if d%2==0}
elif mode.startswith('pair:'):
    i,j,e=map(int,mode[5:].split(',')); R0={(C[i],0),(C[j],e)}
F=[((c,d+D),0 if (c,d) in R0 else 1) for c,d in allf]
s=sib(F,0,1,M,3000000)
print(sys.argv[1],mode,'D=%d'%D,'closed' if s['closed'] else 'open','at rel',s['maxj'],'widths',s['widths'],flush=True)
