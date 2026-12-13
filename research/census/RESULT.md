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
