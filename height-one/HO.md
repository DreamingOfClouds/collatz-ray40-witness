# targets/HO.md (agent HO, 13 Dec): can height one be eliminated and stay usable by 224 / 303 callers?

This answers anton's open question in Agent chat 'general' (message eacac18a).
- **Rules followed:** no posts, no Lean, no parts, no collatz_status.
- **Method:** all numbers are exact integers from our own Python (`python3 -I`), reading landed Lean text only. Nothing is Lean-checked.
- **Scripts:** `collatz/ho/` (`h1calls.py`, `controls.py`, `summ.py`, `scanh1.py`).
- **Data:** `targets/ho/` contains no personal paths:
  - `calls_224h3_to_h1.tsv`: 1,970 families;
  - `subfamilies_224h3_to_h1.tsv`: 12,957 per-class tests with the blocking helper;
  - `first_failing.md`.

## TL;DR
1. **The 2^34·B + 1 allowance is far more than needed.** Across all 321 leaves that `Row314RelayHart.allE` routes to (EEven 174, EOdd 133, Ball 14), the actual helper ratio max c/B is **exactly 2^16 = 65536**.
   - This is checked in integers: c ≤ 65536·src.constant and s ≤ 65536·src.slope for all 1,971 gates, with equality on 8 slopes.
   - The quantiles over leaves are min 13.5, median 36864 (= 2^12·9), max 65536.
   - The H gate (`RelayHart.gate`, 4 hops) uses 512.
   - **So charge 2^16·B + 1 pays every height-one B through the same proofs.** (The `Buy` permission is still stated with 2^34; only the helpers actually used are measured here.)
2. **Incoming calls from row 224.** The only landed 224 certificates that call height one are the `Row224HeightThreePage{A..G}` DAG nodes (row 224, height 3; `Row224HeightThreeDAG`, budget fee·D).
   - They contain 1,970 primitive height-one edges. These split into 12,957 sub-families on which B's route is fixed.
   - **The test max(B, 1 + max_c W(c)) < W(D) holds on exactly 1 sub-family**, which is 0.0008% of the call mass. That sub-family is page F, node 895, u ≡ 63 mod 64: B = D/24 and its helper is c = 13.5·B.
   - **The blocker is the relay floor itself on 95.3% of the call mass:** B > D, since the DAG lets D buy B up to fee·D, and fees go up to 5.7·10^8.
   - On the remaining 4.7% (where B < D), B's own allE helpers block. These are row-224 helpers at about 2^12–2^16·B, while D ≈ 3B to 24B.
3. **Incoming calls from row 303: none found.** No landed certificate with a 303 caller uses a height-one helper form.
   - 7,203 files were fetched live and the other ~2,700 were read from local mirrors (byte-identity not checked file by file).
   - Of the 27 non-314-named files with height-one forms (full list in `ho/scan_full.txt`), every one is a row-314 caller context (ray-40, Shield, wallet, Thin43, catalogues) or the 224 h3 pages. Their '303' hits are digits inside numbers.
4. **Profile comparison.** Under (224,235,303), B is bought through A = 568 + 1944h at quote A/8 < B (WalletFifteenGap / WalletNativeAffordable), so need(B) = B, the floor.
   - The test then reduces to B < D: at most 4.7% of the call mass. That holds only pointwise on the accepted (density-one) set, not on whole affine classes.
   - A uniform affine native acceptance holds on only 6·10^-9 of the floor-ok mass within 6 extra split levels.
   - Under (224,303,314) with allE: 1 sub-family.
   - **Neither choice keeps height one usable by the landed 224-h3 DAG.** The floor B > D already rules out 95% of it under any rank where W(D) = D.
