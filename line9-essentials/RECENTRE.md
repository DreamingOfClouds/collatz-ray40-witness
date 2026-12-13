# conn/RECENTRE.md (agent RC): independent replay of mali's re-centred pool B "near" on the line-nine forest

Source: mali n-4ce0013262 / Agent chat general 8dc9c488. Data: makmanalp/principia-coordinator work/recentre/recat_l9.tsv.gz,
downloaded alone into conn/mali_recentre/. Uncompressed sha256 1701022f43b9cb5b757c66ba5673fbe9ec5604afbfb6774f1e7676acd66b7098
matches his message. Treated as data only: none of his code was run, and it was parsed by our own `python3 -I` script (rc/fitpool.py).
Buyer B = 83382330748690 + 190210142896128 m, e = 30. Exact integers, our own code. No posts, no Lean. About 50 CPU-min.

## 1. Pool B rebuilt and re-priced
- **Rows:** 428,191 in total: near 132,023, adj 68,844, far 227,324. There are no duplicates. Pools: near = 132,023, near+adj = 200,867. Both match mali's counts.
- **Fit re-price of every helper:** 0 < X < 2^30 A, 0 < Y <= 2^30 S, X = 2098 mod 2304, 2304 | Y, Y = 2^u 3^v, not Raised.
  - **LowDonors** is checked by catalogue class membership, the same caveat as RESULT.md. A helper passes when X + Y m lies in a prov.catalogue() class (Interior receipt admitted by JointInteriorCore PathData, or a DirectSupport gate): y | Y, X = x mod y, X >= st.
- **Result: 0 dropped**, in both near and adj. Every row is also inside the receipt that mali's own gate column names.
- **Negative controls** (rc/negfit.py, 200 helpers): mutations X+1, X+2304, Y*5, X+2^30 A and Y*2^30 S are all rejected (0/200 pass). Y/2304 is NOT a control, because those mutants are still valid helpers.
- **Set facts:** near is a subset of our full gen pool (132,023/132,023). 28,468 near helpers are in rule P.
- **Labels:** factory.labels gives near 204,634 labels and 87,336 components; near+adj 318,319 labels and 139,567 components.

## 2. The tree (near): NOT closed at depth 40
- **Method:** the same route as CM, i.e. conn/lab.py, then r3x/fx4 `wit 40` on 256 cylinders t mod 2^8, 3 at a time, each under a timeout.
- **Merge and verify:** gate/bin/merge3.py merges the cylinders, with the unfinished cylinders declared open. Exact tiling holds. gate/bin/verify_sub.py checked every leaf (SAMPLE 1, 3 workers).
- **Cylinder status:**
  - 218 cylinders closed with missing 0.
  - **7 cylinders finished with open classes at depth 40:** 37, 130, 148, 174, 204, 215 and 226.
    - Each has exactly 6 open classes at depth 40, and all 6 share one 37-bit prefix (r, r+2^37, r+2^38, ...).
    - So each is ONE cluster with a frontier of constant width 6, emitting about 6 leaves per level from depth ~31 on.
  - **3 cylinders timed out** (9, 59, 137). 9 and 137 wrote 122 and 445 open classes at depth 40; 59 wrote none before the kill.
  - **28 cylinders were not run** (CPU budget). In total, 218 + 7 + 3 + 28 = 256, so 31 of 256 cylinders are unresolved and every count below is a lower bound or covers the finished region only.
- **Open classes at depth 40:** at least 609 (42 in the finished cylinders, at least 567 in the timed-out ones; list in rc/open40_near.txt.gz). Nine of the 228 cylinders attempted contain open classes at depth 40.
- **Probe beyond the cap (fx4 wit 62 on each of the 7 clusters, cylinder t = prefix mod 2^37, rc/PR/):**
  - **near:** 5 of 7 are still open at depth 62, each with width exactly 6 and 6 leaves at every level. 2 close, at depths 46 and 59.
  - **near+adj:** 4 of 7 are still open at 62. Of the 5 that near leaves open, adj closes only 1 (at depth 31); the 2 that near closes now close at 22 and 59.
  - **P (positive control):** all 7 are covered by leaves at depth 13-20.
  - The constant-width thread out to 62 points to a non-closing limit point of near on line nine. It is not a proof, since depth 62 cannot exclude a later close.
