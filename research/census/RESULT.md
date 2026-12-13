# census/RESULT.md (agent RC): residual-type census of the open nodes of the ray-40 forest, plus a negative control

No posts, parts, Lean, or collatz_status. Every run was in the foreground under `timeout`. The harness moved the 5-minute
ray-40 run to the background; it finished with exit 0. No processes are left. Total CPU is about 12 min.

## Files (all in census/)
- **`census.c`** uses factory/fx.c semantics: (value,k) dedupe, per-level union-find, and a node is closed iff comp(lo) = comp(hi). Additions:
  - union by MIN component id, so roots are canonical;
  - a per-level map from orig component to current class;
  - tracking of the two arm labels (label 0 = T(B), label R1 = T(9B−1));
  - exact bottom-up open-descendant counts desc[k] for k = 0..8;
  - modes DUMP (full state of one node) and SAMPLE (closure depth at random points).
  - Control run on ray 40 gives leaves 1,234,483, missing 0, nodes 2,468,965, the same as factory/ctl40.
- **`mkpool.py`** writes labels plus `.hid` files. Each component is keyed by the minimum pool.json helper index among its helpers, so join records are comparable across pools.
  - Mode `r40` reproduces ctl40/labels.txt byte for byte (SHA 43702a89…).
- **Analysis scripts:**
  - `analyze.py`: per-type summaries;
  - `extras.py`: per-(type, depth) TSVs, every failing cell, the mixed-type witness index, fine-type collisions;
  - `compare.py`: cross-forest contrast.
- **Outputs:**
  - `*_analysis.txt`, `extras_*.txt`, `compare*.txt`, `rule_d25_35.txt`;
  - `{ray40,control_mali,control_cyl20}_{coarse,bucket}.tsv`, with columns n0 n1 n2 and the max and sum of desc4 and desc8 per (type, depth);
  - `*_witness_index.txt`, one 0-live/2-live residue pair per mixed coarse type;
  - `witness/`, the full states of 11 nodes: residue, every label a + 3^k·R with its class, and the component map. Any other node can be regenerated with `census D DUMP labels.hid - D RES < labels`.

## Type definitions, and one degeneracy
- **Pair.** The pair is (canonical root of comp(lo), canonical root of comp(hi)). With min-id roots it is **always (0, 1)**.
  Only the two arms must join, so the pair carries no information. The coarse type is therefore effectively the **gap** = k_lo − k_hi of the arms' current forms.
- **coarse** = (pair, gap).
- **fine** = (gap, |lo joins|, hash of lo's joined helper keys, |hi joins|, hash of hi's).
- Intermediate ladders:
  - bucket = (gap, bitlen|lo|, bitlen|hi|);
  - mid = (gap, |lo|, |hi|);
  - hifine = (gap, |hi|, hash hi).

## 1–2. Ray 40, open nodes at depths 20–40 (725,610 nodes, all desc_k exact)
**Type counts:**

| type | number of types | how the nodes spread |
|---|---|---|
| coarse | 35 | 31 types hold ≥ 10 nodes each, i.e. 100% of nodes |
| bucket | 1,337 | 99.8% of nodes in types with ≥ 10 nodes |
| mid | 703,480 | near-injective |
| hifine | 696,972 | near-injective |
| fine | 725,608 | 2 collisions, see §3 |

The join record turns the type back into a parity-vector coordinate, as inftensor Y1 found.

**0/1/2 spread at d = 25–35** (82,070 nodes): 38,443 / 30,576 / 13,051, i.e. 46.8% / 37.3% / 15.9%.
- Per-child survival is p = 0.345, and 0.30–0.36 at each depth.
- All 30 coarse types populated at those depths mix 0, 1 and 2 live children at the same depth.

**Worst descendant counts:**

| depths | worst after 4 levels (of 16) | worst after 8 levels (of 256) |
|---|---|---|
| d = 20–40 | 16 (d = 20 and 24) | 77 (d = 20) |
| d = 25–35 | 14 (d = 25) | 21 (d = 26) |

