# Gate-16 ray k22, Shield-sieved, at the ORIGINAL price (e = 30): CLOSED on every Shield point (agent SR). Computational; not landed.

Ray B(t) = A + S t, A = 1486297001746, S = 1761205026816 (gate u = 165393231634 + 2^24 3^8 u, u = 12 + 16t). Chart class: A = 280260370, S = 0 mod 18345885696.
Shield superset (sieve/RESULT.md, ../../../sieve/hull_k22.tsv): 72 2-adic cylinders (depth <= 22) and one whole class t = 6 mod 27.

**Total: 112,125 leaves (111,570 chain leaves + 555 off leaves).** The unsieved whole-ray forest had 8,711,596.

## 1. Sieved 2-adic forest (2adic/): statement for Q(t) = Shield(B t) and t mod 27 != 6
- Source: ../pkg2 (8,711,596 leaves + 63,424 open cylinders (99.946%), fully verified), pool P9 (2adic/labels_P9.txt.gz, sha 1456d8c8331204ba5a52dfad3d66a02c0a212389f2f5c7135f7e4c4834cdc63d). Label indices are unchanged.
- Built by bin/sievef.py:
  - keep a chain leaf iff its cylinder meets the hull (88,436);
  - replace every maximal subtree of non-meeting leaves and declared-open cylinders by one off leaf (555, depth <= 22). All 63,424 open cylinders of pkg2 lie off the hull and are absorbed into off leaves (checked).
- Files:
  - leaves_sieved.txt: chain leaves "res d", in wit order;
  - wit_sieved.txt.gz: L/C blocks, only for chain leaves;
  - off.tsv: off leaves "res d";
  - used_helpers.tsv;
  - sieve.json (depth histograms);
  - hull_k22.tsv.
- Checks:
  - **Off leaves.** bin/chk_sieved.py is independent of hull.py. Each off leaf is checked by brute-force prefix compatibility against every hull cylinder: none is compatible. So every t in an off leaf avoids the 2-adic hull. The hull has exactly one 3-adic row, t = 6 mod 27. That class meets every 2-adic cylinder, so off leaves are off only on t mod 27 != 6; the sub-ray covers the rest.
  - **Tiling.** Chain + off leaves are prefix-free (bit-reversed sort, adjacent pairs) with exact Kraft sum 1, so they tile Z_2 exactly.
  - **Wit.** The wit's L lines equal leaves_sieved.
  - **FULL verify** (bin/verify.py, every leaf, every hop): 88,436 leaves, 546,869 hops, 0 failures.
  - **Used helpers.** finish.py logic (NOEMIT, in fin/) gives 18,899 helpers. recheck.py re-priced (e = 30) and receipt-matched all of them: 0 failures.

## 2. Sub-ray t = 6 + 27 s (subray/): B'(s) = A' + S' s, A' = A + 6 S = 12053527162642, S' = 27 S = 47552535724032
- **The sieve is vacuous here.** In s, the donor form replace729_10 has 2-adic and 3-adic period 1. Every s >= 0 is Shield (forms.py: 3000/3000 of s < 3000). So the whole sub-ray is built, with no off leaves.
- **Pool.** The full gen pool (bin/mklab.py; helpers with receipts) has labels identical to SS's targets/pools/ss_k22sub_labels.txt (cmp). P1 = prune(the 120 full-pool chains of sieve/k22sub.out).
  - A full-pool fx2m round ran 13 of 64 cylinders mod 64.
  - P2 = prune(P1 chains + every component used by those full-pool witnesses) = 19,176 helpers, 19,946 labels, 3,352 comps.
- **Forest.** fx2m wit, limit 47, on P2, all 64 cylinders mod 64 (sub/b2): missing 0. The per-cylinder runs report 23,146 leaves; 12 of them are shallow leaves (depth 3-5, above the mod-64 split) repeated across cylinders, which merge2 dedups. merge2 checked DFS order, disjointness, exact tiling and chain endpoints, giving **23,134 leaves**, max depth 31, max chain 29.
- **Control.** Every cylinder that finished on the FULL pool has leaves byte-identical to the P2 run (13/13).
- **Checks:**
  - FULL verify: every leaf, 151098 hops, 0 failures.
  - used helpers 8,509: re-priced against (A', S') at e = 30 and receipt-matched, 0 failures. recheck.py also asserts the chart class for (A', S').
  - chk_sieved tiling (Kraft = 1): OK.
- **Price.** A' = A and S' = 0 mod 18345885696, so the sub-ray stays in the chart class and shield_priceAt applies at its Shield points.
- **Files:** leaves_rd.txt, wit.txt.gz, labels_P2.txt, pool_P2.json, used_helpers.tsv, rd.tsv, merge.json, spec.txt, verify_full.log, recheck.log.

## 3. Coverage (sketch)
Let t be in N with Shield(B t). Split on t mod 27.
- **t = 6 mod 27.** Write t = 6 + 27 s, so B t = B'(s). The sub-ray chain leaves tile Z_2 in s, so s lies in some leaf (res, d).
  - That leaf's chain is verified on the whole class s = res mod 2^d, so it gives a chain for B'(s), with every helper priced against (A', S').
  - shield_priceAt applies, since (A', S') is in the chart class and B'(s) is Shield.
- **t != 6 mod 27.** The sieved 2-adic leaves tile Z_2, so t lies in exactly one of them.
  - If it is a chain leaf, its verified chain covers t, with helpers priced against (A, S), and shield_priceAt applies at t.
  - If it is an off leaf, t avoids every hull cylinder and t != 6 mod 27. The superset says Shield(B t) implies t = 6 mod 27 or t lies in a hull cylinder. Both fail, so B t is not Shield, a contradiction.
  - Off leaves therefore contain no Shield point. Non-Shield points need no chain (not_source).
- **Premises not checked here:**
  - the superset lemma hull_sound (SS: gate_iff + CheapSix forms, starts dropped; checked numerically on 2·10^5 t per ray, Lean pending);
  - the Lean consumers, i.e. supports_of_edges_sieved for the off roots, plus a case split on R % 27 joining the two forests.

## Widths, for encoding
- 2-adic: pool labels 67922 (a <= 76 bits, k <= 48, comps 11130); used labels 17420 (a <= 68 bits, k <= 43, comp index <= 11129); used helpers 18899 (X <= 71 bits, Y <= 71 bits); leaf residues < 2^45, depth <= 45; chains <= 32 hops.
- sub-ray: pool labels 19946 (a <= 83 bits, k <= 53, comps 3352); used labels 9379 (a <= 75 bits, k <= 48, comp index <= 3351); used helpers 8509 (X <= 74 bits, Y <= 76 bits); leaf residues < 2^31, depth <= 31; chains <= 29 hops.

## Other
- negctl.log has 7 controls; all reject:
  - a chain leaf moved into off.tsv fails the off check;
  - a dropped off leaf, and a dropped sub-ray leaf, each fail Kraft;
  - one corrupted hop makes verify raise, in both wit files;
  - one corrupted helper gives recheck 1 failure, in both helper lists.
- Hashes (uncompressed): counts.json, and SHA256SUMS for the files as stored.
- Tools: bin/sievef.py, bin/chk_sieved.py, bin/negctl_sr.sh, bin/pkg_sr.py; existing tools mklab, prune, rnd/fx2m, merge2, verify, finish (NOEMIT), recheck.
- Work dirs: f/ (sieve output), fin/ (helper extraction), sub/ (pools full/P1/P2, runs a1/a2/b2, merge M).