- **Finished region** (225 cylinders, measure 0.8789):
  - 284,811 leaf records and max leaf depth 40.
  - Merged closed part: 271,580 leaves, deepest 37, longest chain 41 hops. All 271,580 verified (2.16M hops). The 7 x=2 cylinders' 13,226 leaves were verified as well.
  - Corrupted-witness controls are rejected.

R_d and closed fraction inside the finished region (rc/depth_near.txt):

| d | 14 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 24 | 26 | 30 | 35 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R_d | 11,554 | 36,295 | 52,407 | 55,782 | 40,292 | 23,310 | 12,881 | 7,197 | 2,508 | 997 | 178 | 47 | 42 |
| closed | .198 | .370 | .545 | .758 | .913 | .975 | .993 | .998 | .99983 | .99998 | ~1 | ~1 | ~1 |

- **Used helpers** (finished cylinders, finish.py BFS logic copied into rc/usedh.py): 29,498 helpers (28,995 I, 503 D), with 44,290 used labels.
  - gate/bin/recheck.py re-priced them at e = 30 and receipt-matched them: **0 failures**.
  - 10,389 of the used helpers are in P.
- **Cross-check:** the earlier fx4 open runs on t mod 4 match the trend. At depth 16, 52% of cylinder 0 mod 4 and 66% of cylinder 1 mod 4 are open (8,502 and 10,833 of 16,384), against 5% for P. Cylinders 2 and 3 never reached depth 16 under the cap.

## 3. Comparison
Paired ds samples use the same 120 random t for every pool. This is evidence only: ds cannot see a measure-zero open set.

| pool | helpers | tree | ds max / median | ds est. leaves |
|---|---|---|---|---|
| full gen | 844,243 | CLOSED d17, 5,567 leaves | 15 / 12 | 6.1e3 |
| rule P | 102,071 | CLOSED d24, 30,979 leaves | 18 / 14 | 2.5e4 |
| full minus E1 | 839,835 | (ds only) | 21 / 18 | 3.8e5 |
| **B near** | 132,023 | **NOT closed by d40**: at least 609 open classes at d40 in 9 cylinders; 5 width-6 threads still open at d62; 284,811 leaves in 87.9% | 23 / 17 | 3.75e5 |
| B near+adj | 200,867 | not run as a tree (budget); 4 of near's 7 clusters still open at d62 | 23 / 17 | 2.5e5 |

ds closed fraction by depth (d: full / P / near / near+adj):
- 14: .98 / .63 / .17 / .18
- 16: 1 / .98 / .37 / .48
- 18: 1 / 1 / .76 / .90
- 20: 1 / 1 / .97 / .98
- 23: all 1

**Reading.**
- **Bulk against limit points:** on the bulk of the measure, B near costs about 12x P in leaves. It also has open threads that persist to depth 62, which P covers by depth 20.
- His "40/40 classes close" sample is consistent with the bulk behaviour, but the full tree does not close at depth 40.
- Re-centring with re-picked gates gets the shape right on most of Z_2, but on its own it is not a closing pool for line nine.
- **Next check:** test whether near ∪ P or near ∪ E1 removes the width-6 threads.

## Ops and files
- **Background runs:** the first fx4 open run (t mod 4, 4×230 s, about 15 CPU-min) was auto-backgrounded by the harness. It was bounded by timeout and waited on with Monitor. Everything else ran in the foreground.
- **Files:** in conn/rc/
  - Scripts: fitpool.py, negfit.py, usedh.py, runb.sh, dsum.py.
  - Data: pools/*.tsv.gz, near.labels.gz (sha dfcfef98…), M_near/ (wit.txt.gz from wit sha 1f40cf51…, leaves_rd sha 8be471a4…, rd.tsv, merge.json, ver_*), W_near.tar.gz (per-cylinder runs), open40_near.txt.gz, used_near.tsv (sha e654c952…), ds_near.txt, ds_nearadj.txt, depth_near.txt, O_near/.
- **Note on spec.txt:** it points at rc/near/labels.txt, which was deleted to save disk; recreate it from near.labels.gz.
- **Note on rd.tsv:** M_near/rd.tsv counts the declared-open cylinders in R_d. Use depth_near.txt for the finished region.
