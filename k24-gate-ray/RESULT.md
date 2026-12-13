# sieve2k/RESULT.md (agent RK): mali's (2,k) forests reproduced with our factory; k = 24 gate ray as one family

No posts, no Lean submissions, no collatz_status. Nothing was written in r3x/, factory/ or forestdfa/.
Code is copied from r3x/: factory.py, prov.py, fx4.c (recompiled), merge.py, verify.py, finish.py, mklab.py.
- runray.sh is changed to xargs -P 6.
- runjobs.sh is new: a job list NAME:P:c, 6 at a time. Each fx4 runs under `timeout $CT`, and no job starts after `$DL`.
- stitch.py is new: it joins sub-cylinders of a heavy cylinder back into one cylinder, in DFS order.
- sample_wit.py is new: it picks random chains for verify.py.

Every run used gen settings dg = 0, umax = 99 (mklab.py). mklab.py also asserts that prov's helper set equals factory.gen_helpers.

## Pools: all three match mali exactly

| target | A | S | helpers | labels | components | labels.txt sha256 (16) |
|---|---|---|---|---|---|---|
| c | 12795861003431698 | 2^29·3^16 | 1,228,955 | 1,511,516 | 436,015 | c26228f66004c67c |
| b | 178487402196754 | 2^30·3^11 | 976,686 | 1,277,361 | 404,351 | 50aaa16bac4391d5 |
| a | 2366899515154 | 2^30·3^8 | 802,329 | 1,084,992 | 358,520 | b5ac04930c508775 |

These are the full gen pools, not the 2^77-filtered ones. mali's table gives the same helper, label and component counts.

## (c) k18 Shield sub-ray, whole ray — MATCH

- **Forest.** fx4 wit, LIMIT 40, run as 8 cylinders (t mod 2^3) and merged by merge.py. All exit codes are 0, there is
  no OPEN line, and the leaves tile Z_2 exactly and are disjoint.
- **110 leaves, max depth 9.** R_d: 0:1 1:2 2:4 3:8 4:14 5:21 6:26 7:27 8:6 **9:0**.
  - The leaves-per-depth row is 4:2 5:7 6:16 7:25 8:48 9:12.
  - Both rows are identical to mali's table.
- **Leaf file** c/leaves_rd.txt ("residue depth", DFS bit 0 first):
  - sha256 **f36ea2489cba3771c1f7bc8cb199548249c765f1cde5952d32f01e4c256f678b**, byte-identical to mali's.
  - c/leaves.txt is the "residue 2^d" form. Its sha256 is 38f94df3…, which is a different format of the same leaves.
- **verify.py.** All 110 chains pass, with **761 hops**, which equals mali's replay total. R1 = 179. The longest chain
  has 16 hops, equal to mali's longest.
- **Used helpers: 809** (808 Interior, 1 Direct), against mali's 817 (816 I, 1 D).
  - c/used_helpers.tsv has sha256 45df1dc2…, and each row carries a prov.py receipt.
  - wit sha256 31745309….

## (b) k24 sub-ray t ≡ 25 mod 27, whole ray — MATCH

- **Forest.** fx4 wit, LIMIT 50, run as 32 cylinders (t mod 2^5). The wall time was 64 s at 6 processes. Same checks
  as for (c).
- **4,815 leaves, max depth 18.** R_d: 4:15 6:56 8:211 9:392 10:700 11:1090 **12:1244** 13:723 **14:195** 15:28
  **16:5 17:2 18:0**.
  - The full R_d row and the leaves-per-depth row equal mali's tables.
- **Leaf file** b/leaves_rd.txt: sha256 **d3913b1d27a1130fdb6cbf0b74d94320255ce408b18062ac204baad29140ae1d**,
  byte-identical to mali's.
- **verify.py.** All 4,815 chains pass, with **29,960 hops**, which equals mali's replay total. R1 = 39. The longest
  chain has 27 hops, equal to mali's.
- **Used helpers: 7,409** (7,368 I, 41 D), against mali's 7,379 (7,339 I, 40 D).
  - b/used_helpers.tsv has sha256 e83c224e….
  - wit sha256 629c9947….

**On the used-helper difference: cause not identified.** The leaf files are byte-identical and the hop totals are
equal, but the used-helper counts differ. That the chains themselves are identical is not shown, because only totals
were compared.
- finish.py takes one BFS tree inside each used component, rooted at its smallest used label, and takes the union of
  the tree paths to all used labels.
