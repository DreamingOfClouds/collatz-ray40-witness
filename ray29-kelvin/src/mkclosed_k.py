# kelvin29/src/mkclosed_k.py (agent KE): r29full/mkclosed.py v2 (Steiner-pruned edge-closed table), paths parametrised.
# usage: mkclosed_k.py LABELS WALLET WIT TICKETS OUTDIR
import os
import sys, os, json
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'factory'))
from factory import T, up
labf, walf, witf, tkf, out = sys.argv[1:6]
L = [tuple(map(int, l.split())) for l in open(labf).read().split('\n')[1:] if l]
form = [(a, 3**k) for a, k, c in L]; comp = [c for a, k, c in L]; idx = {f: i for i, f in enumerate(form)}
W = [tuple(map(int, l.split())) for l in open(walf)][1:]
adj = {}
for h in W:
    x, y = idx[T(*h)], idx[T(*up(h))]
    adj.setdefault(x, []).append((y, h)); adj.setdefault(y, []).append((x, h))
R1 = next(i for i, c in enumerate(comp) if c == 1)
used = {0, R1}; maxhop = 0; nh = 0
for l in open(witf):
    if l[0] == 'C': p = l.split(); used.add(int(p[1])); used.add(int(p[2])); nh += 1
    else: maxhop = max(maxhop, nh); nh = 0
maxhop = max(maxhop, nh)
first = {}
for i, c in enumerate(comp): first.setdefault(c, i)
bycomp = {}
for i in used: bycomp.setdefault(comp[i], set()).add(i)
keep = {}; parent = {}; ndrop0 = 0
for c, ls in bycomp.items():
    r = first[c]; par = {r: None}; q = [r]
    for x in q:
        for y, h in adj.get(x, []):
            if y not in par: par[y] = (x, h); q.append(y)
    S = set()
    for i in ls:
        while i is not None and i not in S:
            S.add(i); i = par[i][0] if par[i] else None
    nb = {i: set() for i in S}; eh = {}
    for i in S:
        if par[i]: x, h = par[i]; nb[i].add(x); nb[x].add(i); eh[frozenset((i, x))] = h
    leaves = [i for i in S if len(nb[i]) == 1 and i not in ls]; ndrop0 += len(leaves)
    while leaves:
        i = leaves.pop()
        if i not in nb or len(nb[i]) != 1 or i in ls: continue
        (x,) = nb[i]; nb[x].discard(i); del nb[i]
        if len(nb[x]) == 1 and x not in ls: leaves.append(x)
    S = set(nb)
    root = 0 if c == 0 else (R1 if c == 1 else min(ls))
    order_c = [root]; pr = {root: None}
    for x in order_c:
        for y in sorted(nb[x]):
            if y not in pr: pr[y] = (x, eh[frozenset((x, y))]); order_c.append(y)
    assert set(order_c) == S
    keep[c] = order_c
    for i in S: parent[i] = pr[i]
comps = sorted(keep, key=lambda c: (c != 0, c != 1, c))
cmap = {c: n for n, c in enumerate(comps)}
order = [i for c in comps for i in keep[c]]
lmap = {i: n for n, i in enumerate(order)}
assert order[0] == 0 and comp[R1] == 1
os.makedirs(out, exist_ok=True)
with open(f'{out}/labels_closed.txt', 'w') as f:
    f.write('%d %d\n' % (len(order), len(comps)))
    for i in order: f.write('%d %d %d\n' % (L[i][0], L[i][1], cmap[comp[i]]))
with open(f'{out}/edges_closed.tsv', 'w') as f:
    f.write('# slot kind parent X Y   (kind 1 head; 2: slot is T(h), parent T(9h-1); 3: slot is T(9h-1), parent T(h))\n')
    for n, i in enumerate(order):
        if parent[i] is None: f.write('%d 1 - - -\n' % n); continue
        x, h = parent[i]; assert lmap[x] < n
        kind = 2 if idx[T(*h)] == i else 3
        f.write('%d %d %d %d %d\n' % (n, kind, lmap[x], h[0], h[1]))
with open(f'{out}/wit_closed.txt', 'w') as g:
    for l in open(witf):
        p = l.split()
        if p[0] == 'C': g.write('C %d %d %s %d %d\n' % (lmap[int(p[1])], lmap[int(p[2])], p[3], cmap[int(p[4])], cmap[int(p[5])]))
        else: g.write(l)
from collections import Counter
sz = Counter(cmap[comp[i]] for i in order)
helpers = {parent[i][1] for i in order if parent[i]}
rows = {}
for l in open(tkf):
    if l.startswith('#'): hdr = l; continue
    p = l.rstrip('\n').split('\t'); rows[(int(p[0]), int(p[1]))] = l
with open(f'{out}/used_helpers.tsv', 'w') as f:
    f.write(hdr)
    for h in sorted(helpers): f.write(rows[h])
kinds = Counter((rows[h].split('\t')[2], rows[h].split('\t')[3]) for h in helpers)
print(json.dumps({'labels': len(order), 'components': len(comps), 'R1': lmap[R1], 'used_labels': len(used),
  'path_only_labels': len(order) - len(used), 'max_a_bits': max(L[i][0] for i in order).bit_length(),
  'k_range': [min(L[i][1] for i in order), max(L[i][1] for i in order)], 'max_comp_size': max(sz.values()),
  'edge_helpers': len(helpers), 'unretained_deg1_initial': ndrop0, 'max_hops': maxhop,
  'helper_kinds(kelvin_tag,our_kind)': {f'{a}/{b}': v for (a, b), v in kinds.items()}}))