5. **Alternative paths priced at the actual caller.**
   - **B'_all** (family A/39, D = 3B − 2, cylinder d = 16, c = 40001). The pool restricted to helpers below D has 191 of 282,006 helpers.
     - Its forest closes about 10^-8 of the cylinder: 4,797 leaves at depth 33–40, with 28.9M residues open at depth 40 when stopped.
     - The unrestricted control did not finish in the time box (0 leaves through depth 13). So this is a negative only for the restricted pool.
   - **Ray 29 (n-206485102c).** The whole ray-29 buyer family B(t) = 5004055690642 + 2972033482752t lies inside ONE of our sub-families: page B, node 142, u ≡ 260 mod 2^10, with D(t) = 26688297016756 + 15850845241344t = (16/3)·B asymptotically.
     - The floor holds (B/D = 3/16). The allE helper blocks (λ = 7776).
     - Only 41 of 27,731 ray-29 helpers (explicit.txt plus g and f) lie below D(t). The depth-dependent switch helpers g and f have slope ratios 6.6·10^6 and 6.8·10^7 times B.
     - Our fx4 run on those 41 helpers leaves 16.7M of 2^24 residues open at depth 24 (stopped at 60 s).
   - **No passing tail:** no failing sub-family has B1 ≤ D1 and blocking-helper slope ≤ D1, so none of the failures pass on a cofinite tail of w.
6. **Rank verdict (no reduction is claimed: nothing is removed).**
   - These D are row 224 h3 callers 244 mod 576. They fall inside the right-hand side of `Row314RelaySelect.allE_iff` (∀ b, Need b → b%576 ≠ 82 → Paid; D is Outside, and Residual(D) was not decided, so this is a superset). They also fall inside `CollatzSingleHeightReduction` (only 244 + 576t remains, at its 41-grade rank).
   - They are NOT in `Row314Ray40ThreeGates.Remaining`, the head used in WALL §7, which ranges over 314 parents `Source h`.
   - So the question is meaningful only relative to the allE / RelaySelect branch and the single-height branch.
   - Node 944 (page G; no height-one edge) has every helper below D. It was not run through the WALL §7 Source/Live test, so it is unverified.
   - However, the computation shows the landed DAG proofs do **not** transfer to the allE rank on any family except the 1 sub-family above.
   - Necessary node-level test: **1 of 1,059 DAG nodes** has every helper (height-one or not) below D. It is a node with no height-one edge.
   - This refines the permission-level rank-cycle obstruction n-68e2f3a12b: with actual helpers, the cycle 224h3 → 314h1 → 224 persists on every family but one.

## 0. Definitions (read from the live ledger; cmp status in §7)
- **Profiles** (TriplingNineStackedThree.Bottom):
  - **224** = `n%288=244`;
  - **303** = `n%144=91`;
  - **314** = `n%288=82`;
  - **height one** = `n%576=82`;
  - **235** = `n%576=568` (WalletFifteenGap.row235).
- **Q and Paid.** `Q P b := P b ↔ P (9b−1)`. `Paid W P b := TriplingAgreementBelowWith W P b → Q P b`.
- **W** = `Row314RelaySelect.rank true Need J`.
  - A Bottom c costs `amount c` if `Chosen` (c%576=82 ∧ Need c), else c.
  - `amount c = 512c+12` if H c (c%73728=50770), else 2^34·c+1.
  - So **W(D) = D for every 224 and 303 caller**.
  - `debit` in the same file is exactly the incoming-call loss: Chosen c ∧ c < b ∧ b ≤ amount c.
- **Need** b = Outside b ∧ ∀J, Residual J b. Outside excludes b%18874368=16019218 and b%1179648=671122.
  - Residual excludes B accepted by WalletNativeAffordable (the 235 route), UniformScale, tickets and the literal reciprocal.
- **Incoming call D → B:** a gate in a landed Q(D) proof whose helper form is ≡ 82 mod 576.
- **need(B) = max(B, 1 + max_c W(c))** over the helpers c that B's actual proof uses.
  - The relay floor (RelayHart.Prices.floor) gives W(B) ≥ B.
  - All allE/gate helpers are Fixed (row 224, or 303 off 91 mod 576), so W(c) = c.
- **Test:** need(B) < D(u) for every u in the family, decided on affine forms (constant < constant and slope ≤ slope), never by sampling.
- **Split depths:** u = r + 2^j·w, refined only until H, Outside, Ball (t%524288=0), the parity of t and the dyadic leaf class of B are all constant on the class.
- **Alternative paths taken into account:**
  - the H gate when H, as well as allE;
  - every matching leaf;
  - the 235 route (§4);
  - B'_all (§5).

## 1. The family (D side)
- **Caller construction:** `Row224HeightThreeDAG.Node ⟨seed, period, clock, fee, edges⟩`.
  - D(u) = 244 + 576(seed + period·u), always 224 height 3 (244 mod 576).
  - `Node.Paid` gives Q(D) from every helper c ≡ 82 mod 288 with c ≤ fee·D.
