# conn/RESULT.md (agent CM): which connections mattered on line nine, predictability, transfer, contraction

Our own code only (fx4/ds from r3x, factory.gen_helpers); exact integers. No posts, no Lean. ~47 CPU-min.

## 1. Essential helpers (line nine, B = 83382330748690 + 190210142896128 m)
- ess.c = fx4 tree + per-leaf class graph; a helper is *essential* if it is an s-t bridge (arm T(B) vs arm T(9B-1)) at some leaf
  of the depth-17 tree (fixed-tree test; exact, since fewer helpers cannot close an internal node).
- Full gen pool (844,243; 797,666 non-loop edges): **E1 = 4,408 essential** (4,376 I, 32 D). 2,746/5,567 leaves have no bridge.
  Greedy minimal sufficient set inside the union of shortest paths (7,867): 6,017 / 6,016 / 6,029 (3 orders, core 5,856), contains E1.
  Inside the landed 7,507-table: 5,930 single-removal essential, greedy 6,086.
- E1 is essential for DEPTH, not closure: pool minus E1, ds on 120 random t: all close, depth <= 21 (est 3.8e5 leaves vs 6.1e3).
- Roles: 3,936 relays (no endpoint in an arm class at the leaf), 163 touch arm0, 376 arm1, 67 both. First-contact clocks 0-15.
- Templates: helper ~ 2^u 3^v (T_h(B) - d), u = E, v = J - k_h (k0 = 24, k1 = 25). E1: J <= 9 for 71% (pool 28%), d=1 lift 1.9,
  d=-17 lift 0.24, Direct lift 0.2, multi-template helpers lift 2-4.
- Transported pool (n-701f926494's 5,135 via pool_helpers, then t = 3+9m; 4,277 pass 2098/2304, not Raised, bounds; mali's
  4,023 replay subset not reproduced): 851 coincide with gen helpers; only **167 of E1 are transported** (157 I, 10 P).
  The transported pool has the SAME template profile (J<=9 71%, head<=12 94%) - the difference is centring: 80% of E1 satisfy
  |X 3^k/Y - (a_h - d)| < 1 (aligned with this buyer's arm), vs 53% of the transported helpers.
- Top: three b41472_18610 helpers (2^51 3^5, 2^63 3^3, 2^61 3^7; arm0@12 -> relay -> arm1@0) are each essential on the same
  360 leaves (depths 9-16); the b124416_32946 chain on ~210.  Table: E1_l9.json.

## 2. Rule P (fit on line nine, then frozen), from (A,S) only
Gen templates with kind I, d != -17, J - k0 <= -15, headroom log2(2^30 S / Y) <= 12.
Line nine: 102,071 helpers (12.1%); recall E1 0.640 (random equal-size 0.126), greedy-min 0.619.

## 3. Closure (fx4 wit cylinders; ds = 120/60 random 128-bit t, evidence only)
| family | pool | closure | depth | leaves |
|---|---|---|---|---|
| line nine | full gen 844k | CLOSED | 17 | 5,567 |
| line nine | P 102k | CLOSED (full forest) | 24 | 30,979 |
| line nine | random 102k | ds: depths to 49 | - | est 4.8e12 |
| (2,24) t=25 mod 27: 178487402196754+2^30 3^11 s | full gen 977k | CLOSED | 18 | 4,815 |
| (2,24) | P 101k (10.3%) | NOT SHOWN CLOSED: t = 0,2,3 mod 8 and 9 mod 16 closed (7/16 of Z_2, depth <= 35); 1 mod 16 timed out twice (165 s); 4-7 mod 8 not run (budget); ds 120/120 <= 22 | >=35 | est 1.8e5 |
| (2,24) | random 101k | ds to 45 | - | est 1.1e12 |
| ray 29 | full gen 694k | ds 60/60 <= 23 | - | est 1.4e6 |
| ray 29 | P 132k (19.1%) | ds 60/60 <= 33 | - | est 4.2e8 |
| ray 29 | random 132k | ds 30-49 | - | est 1.9e13 |
Ray-29 recall vs gen-sourced used helpers (39,738): P 0.419, random 0.190.
R_d line nine P: 14:6642 15:5782 16:3325 17:1676 18:871 19:414 20:182 21:79 22:34 23:11 24:0.
R_d (2,24) full: 12:1244 13:723 14:195 15:28 16:5 17:2 18:0.

## 3b. Out-of-sample
(2,24) full-gen bridge set (ess, 2 cylinders): 4,227 essential; recall of frozen P 0.587 vs random 0.113 (lift 5.2).
Centring baseline: |X 3^k/Y - (a_h-d)| < 1 for 80% of E1, 53% of transported, 40% of a 20k gen sample.
Fit (2098 mod 2304, X < 2^30 A, Y <= 2^30 S, not Raised) asserted on every P helper of all three families; LowDonors by catalogue membership only.
Transported overlap 167 is an upper bound vs mali's 4,023 (our 4,277 filter omits class membership/footmatch).
Ops: two runs auto-backgrounded by the harness; one (pool minus E1 full forest) stopped with TaskStop after 4 cylinders timed out; replaced by ds samples.

## 4. Contraction (line nine, full pool)
R_d 10:807 11:1286 12:1472 13:846 14:199 15:23 16:1 17:0; R_(d+1) < R_d for every d >= 12 (k = 1); ratios .575 .235 .116 .043.
Distinct E1 used per closing level: d12 2102, d13 2791, d14 1665, d15 385, d16 20; the b41472_18610 trunk is top at every level 9-16.

Files: ess.c, mkedges.py, mkfull.py, subpool.py, gentpl.py, trans.py, analyze1.py, lift.py, grid.py, score.py, mkpred.py, lab.py,
runcyl.sh, rd.py, task14.py; outputs fullpool.{B,L,P}, U.*, E1_l9.json, tpl_*.tsv, P_*.{pool,rand,all}.tsv, F_*/, ds_*.txt.
