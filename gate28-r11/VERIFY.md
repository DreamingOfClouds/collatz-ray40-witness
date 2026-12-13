# targets/VS.md (verifier VS, 13 Dec): independent check of SC's two claims (targets/SC.md)

Everything here was recomputed with exact integers by new code in `vs/`, which shares no code with `sc/`, `dc4/snap.py`, `kh/kinds.py`, `factory`, `gate/bin/verify_sub.py` or `lr/tile.py`. Nothing is Lean-checked. No posts, no Lean, no collatz_status, no part actions.
- **Scripts:**
  - `vs/lab.py`: labels and components from the helper TSVs;
  - `vs/thread.py`: forest stepper, Thm S snapshot, root pass and controls;
  - `vs/mkfx.py`: fx4 label files;
  - `vs/vchain.py`: witness-chain check, tiling and used helpers;
  - `vs/price.py`: Eligible check written from the Lean text;
  - `vs/pkg.py`: package helpers.
- **Work files:** `vs/w/`.
- **External tools run:**
  - `r3x/fx4`, only to produce forests and witnesses, which our checker then verifies;
  - `ghrepo/bprime-all/bprime_all.py`, to regenerate the pool;
  - `gate/bin/verify_sub.py` and `nc/thr`, as extra cross-checks only.
- **Ops:** about 12 CPU-min, at most 3 processes, in the foreground.
  - Every heavy run (label builds, stepping, snapshots, fx4, vchain, price, bprime_all, thr) was under `nice -n 15` with an inner `timeout` ≤ 170 s. The tool-level timeout was 175 s.
  - **Not niced:** a few seconds each of small `python3 -c` and heredoc comparisons (including the U11 ⊂ U11P set load and B(z*) values), the mutation control's file edit, and the awk / sort / cmp / gzip packaging steps.

## Verdicts
| claim | verdict |
|---|---|
| **A.** NEVER certificate on gate28 r11, z ≡ 9 mod 16, under B'_all (and B'_all⁺) | **CONFIRMED** on every thread checked: 3 of the 8 B'_all threads (seed 1 k=251, seed 1 k=255, seed 6) and 1 of the 4 B'_all⁺ threads. The other 5 + 3 were not rerun. |
| **B.** B'_all ∪ P closes all of gate28 r11: 4,322 leaves, depth 45 | **CONFIRMED.** Every chain verified, the tiling is exact, and every used helper passes the price check (0 failures). |
| **B (sub).** B'_all + 4 P helpers (B4) closes the hard cylinders z ≡ 5, 9, 13 mod 16 | **CONFIRMED.** Beyond the claim, B4 closes **all 16 cylinders**: 17,364 leaves, depth 58, everything verified. "Minimal" is **not shown**: B1 timing out on z ≡ 13 is not a proof that 1 helper is too few. |

## Claim A: the H = −1 NEVER certificates
**Pool identity.**
- A fresh `bprime_all.py` run at (A, S) = (56886308039073106, 2^26·3^19) gives 399,946 helpers, identical to `nc/w/U11.tsv`.
- Our labels from that TSV give 447,340 labels in 101,482 components. Roots: T(A,S) = 12163167351871915 + 3^34·t and T(9A−1, 9S) = 985216555501624970 + 3^38·t. Root component sizes are 79 and 7.
- Same label set and same partition as `U11.lab` (sha 235eb710…).
- B'_all⁺: our build from `nc/w/U11P.tsv` (811,569 helpers, ⊇ U11.tsv) gives 916,314 labels in 214,611 components, the same set and partition as `U11P.lab`. The TSV itself was **not** regenerated from `dc/variant.py`.

**Method.** Two independent legs per thread, both pure Python:
1. **Node leg.** Our own fx4 stepper takes all labels along the prefix bits, with union-find on equal (x, k), and refuses the run if the roots join. At the node it takes the root-1-class form of slope 3^{k_H}, solves x_H + 3^{k_H}·t* = −1, and forms z* = P + 2^D·t*. It then runs the DC4 Thm S snapshot on the node forms evaluated at t*: iterate T on N/Q, identify equal (N, K), and stop when T is injective on the finite forward closure, i.e. every value is periodic.
2. **Root leg.** Every depth-0 label is evaluated at z* directly and the snapshot runs from the root. This leg does no renormalization and uses no child label file.
   - It shows the pinned form at −1 through its K. A form on −1 gains +1 per step, and the root-leg hi point at −1 has K = k_H + (snapshot step − D):
     - seed 1: 251 + (576 − 350) = 477;
     - seed 6: 224 + (512 − 295) = 441;
     - B'_all⁺: 231 + (576 − 310) = 497.

Both legs then run 512 more steps after the snapshot, and the roots stay apart (redundant under Thm S).