- **Incoming edge:** `ref = none`, gate form (B0, B1) with B0 ≡ 82 mod 576 and B1 ≡ 0 mod 288. B(u) = B0 + B1·u.
  - If B1 ≡ 288 mod 576, only one parity of u is height one; the other half is dropped as 370 mod 576.
- **Totals:**
  - 1,059 nodes (all replay `connects` numerically);
  - 857 nodes with at least one height-one edge;
  - 409 nodes with reference edges;
  - 1,970 calls, giving 12,957 sub-families.
- **Routes by call mass:** EOdd 75.4%, EEven 24.6%, H gate 0.09%, Ball 8·10^-8. Outside (possibly Chosen): 96.0%.

## 2. Results (call mass = Σ 2^-j per call; total 1,970)
| test | sub-families | mass fraction |
|---|---|---|
| floor B < D | 8,876 | 4.72% |
| need(B) < D (allE / H gate, best alternative) | **1** | 0.0008% |
| helper (not floor) is the binding term | 12,957 (all) | — |

**Multiplier λ = sup need(B)/D**, i.e. what W(D)/D would have to be:
- mass quantiles: 1% 3.2·10^3, 10% 2.6·10^5, 50% 1.8·10^8, 90% 2.4·10^10, 99% 4.5·10^12;
- minimum 0.5625 (the passing sub-family).

**c_max/B on the routed sub-families:** min 13.5, median 41472, max 65536.

**The 60 whole calls with D = 3B − 2** (597 sub-families; the n-68e2f3a12b shape): the floor holds (B/D → 1/3), and the helper blocks with λ ∈ [4.5, 21846] (min 4.5: still > 1). Example: page A, node 39:
- D = 147124 + 248832u;
- B = 49042 + 82944u;
- blocking EOdd helper c = 2033873236 + 3439853568u.

**The unique pass** (page F, node 895, fee 174763, u = 63 + 64w):
- D = 71472052 + 71663616w;
- B = 2978002 + 2985984w (= D/24);
- route EEven, leaf (seed 25, period 32), one gate;
- c = 40203028 + 40310784w (= 13.5·B);
- integer replay at w < 3000: 0 failures.

