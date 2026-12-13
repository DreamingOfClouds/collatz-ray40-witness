# Gate-16 ray k=23, whole-ray forest at the ORIGINAL price (e=30): CLOSED, all of Z_2 (agent GR6). Computational; not landed.

Buyer: B(t) = 605694488338 + 2^29*3^8*t = 605694488338 + 3522410053632 t (A,S = remap/fams.fam(23), index 4+32t).

- **Result:** 4,641,397 leaves, max depth 47, max chain 42 hops, 0 open cylinders, R_47 = 0 (rd.tsv). merge3 exact tiling of Z_2
  (global DFS order, pairwise disjointness, exact measure sum), no OPENFILE.
- **Pools** (all prune.py subsets of the full gen pool remap/k23, nested P4 ⊂ P5 ⊂ P6; merge re-indexes by (a,k) to P6):
  - r1 (240 seeds, GR3) -> P1; r2 979 / r3 571 / r4 826 full-pool dst chains on uniform points OPEN@24/25 on the previous pool -> P4 (39,004 labels).
  - r5: 530 full-pool dst chains, one point inside a missing residue per class mod 2^28 of the 33,366 bush residues -> P5.
  - r6: 8 chains on the last 4 residues -> P6 (44,032 helpers, 45,291 labels, 7,528 comps).
- **Forest:** fx2m mwit 47 via bin/rnd.py, 3 processes, timeouts <= 535 s; killed-run prefixes reused via cut.py.
  - Round 1 (P4, 256 classes mod 256): 2.04M leaves, 34% of Z_2. Round 2 (P4, U blocks): +1.99M, to 88.5%. Round 3 (P4): +0.58M, all traversed.
  - Rounds 1-3 left 33,366 residues missing at depth 43-47 (measure 3.8e-10, 530 classes mod 2^28). On P5 33,362 close
    (one leaf each), the remaining 4 close on P6.
- **Checks:**
  - verify_subz (verify_sub semantics) on EVERY leaf against P6 labels: 3 workers, 4,641,397 leaves, 30,066,651 hops, 0 failures (verify_full.log).
  - finishz (NOEMIT): 29,760 used helpers (I 29,658 / D 102); recheck.py re-priced them (e=30) and receipt-matched them: 0 failures.
  - Negative controls: one-hop corruption -> verify_subz AssertionError; one-helper corruption (X+2304) -> recheck 1 failure, rc 1 (k23/neg).
- **Files:** manifest.json, merge.json, rd.tsv, spec_all.txt (replayable: run dirs k23/g1/a1..a3, k23/g2/b1..b2 kept), pool_P6.json,
  labels_P6.txt.gz, leaves_rd.txt.gz, used_helpers.tsv, verify_full.log, bin_k23/ (gz-I/O copies of merge3/verify_sub/finish, drv with NP=3),
  wit_P6.txt.gz.part_aa..ac (<= 90,000,000 bytes each; `cat wit_P6.txt.gz.part_* | gunzip`).
- **SHA-256 (uncompressed):** sha_uncompressed.txt; stored-file hashes in ../SHA256SUMS_k23pkg.
- Note: the whole ray subsumes the Shield-sieve sub-ray t ≡ 10 mod 27 and all off-superset mass; no sieve is needed for k23.
- Cost: about 110 CPU-min, <= 3 compute processes.
