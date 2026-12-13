# extract_cyl.py STAGE_DIR R/A OUTDIR : cut one cylinder out of the combined files (helpers/labels/leaves/witness) into
# OUTDIR/{helpers.tsv,labels.txt,leaves.txt,witness.txt} in the r512-forests format. Then, as in r512:
#   fx4 wit 62 l.txt w.txt A R < labels.txt   (A = a, R = r of the cylinder; leaf set must equal leaves.txt)
import sys, os, gzip
d, cy, out = sys.argv[1], sys.argv[2], sys.argv[3]; os.makedirs(out, exist_ok=True)
rd = lambda n: gzip.open(os.path.join(d, n + '.gz'), 'rt')
with open(out + '/helpers.tsv', 'w') as f:
    for l in rd('helpers.tsv'):
        if l[0] == '#' or l.split('\t', 1)[0] == cy: f.write(l if l[0] == '#' else l.split('\t', 1)[1])
with open(out + '/leaves.txt', 'w') as f:
    for l in rd('leaves.txt'):
        if l[0] == '#' or l.split('\t', 1)[0] == cy: f.write(l if l[0] == '#' else l.split('\t', 1)[1])
for n in ('labels.txt', 'witness.txt'):
    on = False
    with open(os.path.join(out, n), 'w') as f:
        for l in rd(n):
            if l.startswith('#CYL'): on = l.split()[1] == cy; continue
            if on: f.write(l)
