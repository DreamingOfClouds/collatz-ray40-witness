# deepsample/mkt.py: t lists (hex, 128-bit). usage: mkt.py SEED N [extra]  extra=r29 adds t=0..50 and anton classes
import sys, random
seed, n = int(sys.argv[1]), int(sys.argv[2]); R = random.Random(seed)
for _ in range(n): print('%x' % R.getrandbits(128))
if len(sys.argv) > 3 and sys.argv[3] == 'r29':
    for t in range(51): print('%x' % t)
    for c, e in ((5782158, 24), (3462754, 22), (30058974, 28)):
        for _ in range(10): print('%x' % (c + (R.getrandbits(128 - e) << e)))