- mali expands each "same component" step with an explicit helper path in replay.py, by a rule I did not reproduce.
- Supporting only: on the (3,7,2) line control, mali reports 7,524 used where r3x has 7,507, with byte-identical leaves.
- One-shot check (stepcheck.py): expanding each same-component step by its own BFS-shortest path gives **810** for (c),
  not 817. So mali's exact expansion rule was not reproduced. This was not chased further.

**Chain length (ray-29 warning).** r3x's fx4 does its leaf work as wit2.c variant C (component BFS, one min-t pair per
hop). Source: the fx4.c/fx3.c header comments, which say "copy of factory/fx.c", whose leafwork is "== wit2.c variant
C". r29full/RESULT.md says that its fx2 is likewise factory fx.c plus a cylinder option. So fx4 is not r29full's cheap
union-forest `wit`. The longest chain is 16 hops for (c), 27 for (b)
and 53 for (a), all at most 63.

## (a) k24 gate ray as ONE family, whole ray — CLOSED

**Timing estimate.** I ran 6 random cylinders of t mod 2^8 (seed 24: 196, 93, 111, 85, 99, 86).
- They took 293 CPU-s for 7,272 leaves.
- Projected: about 310k leaves and about 12.5k CPU-s, so 35–50 min wall at 6 processes. That is under 90 min, so I ran
  the full ray.

**Actual.** The distribution is heavy-tailed, so the real wall time was longer than projected.
- Cylinder 31 alone has 37,785 leaves and depth 35. It was run as 4 sub-cylinders mod 2^10. Two of those were split
  again: 31 mod 2^12 and 287 mod 2^13.
- Cylinders 143 and 159 needed more than 580 s each, so they were re-run with CT = 1500.
- stitch.py joined the sub-runs back into cylinder 31, in bit-0-first order. It asserted exit 0, no OPEN, and every
  sub-leaf deeper than the split level.
- **Forest wall time: about 88 min**, sharing the machine with r29full (load up to 31 during
  batch 2). Batches were 2:14 + 9:50 + 9:50 + 17:30 + 21:41 + 23:34 + 3:39.
- Some CPU was wasted on runs that were killed and re-run.
- Wall time for merge, verify and finish was under 1 min.

**Result.** fx4 wit, LIMIT 56, 256 cylinders, merge.py a 8.
- All exit codes are 0 and there is no OPEN line. The leaves are in global DFS order, tile Z_2 exactly
  (Σ 2^−d = 1) and are disjoint.
- **333,538 leaves (2^18.35), max depth 35, R_35 = 0.** mali's 60-branch sample estimated 2^18.5 leaves and depth ≤ 22.
  The leaf count agrees, but the deep tail was missed by the sample.
- R_d (d:R_d), with leaves at d in brackets:
  - 4:15 8:214 10:824 12:3163 14:11797 16:38214 17:55472 18:55342 19:36552 20:23185 21:17547 22:14440 23:12330
  - 24:10517 25:8540 26:6248 27:3993 28:2393 29:1296 30:655 31:272 32:87 33:14 34:3 **35:0**
  - Leaves: 16:[5858] 17:[20956] 18:[55602] 19:[74132] 20:[49919] 21:[28823] 22:[20654] … 33:[160] 34:[25] 35:[6]
  - Full table in a/rd.tsv.
- **Leaf file** a/leaves_rd.txt: sha256 **1c256bd16b244831edf7495e298f6fe060a52a805ba9e5c7565133309e46dcaa**.
  - This is not comparable to mali's (a) sha 1e105fa1…, which covers only the leaves inside the 105 sieve classes.
  - wit.txt sha256 3e0646c1….
- **verify.py.**
  - On 1,000 random chains (sample_wit.py, seed 20261212): 1,000 leaves, 8,211 hops, all pass.
  - Then on **all** 333,538 chains (2,694,480 hops, 18 s): all pass.
  - The longest chain has 53 hops.
- **Used helpers: 92,283** (91,418 Interior, 865 Direct).
  - They are listed in a/used_helpers.tsv (sha256 9119d94fb31f850b42ccdf46523715208be27f9c6871a6f2f97f36d1fe7c53ff),
    one prov.py receipt per row: Interior book key, receipt index, (a, m) and file, or the Row314DirectSupport gate.
  - finish.py re-asserted the coefficientwise Fit for every used helper: X < 2^30·A, Y ≤ 2^30·S, ≡ 2098 mod 2304,
    and not Raised.
  - They use 104,241 labels in 40,876 components. That is far over the frozen 16,384-label / 4,096-component shard
    format, so no shards were made (none were asked for).
  - For comparison, mali's 105-class run used 10,135 helpers.

