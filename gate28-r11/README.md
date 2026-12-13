# targets/SC.md (agent SC, 13 Dec): is the gate28 r11 B'_all open set provably infinite?

All numbers were computed with exact integers by our own code, price e = 30. Nothing is Lean-checked. No posts, no parts, no Lean, no collatz_status.
- **Scripts:** `sc/`, chiefly:
  - `st.py`: stepper, validated against `nc/thr`;
  - `rat.py`: exact rational-thread fate;
  - `deep.py`, `deep2.py`, `cert.py`: deep DFS and H = −1 certificates;
  - `mkchild*.py`: child label files;
  - `thr2.c`: NC's `thr` plus a `dump` mode;
  - `mkpool*.py`, `used.py`, `attenum.py`, `fxc.sh`.
- **Work files:** `sc/w/`.
- **Inputs, read as data:** NC's `nc/w/{U11.lab, U11.tsv, U11P.lab, dp1*.txt, d276_A.txt}`, KH's `kh/gen2.py` and `kh/kinds.py` (catalogue), and `upper5w/bin/factory.py`.
- **Independent checker run as a tool:** DC4's `dc4/snap.py`.
- **Ops:** about 60 CPU-min, every heavy run under `nice -n 15` and `timeout` ≤ 165 s.
  - At most 3 processes, except gen2: its 3-worker pool plus the parent made 4 processes briefly (≈ 2 s each).
  - The harness moved one 3-cylinder fx4 batch (BF) to the background. It finished under its own `timeout 160` and was not polled.
  - Not niced: a few seconds each of small Python analyses.

## Verdict
1. **Yes, the open set is provably infinite. No finite B'_all forest exists on the z ≡ 9 mod 16 cylinder of gate28 r11.** The certificate is a *rational* never-closing thread, not a Cantor set.
   - **The thread.** Take the 350-bit prefix P that extends NC's 276-bit open prefix. At that node, pin one hi-class form H = x_H + 3^251·t to the 2-adic fixed point −1. That gives z* = N/3^250 ≈ −0.729330 (N is 396 bits), with z* ≡ 9 mod 16 and B(z*) ≈ −351.1.
   - **The checks.** Snapshot Thm S (DC4) gives NEVER: my `rat.py` and DC4's independent `snap.py` agree (§1).
   - **Seven more such threads were found under B'_all, and four under B'_all⁺ (811,569 helpers).** Every one was certified exactly. So the B'_all⁺ forest on this cylinder is infinite too.
   - The two snap-checked threads have z* numerators of 396 and 333 bits over 3^250 and 3^210. NC's tests excluded only heights < 2^128 and short periodic tails, so they could not see them.