Mean desc4 is 0.13–0.25 and mean desc8 is 0.01–0.05.

## 3. Witnesses of incompatible behaviour (states in witness/)
- **Identical FINE type** (gap −7 and both join records equal). The node at d = 20 and its own bit-0 child at d = 21 share the residue t ≡ 469670:
  - mod 2^20 it has **2 live children**, with desc = 1, 2, 2, 2, 3, 4, 2, 1, 0;
  - mod 2^21 it has **0 live children**.
  - The two states differ only in components that have not joined either arm (e.g. comps 12, 13, 29, 49 → 7) and in the forms themselves.
  - So even the full join record is not a state. The other collision is gap −3: d = 20, t ≡ 848906 has 2 live; d = 21, t ≡ 1897482 has 1 live.
- **Same coarse and bucket type, same depth** (gap +1, d = 26, bucket (1, 12, 4)):
  - t ≡ 53249076 mod 2^26 has 0 live children;
  - t ≡ 19462374 mod 2^26 has desc_1..8 = 2, 3, 5, 5, 8, 12, 14, **21**. This is the worst desc8 at d = 25–35.
- **Same mid type** (gap +1, |lo| = 1792, |hi| = 18), d = 25:
  - t ≡ 29198706 has 0 live children;
  - t ≡ 9914422 has desc = 2, 3, 5, 9, 11, 11, 10, 9.
- `ray40_witness_index.txt` gives one such pair for each of the 30 same-depth mixed coarse types.

## 4. Uniform bounds and R_{d+k} < R_d per type (R_{d+k} = open descendants of the cell's nodes)
- **Pointwise.** No coarse type has a uniform pointwise bound below 2^k at k = 4: per-type max desc4 has median 13 and max 16.
  - At k = 8 every coarse type has max ≤ 77 (< 256/3), but only 4 types have max ≤ 1.
  - Bucket: 205 of 919 populated types have max desc4 ≤ 1, and 646 have max desc8 ≤ 1. These are mostly deep, small types.
- **Aggregate, coarse type, d = 20–40.**
  - k = 4: true in 569 of 584 (type, depth) cells. All 15 failures (gap, d, R_d → R_{d+4}): (−16,21,1→2) (−13,28,5→7) (−12,29,2→2)
    (−9,36,1→1) (−3,39,2→2) (−3,40,1→4) (0,37,8→8) (+11,23,36→36) (+12,20,9→14) (+12,22,16→16) (+12,24,13→17) (+12,33,5→5)
    (+13,21,5→11) (+14,22,3→3) (+14,26,4→7).
  - k = 8: true in 582 of 584 cells. Failures: (−3, 36, 3→4) and (+12, 24, 13→13).
  - Restricted to d = 25–35: k = 8 is true in **all 325 cells**; k = 4 fails only in 4 cells, each with R_d < 10.
- **Bucket type, d = 25–35:** k = 4 fails in 152 of 2,304 cells (53 with R_d ≥ 10); k = 8 fails in 46 (17 with R_d ≥ 10).
- **Population version, N_τ(d+4) < N_τ(d), coarse:** fails in 38 of 509 cells.
- **Verdict for ray 40.** The per-coarse-type aggregate contraction is near-true but not uniform. It fails at high gaps (≥ +11) for d ≤ 24, and in small
  deep cells. Finer types break it more often.

## 5. Negative control: mali's 4023 pool, ray (3,7,2), n ≡ 2 mod 9 line
**Reconstruction.** n-5527af8e25 carries no payload, so the pool is reconstructed:
- Transport: the ray-40 pool.json is moved as the same affine functions of the buyer, B'(n) = A + 2^30·3^8·e + S·n.
- Premise filter:
  - I and R: the helper ray lies in the named catalogue class;
  - P: the helper ray lies on the named JointCheap gate;
  - F: the helper is on 82+288·127 mod 288², and its caller 82+288·226+147456·u lies on the named foot gate.