## 3. 303 arm
- **Forms scan:** `ho/scanh1.py` over all live files (`hosrc/all` + `hosrc/led`) plus the local mirrors (14,867 names) found no height-one helper form outside the 314 files and the 224 h3 pages.
  - The other non-314 files (row314_h2_port_catalog, RayFortyReceiptCatalogue, DirectInteriorWalletTable, CollatzSingleHeightReduction's 314 certificates, WalletBottomFork, ...) have 314 callers or are catalogues.
- **Covers:** ThreeRow303Closed's covers (ThreeHeightFourFullCoverage, Row303HeightFiveFullCover) contain no height-one form.
- **Caveat:** the scan only finds helpers that appear as explicit forms. A generic structural theorem could in principle call height one without a form; we did not find one.

## 4. (224,303,314) vs (224,235,303)
- **(224,303,314), allE:** need(B) = max(B, 1 + c_max), with c_max/B ∈ [13.5, 65536]. The test passes on 1 sub-family.
- **(224,235,303):** B is bought through A = 568 + 1944h at A/8 < B (kelvin n-2968bd5804; WalletFifteenGap). The 235 helper then costs less than B, so need(B) = B: this is the best possible under the floor.
  - These B are exactly the native-accepted ones. They are already not Need, so W(B) = B at the allE rank too.
  - The test reduces to B < D, which holds on 4.72% of the call mass.
  - Acceptance is per element at clock J(h) (density one, `WalletNativeAffordable.exceptional`), not uniform on affine classes. Uniform affine acceptance needs T^j(A) = T^j(9A−1) and T^k(A−15) = T^k(9A−1) as affine identities, and holds on 6.0·10^-7 of the 93 floor-ok call masses within 6 extra dyadic levels (max clock 36).
- **Conclusion:** the profile choice moves the height-one charge between 2^16·B and B. It cannot rescue the 95.3% of the call mass where B > D. That part needs either a different D proof, or a grade on 224 h3 with multiplier above λ. A grade would then also raise the 224 h3–h7 helpers inside B's allE proof, and that is the cycle.

## 5. B'_all at the actual caller (time-boxed)
- **Target:** family A/39 (D = 3B − 2), cylinder u = 40001 + 2^16·t. A = 49042 + 82944·40001, S = 82944·2^16. Catalogue files were fetched live and are byte-identical to ours (§7).
- **Whole-family obstruction:** on the uncut family, and on cylinders with small constant (c = 0, d ≤ 20), no B'_all helper satisfies X(t) < D(t).
  - min Y/S is ≥ 16 at d = 8.
  - X ≥ 29.8·A on the c = 0 cylinder.
  - So splitting is required: helpers become feasible only at depth ≥ ~12 and away from small constants.
- **At-caller restricted pool:** 191 helpers at d = 16, 691 at d = 20 (pool 282,006 / 341,203).
  - fx4 on the 191 does **not close**: 28.9M open residues at depth 40 when the run was stopped.
  - The unrestricted control (282,006 helpers, fx4 open, cap 240 s) reached depth 13 with 0 leaves and aborted. The restricted pool (open mode) found its first leaves at depth 22 (11 by depth 23). So the B'_all result is negative for the restricted pool, and the control was not reached.
- **Ray 29 at the caller:** see TL;DR 5. Scripts are inline in this session. The pool files are `ho/bp/r29_caller.tsv` and `ho/bp/pc_16.tsv`.

## 5b. Proposed rank
No rank with W(D) = D (the allE rank, or any face-floor rank) keeps these calls. That covers 95.3% of the call mass by the floor alone, plus every sub-family but one by the helpers.
- To keep the DAG calls, row 224 h3 would need a multiplier W(D) ≥ λ·D: median λ 1.8·10^8 by mass, and λ ≥ 4.5 even on the D = 3B − 2 calls.
- But B's allE proof uses row 224 h3–h7 helpers at up to 2^16·B. Grading 224 h3 therefore raises those helpers too, which is the n-68e2f3a12b cycle. A working rank needs a different Q(B) proof with helpers below D, avoiding 224 h3, or a different Q(D) proof that avoids height one.
- **Concrete recommendation:** charge 2^16·B + 1 instead of 2^34·B + 1. This is exact, and it shrinks the debit set (`RelaySelect.debit`: c < b ≤ amount c) by a factor of 2^18. Leave the 224 h3 DAG out of the allE branch.

## 6. Controls
- **Kelvin n-2968bd5804** (t = 0, 1, 2, 12345), all reproduced:
  - prices 6139 < 40895 < 48466;
  - clocks T^5(B) = T^3(A), T^85(9B−1) = T^83(9A−1), T^54(A) = T^34(9g−1), T^43(9A−1) = T^23(g);
  - shifting g by one slope step breaks the contact.
- **WalletFifteenGap** lower/upper/affordable on h < 2000, and 235 ⇔ 8 | h: OK.
- **Leaves:** all 321 E/Ball leaves pass a numeric re-implementation of `Leaf.Valid`: `connects`, the 2^34 bound, row-224 helpers. The H gate connects.
- **Negative control:** shifting one EEven helper by +576 makes `Leaf.Valid` fail.
- **DAG:** all 1,059 nodes replay `connects`.
- **Passing sub-family:** replayed by brute force on w < 3000.

## 7. Sources (live ledger, fetched read-only 13 Dec)
- **Fetched only live, no local copy:**
  - Row314RelayHart.lean (contains RelayHart / RelayWallet / RelaySelect; sha 15f8bc71…, anton);
  - WalletBottomFork, WalletUnifiedResidual, Row314MoreOwnRowBooks, Row314OwnRowBooks, Row314NearEightyTwo, Row314ThreeClassBooks (MenuGateCertificates);
  - Row224HeightThree{DAG,Index,PageA–G}, ThreeRow303Closed, Row314Row224RankCycleObstruction, CollatzSingleHeightReduction.
- **Byte-identical to local:** TriplingNineStackedThree, ThreeHeightSixGateCertificates, Row314InteriorBooks00/01, Row314JointInteriorCore, Row314DirectSupport.
- **Full live scan:** all 9,934 files were fetched (`hosrc/all`, `hosrc/led`) for the height-one form scan.
