# Gate-16 ray k23, Shield-sieved, at the ORIGINAL price (e = 30): CLOSED on every Shield point (agent SR2). Computational; not landed.

Ray B(t) = A + S t, A = 605694488338, S = 3522410053632 = 2^29 3^8 (gate u = 165393231634 + 2^24 3^8 u, u = 4 + 32t). Chart class: A = 280260370, S = 0 mod 18345885696.
Shield superset (sieve/RESULT.md, ../../../sieve/hull_k23.tsv): 117 2-adic cylinders (depth <= 23) and one whole class t = 10 mod 27.

**Total: 66,831 leaves (65,769 chain leaves + 1,062 off leaves).** The unsieved whole-ray forest (../pkg) had 4,641,397.

| part | chain leaves | off leaves | hops | max depth | max chain | used helpers |
|---|---|---|---|---|---|---|
| 2-adic (t mod 27 != 10) | 40,536 | 1,062 | 285,187 | 35 (off <= 21) | 38 | 15,123 (I 15,071 / D 52) |
| sub-ray t = 10 + 27 s | 25,233 | 0 | 173,565 | 26 | 44 | 11,908 (I 11,842 / D 66) |

Recipe and tools are exactly those of ../../k21/sieved and ../../k22/sieved (agent SR); only bin/reidx.py is new (used for k24 only).

## 1. Sieved 2-adic forest (2adic/): statement for Q(t) = Shield(B t) and t mod 27 != 10
- Source: ../pkg (4,641,397 leaves, CLOSED, fully verified), pool P6 (2adic/labels_P6.txt.gz, sha 789b4d2dadf699b2c4b846a814f40c7ecbeabf332a820fdc7ba8f70fe57a8bac = labels_P6 in ../pkg/sha_uncompressed.txt). Label indices are unchanged.
- Built by bin/sievef.py (wit streamed from `cat ../pkg/wit_P6.txt.gz.part_* | gunzip`):
  - keep a chain leaf iff its cylinder meets the hull (40,536);
  - replace every maximal subtree of non-meeting leaves by one off leaf (1,062, depth <= 21; SS's minimal off-hull tiling has 1,102).
- Files: leaves_sieved.txt (chain leaves "res d", wit order); wit_sieved.txt.gz (L/C blocks, chain leaves only); off.tsv; used_helpers.tsv; sieve.json (depth histograms); hull_k23.tsv; verify_full.log; recheck.log.
- Checks:
  - **Off leaves.** bin/chk_sieved.py (independent of hull.py) brute-forces prefix compatibility of every off leaf against every hull cylinder: none is compatible. The hull's only 3-adic row is t = 10 mod 27, which meets every 2-adic cylinder, so off leaves are off only on t mod 27 != 10; the sub-ray covers the rest.
  - **Tiling.** Chain + off leaves are prefix-free with exact Kraft sum 1 (exact tiling of Z_2).
  - **Wit.** The wit's L lines equal leaves_sieved.
  - **FULL verify** (bin/verify.py, every leaf, every hop): 40,536 leaves, 285,187 hops, 0 failures.
  - **Used helpers.** finish.py (NOEMIT, fin/) gives 15,123; recheck.py re-priced (e = 30) and receipt-matched all: 0 failures.

## 2. Sub-ray t = 10 + 27 s (subray/): B'(s) = A' + S' s, A' = A + 10 S = 35829795024658, S' = 27 S = 95105071448064
- **The sieve is vacuous here.** The hull's 3-adic row (donor replace729_10) has no 2-adic condition; forms.py: 3000/3000 of s < 3000 are Shield. So the whole sub-ray is built, no off leaves.
- **Pool.** Full gen pool (bin/mklab.py; 936,780 helpers with receipts, 1,224,426 labels, 385,596 comps) has labels byte-identical to SS's targets/pools/ss_k23sub_labels.txt (cmp), so the 120 full-pool chains of sieve/k23sub.out apply. P1 = prune(those chains) = 3,670 helpers, 3,498 labels, 345 comps.
  - Full-pool fx2m control round: 13 cylinders mod 64 (c = 0, 5, ..., 60), all finished (4,808 leaves, 163 s wall, 3 processes, cap 420 s).
  - P2 = prune(P1 chains + every component used by those full-pool witnesses, mkr14.py) = 28,588 helpers, 28,620 labels, 4,314 comps (sha 5550eba671a8bb4148b9ecd600e8d8b0bab5187889ec8f52d8ccce5bf857acfc).
- **Forest.** fx2m mwit 47 on P2 via rnd.py, all 64 cylinders mod 64 (sub/b2): all finished, missing 0. merge2 checked DFS order, disjointness, exact tiling and chain endpoints: **25,233 leaves**, max depth 26, max chain 44.
- **Control.** All 13 full-pool cylinders have leaf files byte-identical to the P2 run.
- **Checks:** FULL verify every leaf, 173,565 hops, 0 failures; 11,908 used helpers re-priced against (A', S') at e = 30 and receipt-matched, 0 failures (recheck.py also asserts the chart class for (A', S')); chk_sieved tiling (Kraft = 1) OK.
- **Price.** A' = 280260370 and S' = 0 mod 18345885696: the sub-ray stays in the chart class, so shield_priceAt applies at its Shield points.
- Files: leaves_rd.txt, wit.txt.gz, labels_P2.txt, pool_P2.json, used_helpers.tsv, rd.tsv, merge.json, spec.txt, verify_full.log, recheck.log.

## 3. Coverage (sketch)
As in ../../k22/sieved/README.md section 3, with r* = 10: t = 10 mod 27 goes to the sub-ray leaf containing s = (t - 10)/27; otherwise t lies in exactly one sieved 2-adic leaf, a chain leaf (verified chain, helpers priced against (A, S)) or an off leaf (then t avoids the hull and t != 10 mod 27, so B t is not Shield by hull_sound; no chain needed).
- **Premises not checked here:** the superset lemma hull_sound (SS; numeric only, Lean pending) and the Lean consumers (supports_of_edges_sieved for the off roots, plus a case split on R % 27).

## Widths, for encoding
- 2-adic: pool labels 45,291 (a <= 76 bits, k <= 49, comps 7,528); used labels 14,659 (a <= 69 bits, k <= 45, comp index <= 7,524); used helpers 15,123 (X <= 70 bits, Y <= 72 bits); leaf residues < 2^35, depth <= 35; chains <= 38 hops.
- sub-ray: pool labels 28,620 (a <= 85 bits, k <= 54, comps 4,314); used labels 12,176 (a <= 74 bits, k <= 47, comp index <= 4,313); used helpers 11,908 (X <= 76 bits, Y <= 77 bits); leaf residues < 2^26, depth <= 26; chains <= 44 hops.

## Other
- negctl.log (bin/negctl_sr.sh): positives pass; 7 controls all reject (chain leaf moved to off.tsv; dropped off leaf; dropped sub-ray leaf; one corrupted hop in each wit; one corrupted helper in each helper list).
- Hashes (uncompressed) in counts.json; SHA256SUMS for files as stored. Every file <= 90 MB.
- Work dirs: f/ (sieve output), fin/ (helper extraction; pool files are symlinks), sub/ (full pool gzipped, P1, P2, runs a1/b2, merge M).
- Cost: about 10 CPU-min, <= 3 processes, all foreground under timeout.