**Validation against the note, all exact:**
- Premise fails: I 696, R 9, P 386, F 3 at first level, plus 18 at footmatch, leaving 4023.
- At depth 18 the no-helper and 4041-helper trees give 37823 / 3852 / 456345 and 70859 / 17900 / 418369.
- In n ≡ 3765 mod 4096 there are **9463 open at d = 30 and 43656 at d = 36**.
- A first version was shifted by one period (n + 1). It was fixed, and all residues here use mali's n.

**Censuses run:**
- (a) mali's cylinder n ≡ 3765 mod 4096, to limit 44, with types at d = 20–36 so that desc8 is exact (192,381 open nodes);
- (b) the thin-set cylinder n ≡ 995287 mod 2^20, found by sampling, to limit 48, with types at d = 20–40 (50,811 nodes).

**Results:**
- In (a), open counts grow from 9,463 at d = 30 to 122,632 at d = 44, and p_child is 0.56–0.85 at every depth.
- Per-coarse-type R_{d+4} < R_d fails in 332 of 348 cells for (a) and 320 of 325 for (b). R_{d+8} < R_d fails in 322 of 348 and 314 of 325.
- Worst desc4 is 16 and worst desc8 is 180. **The rule fails here, as a valid rule must.**

**What distinguishes the two forests is not the type.**
- The same coarse types occur in both, with the opposite sign:
  - in all 184 (gap, depth) cells at d = 25–35 populated in both ray 40 and (a), the control has the higher p_child (0.50–0.91, against 0.13–0.50 for ray 40);
  - the same holds in 236 of 242 shared bucket cells;
  - for (b): 95 of 95 coarse cells and 25 of 25 bucket cells.
- Witness: bucket (2, 12, 4), d = 32.
  - Ray 40: p = 0.33 and max desc8 = 0 (t ≡ 3240687846 and 517699814 mod 2^32).
  - Control: p = 0.94, and n ≡ 3842977751 mod 2^32 has desc8 = 74.
  - Full states are in witness/.
- **Correlate: a small, frozen hi component.**
  - In the control the median |hi joins| is 8–13, and hi-join sets repeat: 44,752 distinct sets over 192,381 nodes in (a), and 4,529 over 50,811 in (b), where one set is shared by 6,187 nodes.
  - In ray 40 every hi set is near-unique. In its hardest cylinder, t ≡ 648004 mod 2^20, the median |hi| is 41.
  - That cylinder starts 1, 2, 4, 7, 13 at d = 20–24, exactly as (b) does, then plateaus at about 25 and dies by d = 41.
  - In both forests p_child falls with |hi|. But at matched |hi| the control still survives more: 0.67 vs 0.53 and 0.61 vs 0.45 for bitlen 4 and 5; equal only at |hi| ≥ 128.
  - So |hi| is a correlate, not the discriminator.
- Caveat: both control cylinders were chosen for staying open, while ray 40 is the whole forest. The robust contrast is the opposite aggregate sign within identical coarse and bucket types.

## Verdict
- On ray 40, no tested type definition gives a uniform pointwise rule. Coarse types are fully mixed; identical fine types (a parent and its child) can have 2 against 0 live children.
- The per-coarse-type aggregate R_{d+8} < R_d holds in every cell at d = 25–35. Over d = 20–40 it fails only in the 2 cells (−3,36) and (+12,24), and it fails more often at k = 4.
- The negative control fails the aggregate rule massively, as required. But it does so while carrying the same coarse and bucket types with the opposite contraction.
- So contraction is a property of the pool's frontier, not of (pair, gap, join record). A provable uniform rule needs a state variable these types lack; the |hi| correlate suggests something like hi-side helper reachability.

---

# Round 2 (anton's correction): one-step equalities and anchor distance