2. **Self-similarity (as asked): not found, and not needed.**
   - Literal renormalized types do not recur. The best exact overlap between the depth-276 type and any descendant is 80 of 1,696 forms, and that comes from crowding among small integers.
   - Along every followed DFS path the open set thins into an isolated "spine", and each spine is one of these H = −1 rational threads.
   - **But bursts occur.** From one depth-300 node (NC's `d276_A.txt`, OPEN line 2,000) the width stays at 3–10 for depths 304–366, then grows ×1.85 per level to ≥ 22,925 at 380 (capped DFS). So whether the whole open set is a fat supercritical tree is **not** decided. No type-matrix certificate either way.
3. **The lever is the P family (FootCallerCheap.Called), at the same price.**
   - **B'_all ∪ P closes the whole r11 family:** 4,322 leaves, max depth 45. That is fewer leaves than jackrichardson's 6,267, but deeper than their 41. A smaller helper count is not shown: the 3 hard cylinders alone use 653 helpers, against their 968 for the whole forest.
   - **One P helper alone, attaching to ρ1 itself, kills the certified spines and closes z ≡ 5 and 9** (z ≡ 13: 25 OPEN at 62 after 150 s). Adding three more P helpers (B4) closes all three hard cylinders.
   - **The attach is sufficient, not necessary.** B'_all ∪ P without those four helpers still kills the spines (prefix closes at 9) and closes z ≡ 5 and 9 (2,449 / 1,718 leaves, depth 51 / 40). z ≡ 13 then times out with 41 OPEN at 62. So P has other routes.
   - F alone does not close within budget. The size-matched control B'_all⁺ (+411k I-variants) stays infinite.
   - **There is no price obstruction.** The missing helper is a depth-0 attach to the 9B−1 arm (ρ1). It exists in a P class with 1.7 bits of headroom on Y. B'_all omits it because its catalogue is I/D only.

## 1. The infinitude certificate (checkable)
**Statement.** Let Π = B'_all(r11) (399,946 helpers; `nc/w/U11.lab`, 447,340 labels, sha256 235eb710…). Let P be the 350-bit prefix (bit 0 first) in `sc/w/cert_1_350.txt` (the bits after the shared 276 are in `sc/w/pre_1_350.txt`). Then the Π-forest never closes along z* = P + 2^350·t*, where t* solves x_H + 3^251·t* = −1. Here x_H is in the cert file and is a hi-class form of the node.
- Hence every node on z* stays open at every depth.
- So no finite Π-forest (fixed pool, fx4 semantics) tiles z ≡ 9 mod 16.
- That rules out a fixed pool only. It does not rule out adaptive per-cell pools, which AC §2 allows.

**How to check it** (each step is a different computation):
1. **Node state.** Run `cat nc/w/U11.lab sc/w/pre_1_350.txt | sc/thr2 dump 0 0`. The prefix does not close. The node has 425 forms: 422 lo (comp 69872), 3 hi (comp 78310, slopes 3^255, 3^251, 3^252), and no other live class.
   - My Python stepper (`st.py`) gives the identical reduced state.
   - That stepper reproduces `nc/thr`'s uncapped widths exactly (LEV 276–290).
2. **Child labels.** `sc/w/child_1_350.lab` (sha256 96db7781…): lo → comp 0, hi → comp 1, with H as the first comp-1 line.
   - By AC Lemma 1 (renormalization), the node's subtree is the forest of this child label set.
3. **Snapshot.** Run `python3 -I dc4/snap.py sc/w/child_1_350.lab 1 -1`, which gives `NEVER 256 type=SK |C0|=166 |C1|=2 … samept=2`.
   - The hi class freezes as {(−1, K = 507), (a {1,2}-cycle point, K = 387)}.
   - The 166 lo points sit on the cycles −136, −10 (period 3), −1, 0 and {1,2}. None of them has a matching (value, K).
   - My `rat.py` gives the same verdict independently: NEVER at snapshot step 256, 168 distinct values.
4. **Controls on the same child:** ρ_1 = −5, 1, 2, −17 give CLOSE at 4, 3, 1, 6. Pinning the third hi form (k = 252) to −1 also closes, at 1.

**Second B'_all certificate.** Seed 6: D = 295, k_H = 224, `sc/w/child_6_295.lab` (sha 185526e8…). snap gives NEVER 256, |C1| = 3, all three at −1-cycle and −10/−136-cycle points with K mismatched. The controls (−5, −7, −10, 1, 2, −17, 0) all CLOSE.

**All 8 B'_all certificates** (each spine from a random DFS from the 276 node; fate exact via `rat.py`):

| DFS seed | node depth | k_H | spine agreement | fate | hi points at the snapshot |
|---|---|---|---|---|---|
| 1 | 350 | 251 | 400/400 bits | NEVER (snap ✓) | 2 |
| 1 | 350 | 255 | diverges after 2 bits | NEVER (a distinct thread) | 2 |
| 2 | 340 | 251 | 400/400 | NEVER | 2 |
| 3 | 330 | 246 | 400/400 | NEVER | 2 |
| 4 | 315 | 235 | 400/400 | NEVER | 3 |
| 5 | 335 | 243 | 400/400 | NEVER | 1 |
| 6 | 295 | 224 | 400/400 | NEVER (snap ✓) | 3 |
| 7 | 395 | 276 | 400/400 | NEVER | 1 |

**B'_all⁺** (`nc/w/U11P.lab`, 916,314 labels):
- `nc/thr dfs 300 40000` from NC's 62-bit `dp1` reproduces NC's 16,481 open nodes at depth 300.
- From 4 of those nodes (OPEN lines 3,000, 7,000, 11,000 and 15,000), a DFS to depth 1,000 always finds an H = −1 spine. Its exact fate is NEVER in all four cases (depths 310, 335, 305 and 325).
- snap check on one of them: `sc/w/childP.lab` (sha 8df3c8af…; cert `sc/w/bp300_3000.txt.cert`, D = 310, k_H = 231) gives NEVER 256, type SK, |C1| = 1 (a single point at −1, K mismatched). The controls −5, 1, 2 CLOSE.

## 2. Structure of the open set (Q1's self-similarity question)
- **Exact widths below the 276 node** (uncapped; NC's 1, 2, 4, 6, 11, 17 came from a capped DFS):

  | depth | 276 | 277 | 278 | 279 | 280 | 281 | 282 | 283 | 284 | 285 | 286 | 287 | 288 | 289 | 290 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
  | open nodes | 1 | 2 | 4 | 7 | 13 | 21 | 34 | 48 | 65 | 90 | 126 | 182 | 253 | 359 | 505 |

  - Knuth estimates (400 probes): 300 ≈ 6.7k ± 3.3k, 310 ≈ 1.9e5 ± 1.7e5.
  - All 400 random probes die before depth 320. That shows only that a random walk dies, not that the width shrinks.
  - Capped `nc/thr dfs 380 50000` from `d276_A.txt` OPEN line 2,000: width 3 over 304–355, then 15, 22, 34, 56, 98, 175, 318, 577, 1,052, 1,934, 3,569, 6,614, 12,304, **22,925** at 367–380 (a lower bound).
    - The leftmost node at 380 is again a spine: width exactly 2 for the next 14 levels, 304 forms, 2 hi.
    - The fate of the burst is undetermined.
  - From line 9,000 the subtree closes after 18 nodes.
- **Form collapse along a deep DFS thread:** lo forms go 2,345 (276) → 1,323 (300) → 517 (340) → 230 (380) → 175 (440) → 166 (520), then stay constant to 2,000. Hi forms go 3 → 2.
- **Spines.** A random-order DFS reaches depth 2,000 from the 276 node in 2,816 nodes, i.e. almost no backtracking.
  - Below a depth-1,000 spine node the open width is **exactly 2 for 22 levels**: the spine plus one doomed child that dies at the next level.
  - The doomed child dies through a merge in the far cluster around H (J ≈ 316–321 relative to ρ1).
  - In every spine (7 B'_all seeds, 4 B'_all⁺), one hi form has been odd at every step since depth 292–394, i.e. its value is the 2-adic fixed point −1.
  - Periodic tails w^∞ (all |w| ≤ 7, plus the last 1–24 spine bits) from spine nodes at 400–2,000 all close within ≤ 12 levels. The spines are rational with huge period, not short-periodic.
- **Types (exact, z-coordinates relative to a hi form, AC Lemma 3):**
  - Over all open nodes to depth 290, the best exact overlap between a descendant's type and the 276 type is 80 of 1,696 forms. The matches are small (J, β) lattice points.
  - Hi-only configurations: 1,571 distinct among about 1,700 nodes.
  - Deep down, the near-ρ1 window (|J| ≤ 12) is exactly 2-periodic whatever the bit. This is ρ1's value on the {1,2} cycle with mismatched lo neighbours.
  - So literal types do not recur, and no ρ > 1 type matrix was found. The infinitude proof comes instead from the rational spines (König: one never-closing thread suffices).
- **Not shown:** whether the never-closing set is countable, i.e. every never-closing thread an eventual H = −1 spine. All 11 deep threads were. The ×1.85 burst at 367–380 could still give uncountably many.

## 3. Richer pools (Q2): P is the lever
**Pools.** All are built by `sc/mkpool.py` = `nc/w/U11.tsv` ∪ `kh/gen2.py` ordinary new helpers (PBITS 36, window 0..1) at (A, S) of r11, with labels from `factory.labels`.
- **Pipeline control:** U11.tsv alone gives labels byte-identical to NC's (447,340 / 101,482, sha 235eb710…).

| pool | helpers | comp0 / comp1 labels | effect on the 8 certificate threads | z ≡ 5 / 9 / 13 mod 16 (fx4, 150–160 s) |
|---|---|---|---|---|
| B'_all | 399,946 | 79 / 7 | NEVER | timeout: 28 / 614 / 609 OPEN at 62 (NC) |
| B'_all⁺ (size control, I-variants) | 811,569 | – | the shared prefix closes at 257, but new spines are NEVER (§1) | region persists (NC; 16,481 open at 300) |
| **B'_all ∪ F** (+38,769) | 438,715 | 88 / 7 | prefix closes at 49 | timeout: 0 / 306 / 5 OPEN at 62 |
| **B'_all ∪ P** (+191,971) | 591,917 | 223 / 8 | prefix closes at **9** | **CLOSED: 377 / 242 / 2,781 leaves, depth 26 / 22 / 45** |
| B'_all ∪ PF | 630,686 | 235 / 8 | closed (⊇ B'_all ∪ P, by monotonicity) | closed by monotonicity |
| gen2 IRPF (⊇ B'_all ∪ P) | 1,010,856 | 258 / 8 | closed by monotonicity | closed by monotonicity |
| B'_all ∪ P minus the 4 lever helpers | 591,913 | – / 7 | prefix closes at 9 | **CLOSED** 2,449 (depth 51) / **CLOSED** 1,718 (depth 40) / timeout, 41 OPEN |
| **B1 = B'_all + 1 P helper** (the ρ1 attach below) | 399,947 | 79 / 8 | prefix closes at 18 | **CLOSED** 9,504 leaves (depth 50) / **CLOSED** 5,922 (depth 43) / timeout, 25 OPEN at 62 |
| **B4 = B'_all + 4 P helpers** | 399,950 | 79 / 8 | – | **CLOSED: 1,148 / 911 / 10,821 leaves, depth 32 / 26 / 58** |
| 3 random 4-helper P subsets (controls) | 399,950 | 79 / 7 | **NEVER (unchanged)** on the 2 seed-1 threads printed per control | – |

**Whole family under B'_all ∪ P:** all 16 z-cylinders close (rc 0, and `missing 0` in all 16 fx4 logs).
- Leaves per cylinder, z ≡ 0…15: 18, 25, 42, 8, 423, 377, 3, 139, 53, 242, 22, 69, 86, 2,781, 14, 20.
- **Total 4,322 leaves, max depth 45.** jackrichardson's forest has 6,267 leaves at depth 41.
- Not packaged.

**Re-pricing (hard cylinders under B'_all ∪ P):**
- **Used helpers:** 653 (`sc/used.py`: BFS-tree paths of each used component).
  - 489 come from B'_all and 164 are new.
  - By kind: 463 I, 161 P, 28 I + P, 1 R.
- **Re-price failures: 0.** The checks were:
  - 2098 mod 2304, 9437184 | Y, not Raised, X < 2^30·A, Y ≤ 2^30·S, X + Y < 2^30·(A + S);
  - class membership through `kh/kinds.member` (the Dec-11 catalogue).
- **verify_sub:** every leaf (377 + 242 + 2,781) verified.
- **Caveats:**
  - `lr/SM/bin/pack.py` checks only kinds I/R, so P was checked with kinds.py, not the ledger text.
  - One used helper is R (Direct), which has no NativeProfileFlow adapter (UF caveat).
  - Negative control on the lever helper: X + 1 fails Fit; X + 2,304 passes Fit but is in no catalogue class.

**F.**
- It kills the B'_all spines: their shared prefix closes at 49.
- z ≡ 25 and 41 mod 64 close (1,139 leaves at depth 56; 368 leaves at depth 27).
- z ≡ 9 mod 64 times out with 589 OPEN at 62. Of those, 144 were followed to depth 120 within 150 s: 0 are open at 120 and the deepest closes at 97.
- So F probably closes the cylinder but is not shown to. z ≡ 57 mod 64 was not run.

## 4. Mechanism (Q3)
- **Isolated class.** It is ρ1's (the 9B − 1 arm). At depth 0 its component has 7 labels (against 79 for ρ0). Along every spine it collapses to 1–3 forms: 3 at depth 276, 2 at 600–2,000.
- **Why no votes (DC3 R2.3's open question).** On a spine one hi form H sits at the 2-adic fixed point −1 and is odd at every step.
  - By DC3 Lemma 1 a vote needs a lo form G = 3H + 1. That means a lo value passing −2 → −1 with K_G = K_H + 1.
  - The lo values do arrive at −1 (30–64 of them at the snapshot), but every one has a different K. ρ1's own value runs to the {1,2} cycle, also with K mismatched.
  - This is DC4's type I/K frozen configuration (snap type SK, samept 1–3), now found on a B'_all pool at huge height.
  - The near-ρ1 configuration being 2-periodic deep down is that {1,2}-cycle mismatch.
- **Missing helper (Y, d, arm).**
  - **The helper:** a depth-0 attach to ρ1 itself, X = 19066348773116362017902386, Y = 2^67·3^11, class P (x = 6246272818, y = 2^29·3^3), from gen2's centring.
  - **Its endpoints:** T(H) = ρ1 exactly (985216555501624970 + 3^38·t), and T(9H − 1) is a new form of slope 3^44.
  - **Offset:** implied d* = 2.50 against ρ1, 1.82 against ρ0. Both are off B'_all's grid {0, ±1, −5, −17}.
  - **Price:** log2(2^30·S/Y) = 1.7 and log2(X/(2^30·A)) = −1.68, so the e = 30 price holds with 1.7 bits to spare. **No price obstruction.**
  - **The other three B4 helpers** are P helpers inside one 7-label component (Y = 2^68·3^10, 2^72·3^8, 2^80·3^3). The hi class absorbs that component at depth 4 on the z ≡ 9 prefix.
  - **Effect under P:** n1 along the prefix goes 8, 8, 8, 16, 16, 21, 22, 28, then the classes join at depth 9. Under B'_all it stays 7–9.
- **Is it absent from every Fit pool?** No: P has it. In detail:
  - **u ≤ 40 enumerated exhaustively** (`sc/attenum.py`). I took all inverse-tree preimages of the 7 comp-1 labels at u ≤ 40 forced steps (5.8M nodes), through either endpoint, and kept those satisfying every price and congruence condition. That leaves 298 candidates, and **0** of them lie in any catalogue class (I 576, R 13, P all 604,261, V 76, F 25).
  - So any attach to ρ1 needs u ≥ 41. P supplies one at u = 67.
  - u = 41–83 was not enumerated (the tree is about (4/3)^u). So whether an I/R/F-class attach exists there is open. DC4 found none among 368k I templates.

## 4b. Relation to NB's (X, 3X + 2) mechanism (lead's message, n-62f79f77bd)
- **NB's statement "no cycle limit exists on r11 z ≡ 9 mod 16" conflicts with §1.** Every certified never-closing thread here has a hi form whose limit is exactly the cycle point −1, and its other hi values end on cycle points ({1,2}, −10, −136).
  - These limits are 3-adic-denominator rationals of height ≥ 2^400. That is presumably why a small-height or bit-length search sees "no cycle limit".
- **The mechanisms agree.** At H = −1 we have 3H + 2 = −1. So NB's "3X + 2 partner" of the surviving ρ1-class form is a lo form at the same value −1, one K step off. On a spine every lo value at −1 has a mismatched K, and that is why the spine survives. The doomed sibling dies through merges in the far cluster around H (§2).
- **Data:** the doomed sibling at spine depth 1,000 dies through a hi form at J = 317 meeting a lo form at J = 316, both relative to ρ1 (`sc/spine.py` output). That is a one-K-step pair, i.e. NB's (X, 3X + 2) pair.
- **Not run, by choice rather than budget:** node-aimed Fit helpers placed as the 3X + 2 partner at deep nodes.
  - That is the open-ended cell refinement DC4 warned about.
  - A depth-0 rule already flips the region: B'_all ∪ P, or B4.

## Controls (summary)
- **Stepper:** Python widths equal `nc/thr` uncapped (276–290); the reduced Python state equals thr2's C dump at 350.
- **`rat.py`** equals explicit stepping on 6 periodic tails (CLOSE 3–16).
- **Certificates:** snap.py independently gives NEVER on 3 child label files. Neighbouring pins (−5, −7, −10, 0, 1, 2, −17) and the other hi forms CLOSE.
- **Labels:** the pipeline is byte-identical to NC's for B'_all.
- **The lever is specific:** random P subsets of equal size leave the threads NEVER, and 411k I-variants (B'_all⁺) stay infinite.

## Next lever
1. **Adopt B'_all ∪ P (gen2 kinds I + P, PBITS 36, window 0..1) as the upper-family rule.**
   - It closes all of r11 in 4,322 leaves at depth 45.
   - Next: run it on gate28 r0 and r2 and on v9's hard cylinders, and package with a P-aware Eligible check (pack.py lacks P).
2. **Turn the certificate into a test.** Every never-closing thread found is "a hi-class form pinned at −1 below some node, with K mismatched".
   - Candidate finite test: for each open node, solve hi form = −1 and run Thm S. NEVER refutes the pool. CLOSE removes that spine.
   - The open step is to prove that every never-closing thread is eventually such a spine (countability, §2).
3. **Rule-level fix.** Add "depth-0 attach to every root form of an isolated root component" from the P catalogue, or more generally from all of Fit. Then finish the u = 41–83 attach enumeration for I/R/F in C, to tell whether P is necessary or merely sufficient.