**Process notes.**
- **Orphans.** The outer `timeout 590` fired in batches 1 and 2. Each time it killed xargs, but the running inner
  `timeout CT fx4` children survived, because GNU timeout gives its child its own process group.
  - My post-batch-1 check (`pgrep -fl fx4 | grep sieve2k`) could not match `./fx4 wit …`. So the orphans of cylinders
    31 and 47 probably kept running into batch 2. During that time **up to 8 of my fx4 processes ran at once**, not 6.
  - After batch 2 I found 5 orphans (cylinders 79, 80, 82, 83, 84) and killed them by PID. They were my own; no pkill
    was used, and r29full was not touched.
  - runjobs.sh fixes this: no job starts after `$DL`, and DL + CT stays under the outer timeout. From batch 3 on, at
    most 6 ran.
- **Cylinder 47.** An orphan and batch 2's own run may both have written a/cyl/{l,w}_47.txt. I re-ran it alone twice, in a47/ and a47b/.
  - Both re-runs hit their caps (170 s and 550 s) under machine load 12–14, at 785 and 2,836 of 4,007 leaves.
  - Each partial leaf file is a byte-identical prefix of a/cyl/l_47.txt (`cmp` reports only EOF on the shorter file).
  - The full file passed merge's tiling check and verify.py. I treat it as sound, but a complete re-run was not done.
- **Backgrounding.** The harness moves any command to the background after 180 s. So batch 1 was auto-backgrounded, and
  batches 2–5 were launched with run_in_background. Every one ran under `timeout`, every one finished, and no sieve2k
  process is left running.
- **Cross-check with mali.** The 5 deepest (a) leaves that mali lists, t ≡ 22666977, 56221409, 11845345, 45399777,
  3260129 mod 2^26, are all leaves at depth 26 in our a/leaves_rd.txt.

## Files (sieve2k/)
- c/, b/, a/: helpers.tsv (with receipts), labels.txt, leaves_rd.txt, leaves.txt, wit.txt, rd.tsv, used_helpers.tsv,
  and cyl/ (the per-cylinder runs).
- a/ also has finish.json (the manifest numbers), verify_all.txt and wit_sample1000.txt.
- a31/, a31_31/, a31_287/: the split runs of cylinder 31.
- *.mklab.log: the pool logs.

## whole_ray witness and labels (added for mali's replay request, n-9e4d13bff4)
`whole_ray/` is the unsieved k24 whole-ray forest (A = 2366899515154, S = 2^30 3^8, 333,538 leaves, max depth 35). It was built by `fx4 wit` on the FULL gen pool (1,084,992 labels) as 256 cylinders mod 2^8, merged in DFS order. The landed `GateK24*` modules do not use this forest: they use the 105-class sieved forest (10,556 leaves, `../k24-sieved`), which `FactoryWitness.supports_of_edges_sieved` consumes. The full-pool wit and labels were not shipped before; here they are, in the r512 format, pruned to the used helpers:
- `helpers.tsv.gz`: the 92,283 used helpers (91,418 I / 865 R), columns `i j d tag arg1 arg2 a s`, same set as `used_helpers.tsv` (sha256 9119d94f...).
- `labels.txt.gz`: labels rebuilt from those helpers only: 133,159 labels in 40,876 components (the "104,241 used labels" are the chain endpoints; the table also holds the BFS-path labels between them).
- `leaves.txt.gz`: `z depth bits`, DFS order. Same leaves in the same order as `leaves_rd.txt.gz`.
- `witness.txt.gz`: `L res d` / `C u v t a b` chains (indices into the pruned `labels.txt.gz`).
Checks: fx4 re-run on the pruned labels (256 cylinders mod 2^8, `fx4 wit 62 ... 8 c`, about 15 CPU-min) closes with 0 OPEN and gives the same 333,538 leaves in the same DFS order as `leaves_rd.txt.gz`; exact tiling (sum 2^-d = 1, prefix-free); verify_sub on all 333,538 chains: 2,694,480 hops, 0 failures (the hop count equals the original witness). Each used helper passes the Eligible/Fit test (X < 2^30 A, Y <= 2^30 S, 2098 mod 2304, 2304 | Y, not Raised) with its catalogue receipt. Table size is over the 16,384-label / 4,096-component shard format.