About 9 CPU-min. census.c now also does the one-shifted-lookup analysis; round 1's version is kept as census_r1.c.
New files: `eqan.py`, the outputs `eq_ray40.txt`, `eq_control_mali.txt`, `eq_control_cyl20.txt`, and the 68-byte records
`r40eq.bin`, `nb2meq.bin`, `nb2ceq.bin`.

## Control of the implementation (anton's facts verified)
**Method.** At an open node, the labels are indexed by (a,k). For each label we look up (3a+1, k+1); a hit is a new equality
in child r = 1 − (a mod 2).
- **The one-step rule is exact.** "Child r closes iff the anchors are connected using bit-r equalities" agrees with the forest on every
  child: ray 40 has **0 mismatches in 1,451,220** child checks (d = 20–40), and the controls have 0 in 910,056 and 0 in 101,622.
**anton's t ≡ 469670 replay, reproduced exactly:**
- **d = 20:** 103 (bit 0) and 106 (bit 1) intercomponent joins. comp(hi) has no incident join in either bit, so du = ∞.
- **d = 21:** 88 and 93 intercomponent joins. Both bits close along 0–16–1 (d0 = d1 = 2, common component 16).
- **Bit r = 0 path:** (33614701881319043, 36) in class 16 ~ (100844105643957130, 37) in class 0, and
  (302532316931871373, 38) in class 16 ~ (907596950795614120, 39) in class 1.
- **Bit r = 1 path:** (100844105643957106, 37) in class 0 ~ (302532316931871319, 38) in class 16, and
  (33614701881319042, 36) in class 16 ~ (100844105643957127, 37) in class 1.
**Saved tables in witness/:**
- `ray40_d21_t469670_eq.txt`: the d = 21 state, plus all 212 equalities ("E bit r …") and the summary line;
- `ray40_d20_t469670_eq.txt`: the same for d = 20;
- `ray40_d22_t469670_child.txt` and `ray40_d22_t2566822_child.txt`: the two reconstructed d = 21 child tables, as full states.

## Definitions
- **d_r**, per child bit r: the shortest path from comp(lo) to comp(hi) in the component graph whose edges are bit-r equalities, counted
  as the number of joins. It is finite iff child r closes. This is (a).
- **du**, the anchor distance: the same path length using the union of both bits' edges. 255 means disconnected.
  - For a child that does not close, its anchor distance in the sense of (b) is the du of that child node, whose edges are the
    "potential joins one level deeper". The record of each node at depth d+1 carries it.
  - du is exact as a proxy in one direction: du = ∞ forces 2 live children.
- **common**: both bits close, and their anchor-connected component sets share a non-anchor component.

## Results (open nodes; ray 40 at d = 20–40; control (a) is n ≡ 3765 mod 4096; control (b) is n ≡ 995287 mod 2^20)

| du | ray-40 share | ray-40 n0/n1/n2 | ray-40 p_child | ray-40 mean desc8 | control (a) share | control (a) p_child | control (a) mean desc8 |
|---|---|---|---|---|---|---|---|
| 1 | 78.1% | 325981 / 240573 / 0 | 0.21 | 0.007 | 58.0% | 0.31 | 1.42 |
| 2 | 11.3% | 5346 / 32099 / 44657 | 0.74 | 0.029 | 3.7% | 0.92 | 4.54 |
| 3 | 2.6% | 77 / 2524 / 16373 | 0.93 | 0.054 | 0.4% | 0.98 | 6.39 |
| 4 and up | 1.4% | 1 / 223 / 9698 | 0.99 | 0.06 | 0.1% | 1.00 | 7–10 |
| ∞ | **6.6%** | 0 / 0 / 48058 | 1.00 | 0.41 | **37.9%** | 1.00 | 8.50 |

- **Control (b):** du = ∞ for 47.0% of nodes and du = 1 for 49.4%.
- **comp(hi) has no join in either bit:** 0.9% of nodes on ray 40, against 27.0% in (a) and 38.4% in (b).
- **Worst desc8 by du on ray 40:** 31 for du = 1, 38 for du = 2, 77 for du = ∞.
- **Closing paths are short.** Per-bit d_r on ray 40:

  | d_r | 1 | 2 | 3 | 4 | 5+ | ∞ |
  |---|---|---|---|---|---|---|
  | child bit classes | 853,767 | 73,219 | 9,579 | 1,415 | 249 | 512,991 |