| thread (pool) | node: forms (lo / hi / other) | z* | H at the node | node leg | root leg | controls (H pinned to c instead of −1) |
|---|---|---|---|---|---|---|
| seed 1, D = 350, k_H = 251 (B'_all) | 425 (422 / 3 / 0); hi slopes 3^251, 3^252, 3^255 (= SC) | **equals the cert**: 396-bit N / 3^250; z* = −0.729329905; B(z*) = −351.11 | x_H **equals the cert**; value exactly −1, K = 251, in the root-1 class | **NEVER** at step 256: 168 (value, K) points, hi class {(−1, 507), (1, 387)}, 0 shared with lo | **NEVER** at step 576, 168 points, hi {(−1, 477), (1, 372)} | k=252 form at −1: CLOSE 1. c = −5, 1, 2, −17, −7, −10, 0: CLOSE 4, 3, 1, 6, 3, 1, 1 (SC's 4, 3, 1, 6 reproduced) |
| seed 1, k_H = 255 (B'_all) | same node | 399-bit N / 3^252, B(z*) = −768.06 | – | **NEVER** at step 192, hi {(−1, 441), (−1, 447)} | – | – |
| seed 6, D = 295, k_H = 224 (B'_all) | 1,508 (1,502 / 3 / 3 singletons) | **equals the cert**: 333-bit N / 3^210; B(z*) = −16.97 | **equals the cert** | **NEVER** at step 192, 374 points, hi {(−61, 345), (−5, 350), (−1, 416)} | **NEVER** at step 512, 374 points | c = −5, −7, −10, 1, 2, −17, 0: all CLOSE (4, 3, 2, 3, 2, 6, 2) |
| bp300_3000, D = 310, k_H = 231 (B'_all⁺) | 2,102 (2,097 / **1** / 4) | 363-bit N / 3^229; B(z*) = −14.06 (the cert file has no x_H; we derived it) | value −1, root-1 class | **NEVER** at step 256: 389 points, hi = the single point (−1, 487) | **NEVER** at step 576 | c = −5, 1, 2, −17: CLOSE 4, 3, 2, 6 |

**Checks on every z*:**
- z* ≡ P mod 2^D (2-adic), and z* ≡ 9 mod 16.
- The reduced denominator is 3^e with e ≥ 210, and 3 ∤ N, so z* **is not an integer**.
- z* < 0. This agrees with mali's L1 / NC's statement 2.

**C leg (limited).**
- `nc/evtq` was ruled out by reading its source, not by running it: it stores values as 128-bit integers (`__int128`), and these forms have 350–400 bits.
- In its place, `nc/thr dfs 390` on the first 390 bits of seed 6's z* reports the node OPEN at 390 under U11.lab. That is 95 levels past the 295 node.
- That shows agreement on a finite prefix only. It is not a NEVER proof.

**Scope.**
- Of SC's table, the 8 / 4 counts are confirmed only for the 3 + 1 threads above.
- The certificate rules out a fixed B'_all pool, and likewise a fixed B'_all⁺ pool, under fx4 semantics. It does not rule out adaptive pools (SC says the same).
- The proof uses Thm S (DC4 §1.1). We re-derived its argument: T is injective on periodic points, and equal values keep a constant K-difference. We accept it.

## Claim B: the B'_all ∪ P forest on all of gate28 r11
**Pool.**
- `nc/w/U11.tsv` ∪ `sc/w/BP.tsv` gives 591,917 helpers.
- Our labels (784,632 labels, 277,356 components; root classes of 223 and 8 labels) have the same set and partition as `sc/w/BP.lab`.

**Forest.**
- `sc/fxc.sh` wrote witnesses only for z ≡ 5, 9, 13. So we re-ran `fx4 wit 62` on **all 16 cylinders** with **our** label file (rc 0, missing 0 everywhere).
- The leaf sets are identical to SC's `l_BP_*` in all 16 cylinders.

**Checks.**
- **(i) Chains.** `vs/vchain.py` checked all **4,322** leaves and 12,644 links, with **0 failures**.
  - Each link was stepped exactly: both labels coincide after t ≤ depth steps along the leaf bits, the components are those of our own union-find, and the chain runs comp 1 → … → comp 0.
  - Negative control: one mutated hop gives failures = 1.
  - `gate/bin/verify_sub.py` (run as a cross-check only) also verifies 4,322 leaves and 12,644 hops.
- **(ii) Tiling.**
  - The leaves are prefix-free with Σ2^−depth = 1 exactly, so they form an **exact partition** of Z_2, and hence of every z ≥ 0.
  - Max depth is **45**.
  - Leaves per z mod 16 (0…15): 18, 25, 42, 8, 423, 377, 3, 139, 53, 242, 22, 69, 86, 2,781, 14, 20, matching SC's list.
- **(iii) Price.** `vs/price.py` implements the hypotheses of the Lean theorems `NativeProfileFlow.called` / `interior` plus `ordinary`. The source is `hosrc/all/NativeProfileFlow.lean`, read as text:
  - Eligible b c := Floor LowDonors c ∧ c%2304=2098 ∧ ¬Raised c ∧ c<2^30·b.
  - `Row314FootCallerCheap.Called` (Row314FootCallerCheapCatalog.lean:210) := ∃ Paired f gs, g∈gs, t, Foot(value f t) ∧ b = value g t.
  - Catalogue data come from the ledger copy `ruleR/src/…/Ledger`: 199 Paired cheap books, 787 CompanionBooks (10,542 Foot gates), 71 PathData books and 13 Direct gates.
  - We also decide Eligible's own clauses directly for every z: the residues of a + s·z mod 9437184, and a < 2^30·A with s ≤ 2^30·S.
  - **Used helpers, whole family:** 749, extracted with our own BFS over our helper graph. SC's 653 cover the 3 hard cylinders only.
    - **749 / 749 pass**: 188 P, 530 I, 28 P+I, 3 R. Minimum headroom 0.020 bits.
    - Each P helper gets an explicit witness (cheap book:gate, companion book:gate, u, p).
  - **SC's own `used_BP.tsv`:** 653 / 653 pass (161 P, 463 I, 28 P+I, 1 R).
  - **The 3 R (Direct) helpers** also satisfy `ordinary`. `sc/used.py` had exempted R from that check, so we checked it.
    - The caveat still stands: NativeProfileFlow has no `direct` adapter theorem. Eligible holds by definition, because DirectSupport.Donors is a LowDonors disjunct.
  - **Negative controls on the lever helper:** X+1 fails both ordinary and the catalogue; X+2,304 passes ordinary but has no catalogue witness.

**4-helper augmentation (B4 = U11.tsv ∪ `sc/w/x4.tsv`).**
- **Labels.** Ours equal `sc/w/B4.lab` as a partition: 447,344 labels, root classes 79 / 8.
- **Price.** All 4 helpers are P with witnesses, 0 failures, headroom ≥ 1.36 bits:
  - ρ1-attach X = 19066348773116362017902386: book729_114:0 / b81_73:0;
  - book729_220:0 / b81_64:0, twice;
  - book729_76:0 / b729_188:0.
- **Hard cylinders 5 / 9 / 13.** fx4 closes them with **1,148 / 911 / 10,821** leaves, identical to SC's leaf sets.
  - Our chain check: 12,880 leaves, 0 failures, Kraft 3/16 (exactly those cylinders).
  - 1,332 used helpers, all priced; all 4 P helpers are used.
- **Not claimed by SC: all of r11.** B4 also closes z ≡ 4 mod 16 (3,166 leaves) and the other 12 cylinders.
  - The whole family has **17,364 leaves at max depth 58**: an exact partition with 0 chain failures.
  - 1,558 used helpers, 0 price failures (1,475 I, 67 P+I, 12 R, 4 P).
  - So 4 helpers turn B'_all into a closing rule on all of r11. The forest is larger than jackrichardson's 6,267, though.

## Package: `lr/SC/r11P/` (r512 format, gzip -n, no personal paths; we grepped for /Users, /private and the username)
| file | content | sha256 |
|---|---|---|
| helpers.tsv.gz | 749 helpers: 558 I, 188 P, 3 R (I chosen where both I and P apply). Columns `i j d tag arg1 arg2 a s`. For P: arg1 = cheap book:gate i, arg2 = CompanionBook:gate j, the hypotheses of `NativeProfileFlow.called` | 98c941b9… |
| labels.txt.gz | 1,039 labels, 290 components, rebuilt from the 749 helpers only (`vs/mkfx.py`) | 37d8355b… |
| leaves.txt.gz | 4,322 leaves `res depth bits` | 52a34c18… |
| witness.txt.gz | whole-family fx4 run on the pruned labels: 4,322 leaves, missing 0 | 9a7c1e94… |

**Checks on the package:**
- The pruned-label fx4 run reproduces the **identical** leaf set.
- From the gunzipped files: 0 chain failures, exact partition, 749 / 749 priced.
- The packaged helpers alone connect every chain: our BFS needs 729 of the 749. The other 20 are surplus but priced.

## Discrepancies and caveats
- **SC §1 vs NB.** SC says these spines refute NB's "no cycle limit" on z ≡ 9. That is consistent with what we see: the limits are 3-adic rationals of height ≥ 2^333. No conflict with our numbers.
- **"B'_all⁺" provenance.** U11P.tsv was taken from NC, not regenerated. Only the size and the superset relation were checked.
- **P-pool provenance.** `sc/w/BP.tsv` (191,971 gen2 P helpers) was taken as given and not regenerated with gen2. Only the 749 used helpers were priced (all pass).
  - So Claim B is confirmed for the concrete pool U11.tsv ∪ BP.tsv, whose used part is fully priced. It is not confirmed for the gen2 rule as a generator.
  - Soundness needs only the used helpers to be Eligible.
- **Lean landing.** P helpers need the `called` adapter and R helpers need a Direct adapter, so the forest is not yet in the form `pack.py` (I/R only) packages.
