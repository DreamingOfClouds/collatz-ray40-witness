# Gate-16 ray k21, Shield-sieved, at the ORIGINAL price (e = 30): CLOSED on every Shield point (agent SR). Computational; not landed.

Ray B(t) = A + S t, A = 165393231634, S = 880602513408 (gate u = 165393231634 + 2^24 3^8 u, u = 0 + 8t). Chart class: A = 280260370, S = 0 mod 18345885696.
Shield superset (sieve/RESULT.md, ../../../sieve/hull_k21.tsv): 397 2-adic cylinders (depth <= 25) and one whole class t = 0 mod 27.

**Total: 123,286 leaves (120,457 chain leaves + 2,829 off leaves).** The unsieved whole-ray forest had 4,000,068.

## 1. Sieved 2-adic forest (2adic/): statement for Q(t) = Shield(B t) and t mod 27 != 0
- Source: ../pkg (4,000,068 leaves, CLOSED, fully verified), pool P13 (2adic/labels_P13.txt.gz, sha edf251827bdf0d9759a460f4cf520df1b347fda135336a57c5604bf5b431c545). Label indices are unchanged.
- Built by bin/sievef.py:
  - keep a chain leaf iff its cylinder meets the hull (69,572);
  - replace every maximal subtree of non-meeting leaves by one off leaf (2,829, depth <= 23).
- Files:
  - leaves_sieved.txt: chain leaves "res d", in wit order;
  - wit_sieved.txt.gz: L/C blocks, only for chain leaves;
  - off.tsv: off leaves "res d";
  - used_helpers.tsv;
  - sieve.json (depth histograms);
  - hull_k21.tsv.
- Checks:
  - **Off leaves.** bin/chk_sieved.py is independent of hull.py. Each off leaf is checked by brute-force prefix compatibility against every hull cylinder: none is compatible. So every t in an off leaf avoids the 2-adic hull. The hull has exactly one 3-adic row, t = 0 mod 27. That class meets every 2-adic cylinder, so off leaves are off only on t mod 27 != 0; the sub-ray covers the rest.
  - **Tiling.** Chain + off leaves are prefix-free (bit-reversed sort, adjacent pairs) with exact Kraft sum 1, so they tile Z_2 exactly.
  - **Wit.** The wit's L lines equal leaves_sieved.
  - **FULL verify** (bin/verify.py, every leaf, every hop): 69,572 leaves, 511,246 hops, 0 failures.
  - **Used helpers.** finish.py logic (NOEMIT, in fin/) gives 14,913 helpers. recheck.py re-priced (e = 30) and receipt-matched all of them: 0 failures.

## 2. Sub-ray t = 0 + 27 s (subray/): B'(s) = A' + S' s, A' = A + 0 S = 165393231634, S' = 27 S = 23776267862016
- **The sieve is vacuous here.** In s, the donor form replace729_10 has 2-adic and 3-adic period 1. Every s >= 1 is Shield (forms.py: 2999/3000 of s < 3000). So the whole sub-ray is built, with no off leaves.
- **Pool.** The full gen pool (bin/mklab.py; helpers with receipts) has labels identical to SS's targets/pools/ss_k21sub_labels.txt (cmp). P1 = prune(the 120 full-pool chains of sieve/k21sub.out).
  - A full-pool fx2m round ran cylinder 0 mod 16, then 60 cylinders mod 64 under a 520 s cap (34 finished, 3 killed, 23 unstarted).
  - P2 = prune(P1 chains + every component used by those full-pool witnesses) = 35,401 helpers, 40,457 labels, 9,262 comps.
- **Forest.** fx2m wit, limit 47, on P2, all 64 cylinders mod 64 (sub/b2): missing 0. merge2 checked DFS order, disjointness, exact tiling and chain endpoints, giving **50,885 leaves**, max depth 23, max chain 42.
- **Control.** Every cylinder that finished on the FULL pool has leaves byte-identical to the P2 run (34/34 cylinders mod 64, and cylinder 0 mod 16 as a set).
- **Checks:**
  - FULL verify: every leaf, 389694 hops, 0 failures.
  - used helpers 18,619: re-priced against (A', S') at e = 30 and receipt-matched, 0 failures. recheck.py also asserts the chart class for (A', S').
  - chk_sieved tiling (Kraft = 1): OK.
- **Price.** A' = A and S' = 0 mod 18345885696, so the sub-ray stays in the chart class and shield_priceAt applies at its Shield points.
- **Files:** leaves_rd.txt, wit.txt.gz, labels_P2.txt, pool_P2.json, used_helpers.tsv, rd.tsv, merge.json, spec.txt, verify_full.log, recheck.log.

## 3. Coverage (sketch)
Let t be in N with Shield(B t). Split on t mod 27.
- **t = 0 mod 27.** Write t = 0 + 27 s, so B t = B'(s). The sub-ray chain leaves tile Z_2 in s, so s lies in some leaf (res, d).
  - That leaf's chain is verified on the whole class s = res mod 2^d, so it gives a chain for B'(s), with every helper priced against (A', S').
  - shield_priceAt applies, since (A', S') is in the chart class and B'(s) is Shield.
- **t != 0 mod 27.** The sieved 2-adic leaves tile Z_2, so t lies in exactly one of them.
  - If it is a chain leaf, its verified chain covers t, with helpers priced against (A, S), and shield_priceAt applies at t.
  - If it is an off leaf, t avoids every hull cylinder and t != 0 mod 27. The superset says Shield(B t) implies t = 0 mod 27 or t lies in a hull cylinder. Both fail, so B t is not Shield, a contradiction.
  - Off leaves therefore contain no Shield point. Non-Shield points need no chain (not_source).
- **Premises not checked here:**
  - the superset lemma hull_sound (SS: gate_iff + CheapSix forms, starts dropped; checked numerically on 2·10^5 t per ray, Lean pending);
  - the Lean consumers, i.e. supports_of_edges_sieved for the off roots, plus a case split on R % 27 joining the two forests.

## Widths, for encoding
- 2-adic: pool labels 104764 (a <= 76 bits, k <= 49, comps 17152); used labels 16803 (a <= 68 bits, k <= 44, comp index <= 17140); used helpers 14913 (X <= 68 bits, Y <= 70 bits); leaf residues < 2^36, depth <= 36; chains <= 33 hops.
- sub-ray: pool labels 40457 (a <= 79 bits, k <= 54, comps 9262); used labels 23507 (a <= 69 bits, k <= 48, comp index <= 9261); used helpers 18619 (X <= 68 bits, Y <= 75 bits); leaf residues < 2^23, depth <= 23; chains <= 42 hops.

## Other
- negctl.log has 7 controls; all reject:
  - a chain leaf moved into off.tsv fails the off check;
  - a dropped off leaf, and a dropped sub-ray leaf, each fail Kraft;
  - one corrupted hop makes verify raise, in both wit files;
  - one corrupted helper gives recheck 1 failure, in both helper lists.
- Hashes (uncompressed): counts.json, and SHA256SUMS for the files as stored.
- Tools: bin/sievef.py, bin/chk_sieved.py, bin/negctl_sr.sh, bin/pkg_sr.py; existing tools mklab, prune, rnd/fx2m, merge2, verify, finish (NOEMIT), recheck.
- Work dirs: f/ (sieve output), fin/ (helper extraction), sub/ (pools full/P1/P2, runs a1/a2/b2, merge M).