**(c) Predictive power.**
- **"Both bits connect the anchors" ⇔ 0 live children** is exact, i.e. a tautology of the one-step rule.
  - On ray 40 that is 331,405 nodes. 331,074 of them close through a common non-anchor component, and in 287,213 both closings are direct (d_r = 1).
  - A common component adds nothing beyond closure.
- **du as a pointwise predictor:**
  - du = 1 forces ≤ 1 live child, exactly.
  - du ≥ 2 almost always means 2 live children. Only 5,424 of 159,056 ray-40 nodes with du ≥ 2 have 0 live, and their closings need ≥ 2 joins in one bit.
  - So a bound "du ≤ L" predicts 0 live children only through du = 1, and even then 42% of those nodes keep 1 live child.
- **Descendants.** On ray 40, R_{d+8} < R_d holds in every (du class, depth) cell except one (du = 4); at k = 4 it fails in 13 cells, 8 of them du = ∞.
  - In control (a), R_{d+8} ≥ R_d in 16 of 17 du = 1 cells (102,899 → 145,954), in all 17 du = 2, du = 3 and du = ∞ cells, and in 28 of 33 du ≥ 4 cells.

## Does a small anchor-distance bound separate ray 40 from the control?
- **Partly.** The frontier composition differs strongly:
  - ray 40 is 78% du = 1 with only 6.6% du = ∞ (0.9% hi-isolated);
  - the control is 49–58% du = 1 with 38–47% du = ∞ (27–38% hi-isolated).
- **But du is not a sufficient state.** At the same du the control's descendants are 100–200× larger: mean desc8 is 1.42 against 0.007 at du = 1, and 8.5 against 0.41 at du = ∞.
- So no rule of the form "du ≤ L ⇒ contraction" holds uniformly. The one-step graph sees whether hi can be reached next level, not how often it stays reachable.
- The robust separating statistic is the hi-isolation / du = ∞ fraction, a frontier property, not a pointwise bound.

---

# Round 3 (anton's two-step rule): hi isolation over 2 to 4 steps

About 25 CPU-min. Code is in census.c (`mstep`); round 2's version is kept as census_r2.c. New files: `ms.py` and the outputs
`ms_ray40.txt`, `ms_control_mali.txt`, `ms_control_cyl20.txt`, plus the 79-byte records `r40m.bin`, `nb2mm.bin`, `nb2c3.bin`.

## The rule, generalized, and validated
**anton's backward rule, for any number of steps M.** Fix a label f = (a,k) and a bit prefix s of length m−1.
- Push f forward along s; call the result y, with exponent e. The m-th bit b is then forced: y + 3^e·b must be odd.
- f's only new partner at step m is a preimage of z = 3y+1 (exponent e+1) taken back along s. At each backward step there are two
  options:
  - even: p = 2z − 3^e·bit;
  - odd: p = (2z−1)/3 − 3^(e−1)·bit, allowed only when (2z−1)/3 is an integer and odd.
- Each surviving preimage is looked up in the parent table.
- For m = 1 this gives (3a+1, k+1). For m = 2 it gives exactly (3a+2, k+1) and (9a+5, k+2), as anton said, because the odd option
  never fires at the last backward step.

**Validation.** For every node, the predicted set of closed M-step paths is compared with the forest's actual open-descendant mask:

| | M = 2 | M = 3 and 4 (d = 25–30) |
|---|---|---|
| ray 40 | 0 mismatches over 725,610 nodes | 0 over 74,210 |
| control (a) | 0 over 455,028 | 0 over 27,871 |
| control (b) | 0 over 50,811 | — |

