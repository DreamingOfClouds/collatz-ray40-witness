# Gate-16 ray k24, Shield-sieved, at the ORIGINAL price (e = 30): CLOSED on every Shield point (agent SR2). Computational; not landed.

Ray B(t) = A + S t, A = 2366899515154, S = 7044820107264 = 2^30 3^8 (gate u = 165393231634 + 2^24 3^8 u, u = 20 + 64t). Chart class: A = 280260370, S = 0 mod 18345885696.
Shield superset (sieve/RESULT.md, ../../../sieve/hull_k24.tsv): 105 2-adic cylinders (depth <= 20) and one whole class t = 25 mod 27.

**Total: 10,556 leaves (9,865 chain leaves + 691 off leaves).** The unsieved whole-ray forest had 333,538.

| part | chain leaves | off leaves | hops | max depth | max chain | used helpers |
|---|---|---|---|---|---|---|
| 2-adic (t mod 27 != 25) | 5,050 | 691 | 39,218 | 26 (off <= 20) | 41 | 10,105 (I 10,052 / D 53) |
| sub-ray t = 25 + 27 s | 4,815 | 0 | 29,960 | 18 | 27 | 7,409 (I 7,368 / D 41) |

Recipe and tools are those of ../../k21/sieved and ../../k22/sieved (agent SR), plus one re-index step (bin/reidx.py) for the 2-adic pool.

## 1. Sieved 2-adic forest (2adic/): statement for Q(t) = Shield(B t) and t mod 27 != 25
- Source: the whole-ray forest ../../../sieve2k/a (agent RK; fx4 wit on the FULL gen pool, 333,538 leaves, closed, all chains verified; ghrepo/k24-gate-ray). Its (A, S) in manifest.json equal the above.
- Built by bin/sievef.py: keep a chain leaf iff its cylinder meets the hull (5,050); replace every maximal subtree of non-meeting leaves by one off leaf (691, depth <= 20; SS's minimal off-hull tiling has 931).
  - Anchor: leaves_sieved.txt sha256 1e105fa16e7b276cdcff16c47b506697f1d3e8f3d09d286a840860d1b72ce5e5 matches the 8-hex prefix "1e105fa1…" quoted for mali's 105-class k24 leaf file in sieve2k/RESULT.md. Used helpers 10,105 against mali's 10,135.
- **Pool change (re-index).** The source wit indexes the full gen pool (1,084,992 labels, 358,520 comps). For encoding size, the pool was pruned to the 4,875 full components used by the sieved wit (prune.py keeps whole components): Ps = 23,698 helpers, 25,508 labels (2adic/labels_Ps.txt.gz, sha c8173b5b12261cfeb2f4b57fa74b3d64ecef52c4eaf98386adb280d9805dc51b). bin/reidx.py rewrote label and comp indices by (a, k). All checks below were run from scratch on the re-indexed wit against Ps; the full-pool copy is in f_full/, fin_full/ (it also passed FULL verify, 39,218 hops, and recheck, 0 failures).
- Files: leaves_sieved.txt; wit_sieved.txt.gz (Ps indices); off.tsv; used_helpers.tsv; sieve.json; hull_k24.tsv; labels_Ps.txt.gz; pool_Ps.json; verify_full.log; recheck.log.
- Checks:
  - **Off leaves.** bin/chk_sieved.py brute-forces prefix compatibility of every off leaf against every hull cylinder: none is compatible. The only 3-adic row, t = 25 mod 27, meets every 2-adic cylinder, so off leaves are off only on t mod 27 != 25.
  - **Tiling.** Chain + off leaves are prefix-free with exact Kraft sum 1. **Wit.** L lines equal leaves_sieved.
  - **FULL verify** (bin/verify.py vs Ps): 5,050 leaves, 39,218 hops, 0 failures.
  - **Used helpers.** finish.py (NOEMIT, fin/, Ps) gives 10,105, byte-identical to the full-pool extraction (fin_full/); recheck.py re-priced (e = 30) and receipt-matched all: 0 failures.

## 2. Sub-ray t = 25 + 27 s (subray/): B'(s) = A' + S' s, A' = A + 25 S = 178487402196754, S' = 27 S = 190210142896128
- **The sieve is vacuous here.** The hull's 3-adic row (donor replace729_10) has no 2-adic condition; forms.py: 3000/3000 of s < 3000 are Shield. Whole sub-ray built, no off leaves.
- **Pool.** The full gen pool for (A', S') is ../../../sieve2k/b (gen dg=0, umax=99; 976,686 helpers, 1,277,361 labels; its A, S equal A', S'), where RK's fx4 forest closed (4,815 leaves, = mali's). P2 = prune(every full component used by that fx4 wit, mkr14.py) = 22,864 helpers, 22,723 labels, 3,149 comps (sha 8e89afa8971ca68ae2ef1e981791fb5cc2163fb0567f2c9e9ab68e6cb9f8c101).
- **Forest.** fx2m mwit 47 on P2 via rnd.py, all 64 cylinders mod 64 (sub/b2): all finished, missing 0. merge2 (DFS order, disjointness, exact tiling, chain endpoints): **4,815 leaves**, max depth 18, max chain 27.
- **Control.** leaves_rd.txt is byte-identical to sieve2k/b/leaves_rd.txt (sha d3913b1d…, = mali's); used_helpers.tsv is byte-identical to sieve2k/b's.
- **Checks:** FULL verify every leaf, 29,960 hops, 0 failures; 7,409 used helpers re-priced against (A', S') at e = 30 and receipt-matched, 0 failures (chart class asserted); chk_sieved tiling (Kraft = 1) OK.
- **Price.** A' = 280260370 and S' = 0 mod 18345885696: chart class preserved, shield_priceAt applies.
- Files: leaves_rd.txt, wit.txt.gz, labels_P2.txt, pool_P2.json, used_helpers.tsv, rd.tsv, merge.json, spec.txt, verify_full.log, recheck.log.

## 3. Coverage (sketch)
As in ../../k22/sieved/README.md section 3, with r* = 25.
- **Premises not checked here:** hull_sound (SS; numeric only, Lean pending) and the Lean consumers (supports_of_edges_sieved for off roots, case split on R % 27).

## Widths, for encoding
- 2-adic (Ps): pool labels 25,508 (a <= 78 bits, k <= 50, comps 4,875); used labels 11,228 (a <= 69 bits, k <= 44, comp index <= 4,874); used helpers 10,105 (X <= 72 bits, Y <= 73 bits); leaf residues < 2^26, depth <= 26; chains <= 41 hops.
- sub-ray: pool labels 22,723 (a <= 86 bits, k <= 54, comps 3,149); used labels 7,841 (a <= 73 bits, k <= 46, comp index <= 3,148); used helpers 7,409 (X <= 78 bits, Y <= 78 bits); leaf residues < 2^18, depth <= 18; chains <= 27 hops.

## Other
- negctl.log (bin/negctl_sr.sh, on the Ps package): positives pass; 7 controls all reject.
- Hashes (uncompressed) in counts.json; SHA256SUMS for files as stored. Every file <= 90 MB.
- Work dirs: f/, fin/ (Ps), f_full/, fin_full/ (full pool, symlinks), Ps/, sub/ (full -> sieve2k/b symlink, P2, run b2, merge M).
- Cost: under 2 CPU-min for k24, all foreground under timeout.
