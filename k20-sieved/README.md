# Gate-16 ray k20, Shield-sieved, at the ORIGINAL price (e = 30): CLOSED on every Shield point (agent GR7). Computational; not landed.

Ray B(t) = A + S t, A = 385543859986, S = 440301256704 (remap/fams.fam(20); gate u = 165393231634 + 2^24 3^8 u, u = 2 + 4t). Chart class: A = 280260370, S = 0 mod 18345885696.
Shield superset (sieve/RESULT.md, 2adic/hull_k20.tsv): 492 pairwise-disjoint 2-adic cylinders (depth 5..24, mass 4.184%), and **no 3-adic row**. So there is no sub-ray: Q(t) = Shield(B t), and one sieved 2-adic forest covers every Shield point.

**Total: 246,769 leaves = 241,977 chain leaves + 4,792 off leaves.** Max chain depth 47, max chain 40 hops, off leaves depth <= 24. The whole-ray estimate (GR3) was 2^21.9; SS's sieved full-pool estimate was 2^17.3 (164k). The pruned pool came in at 1.5x that estimate.

## 1. Construction: off-hull cylinders pruned at split time, so the forest is never grown on off-hull mass
- **Root tiling** (bin_k20/roots20.py, 2adic/roots_jobs.txt). Recursive split from Z_2:
  - a node disjoint from every hull cylinder becomes an off leaf and is never descended;
  - a node contained in a hull cylinder becomes a job root, split further to depth >= 12 for parallelism;
  - otherwise the node is split.
  - Result: 641 job roots (mass exactly the hull mass) and 4,792 off leaves, which equals SS's minimal off-hull tiling.
  - Every job root lies inside a hull cylinder, so no node below a root is off-hull. Pruning inside fx2m is vacuous, and fx2m is used unchanged.
- **Pool** (prune.py subsets of the full gen pool remap/k20, nested P1 ⊂ P2 ⊂ P3):
  - P1 = r1 (240 GR3 seeds) + h1 (SS's 1,500 full-pool dst chains on hull-weighted points, sieve/k20_h.out): 11,360 labels.
    A calibration on 3 depth-12 roots gave 61.8k leaves and 1,427 missing@47 (cal/).
  - h2 / h3: hull-weighted points (6,000 / 40,000), kept if OPEN@24 on P1 (6.1%), then full-pool dst: 366 + 2,492 chains (bin_k20/samph.py). This gave P2 (25,427 labels).
    The same 3 roots gave 6.5k leaves and 0 missing (cal2/).
  - b1: one full-pool dst chain per block missing@47 after round 1 (200 chains, full-pool depth 24-31). This gave **P3 = final pool, 21,214 helpers, 25,811 labels, 6,776 comps**.
- **Forest:** fx2m mwit 47 via bin/rnd.py, 3 processes, timeout 530 s. No job was killed, so cut.py's resume path was not needed.
  - Round 1 (g1, P2, 641 roots): 241,777 leaves, with 200 blocks missing@47 (depth 45-47, measure 2.05e-12).
  - Round 2 (g2, P3, the 200 blocks): 200 leaves, missing 0.
- **rd.tsv / manifest rd:** R_d counts chain leaves only. Off leaves count as "open" there, so R_47 = 134,849,004,306,432, which equals the sum over off leaves of 2^(47-d), checked. Inside the hull, R_47 = 0.
- **Merge:** merge3.py on P3 with 7-field spec lines (2adic/spec_all.txt) and OPENFILE = the 4,792 off leaves. merge3 asserts global DFS order, pairwise disjointness of chain leaves and off cylinders, and exact measure (chain + off = Z_2). Labels are re-indexed to P3 by (a,k).

## 2. Checks (all pass)
- **Off leaves and tiling** (bin_k20/chk_sieved0.py: chk_sieved.py with the 3-adic check changed to "no 3-adic row"; independent of hull.py):
  - every off leaf has brute-force prefix compatibility with NO hull cylinder;
  - chain + off leaves are prefix-free with exact Kraft sum 1;
  - the wit's L lines equal leaves_sieved.txt.
  - Every chain leaf lies inside some hull cylinder (brute).
- **FULL verify** (bin/verify.py, every leaf, every hop, P3 labels): 241,977 leaves, 1,831,123 hops, 0 failures (2adic/verify_full.log, 3 chunks).
- **Used helpers.** finish.py (NOEMIT, fin/) gives 14,457 helpers (I 14,380 / D 77). recheck.py re-priced them against (A, S) at e = 30, asserted the chart class, and receipt-matched them: 0 failures (2adic/recheck.log).
- **Negative controls** (negctl.log, bin_k20/negctl20.sh; all 8 reject with rc 1):
  - a chain leaf moved to off fails the off check;
  - a dropped off leaf fails Kraft;
  - a dropped chain leaf fails Kraft;
  - a duplicated half of an off leaf fails on overlap;
  - a hull with a 3-adic row is refused by chk_sieved0;
  - one corrupted hop makes verify raise;
  - one corrupted helper gives recheck 1 failure;
  - the helpers re-priced against the k21 buyer give 2,207 failures.

## 3. Coverage (sketch)
Let t be in N with Shield(B t). The chain + off leaves tile Z_2, so t lies in exactly one leaf (res, d).
- **Off leaf.** t avoids every hull cylinder. The superset lemma says Shield(B t) implies t lies in some hull cylinder (k20 has no 3-adic row). So B t is not Shield, a contradiction. Off leaves contain no Shield point, and non-Shield points need no chain (not_source).
- **Chain leaf.** The verified chain holds on the whole class t = res mod 2^d. Every helper is priced (e = 30) against (A, S), which is in the chart class, so shield_priceAt applies at t.
- **Premises not checked here:**
  - the superset lemma hull_sound for k20 (SS: gate_iff + CheapSix forms, starts dropped; checked numerically on 2·10^5 t; Lean pending);
  - the Lean consumer supports_of_edges_sieved, with one root per off leaf (4,792 off roots).
  - No R % 27 case split is needed for k20.

## Widths, for encoding
Pool labels 25,811 (a <= 75 bits, k <= 47, comps 6,776). Used labels 19,270 (a <= 70 bits, k <= 44, comp index <= 6,775). Used helpers 14,457 (X <= 69 bits, Y <= 69 bits). Leaf residues < 2^47, depth <= 47. Chains <= 40 hops.

## Files
- 2adic/: leaves_sieved.txt ("res d", wit order), wit_sieved.txt.gz (L/C blocks, P3 indices), off.tsv ("res d"), hull_k20.tsv, labels_P3.txt.gz, helpers_P3.tsv.gz, pool_P3.json, used_helpers.tsv, manifest.json (finish NOEMIT; its leaf count covers chain leaves only), sieve.json, rd.tsv, merge.json, spec_all.txt, roots_jobs.txt, verify_full.log, recheck.log.
- counts.json (counts, widths, depth histograms, uncompressed sha256); SHA256SUMS for the stored files.
- Work dirs: P1-P3 (pools), s/ (chain files h1-h3, b1), g1/g2 (fx2m runs), M/ (merge), f/, fin/, vf/, cal/, cal2/.
- Tools: bin_k20/ (roots20.py, samph.py, chk_sieved0.py, negctl20.sh; also in gate/bin), plus the existing prune, fx2m/rnd, merge3, verify, finish (NOEMIT), recheck, dst.
- Cost: about 12 CPU-min, <= 3 processes, all in the foreground under timeout. Nothing is left running.