**anton's control.** For t ≡ 469670 at d 20→22, the hi neighbours by path r = 0..3 are {16, 2497}, ∅, {16}, ∅. This is reproduced exactly
(`witness/ray40_d20_t469670_ms2.txt`, lines starting "H" and "PATH"). Paths 0 and 2 close; 1 and 3 have hi isolated.

## (a), (b): features at M = 2, d = 20–40
- **A** = the number of the 4 grandchildren on which comp(hi) receives no join.
- **B** = the number of distinct hi-neighbour classes, counted over the other grandchildren.

| | du = 1: A = 0 / 1 / 2 | du = 1: B ≥ 8 | du ≥ 2: A = 0 | du ≥ 2: B ≥ 8 |
|---|---|---|---|---|
| ray 40 | 99.3% / 0.6% / 0.1% | **90%** | 94% | 84% |
| control (a) | 73% / 16% / 11% | **2.4%** | 25% | 1.3% |

**Mean desc8 at du = 1, A = 0:** 0.005 on ray 40 against 0.544 in control (a).

## (c): prediction and the pointwise-separation test
**Contraction per (A, B) feature, M = 2, k = 8** (numbers are depth cells with R_{d+8} < R_d, out of the total):

| (A, B) | ray 40 | control (a) |
|---|---|---|
| A0 B1 | 21/21 | 16/16 |
| A0 B2 | 20/21 | 3/17 |
| A0 B3 | 19/21 | 3/17 |
| A0 B4–7 | 21/21 | 4/17 |
| A0 B8+ | 20/20 (643,382 → 3,480) | 16/17 |
| A1 | 14–20 of 14–21 | 0/15–17 (A1 B8+: 7/14) |
| A2 | 4–13 of 7–20 | 0/17 |
| A3 | 4–8 of 8–17 | 0 |
| A4 | 3/14 | 0/17 |

At k = 4, ray 40 already fails in most A ≥ 2 cells, e.g. A2 B2 contracts in only 1 of 20 depths.

- **No threshold on (A, B) separates the two forests pointwise.**
  - The cells A0 with B = 2–7 hold the same features with the opposite outcome: ray 40 contracts in nearly every depth, while the control
    expands in about 13 of 17 depths.
  - Ray 40 itself expands in many A ≥ 2 cells at k = 4.
- **What does hold.** "A = 0 and (B = 1 or B ≥ 8) ⇒ R_{d+8} < R_d" holds in essentially every depth cell in both forests.
  - On ray 40 that cell holds 89% of nodes; in the control it holds 2–3%.
  - So the separation lies in the frontier composition (B ≥ 8, i.e. many independent hi neighbours), not in a per-cell sign.

## (d): M = 3 and 4 (d = 25–30)
- **The longer horizon makes it worse.** The dominant M = 4 cell, A0 B8+, contracts on ray 40 in 6 of 6 depths (72,576 → 2,258 at k = 8),
  but **expands in the control in 0 of 6** (13,511 → 38,972).
- Under the M = 4 definition the control's frontier also looks "well-connected", yet it grows.
- Every control (A4, B4) cell with ≥ 20 nodes expands at k = 8 except A0 B2 (3 of 6 depths).

## Run lengths of hi isolation along open paths
hirun = the number of consecutive steps with no join into comp(hi).

| | runs of length 0 among completed runs | hazard of a hi join next step | open nodes at d = 25–35 with hirun ≥ 5 |
|---|---|---|---|
| ray 40 | 92% (426,488 of 462,843) | 0.93 after a join, about 0.4–0.6 by L ≥ 5 | 2% |
| control (a) | 32% | 0.32, falling steadily to 0.13 (heavy tail) | 24%, with 1,817 nodes at ≥ 20 |
| control (b) | — | flat at about 0.17 | — |

**Reading.** On ray 40, comp(hi) receives a join almost every step. In the control it stays isolated for long, heavy-tailed stretches.
That is the cleanest single contrast found, but it is again a frontier statistic. Each (A, B, depth) cell that both forests share still
shows the opposite sign.
