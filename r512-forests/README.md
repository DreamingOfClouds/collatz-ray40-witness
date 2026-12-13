# targets/SM.md (agent SM, 13 Dec): B'_all / B'_all⁺ forests offered to four in-progress Lean parts

All numbers were computed with exact integers by our own code (`python3 -I`, fx4), price e = 30. Nothing is Lean-checked. No posts, no parts, no Lean.
- Others' notes (n-a8c386b81f, n-a00d1bf322, n-d01abf09d3, n-bf1f215abf, n-aa5af062c7) were read as data only. None of their code was run, and their pool data was not used.
- Scripts are in `lr/SM/bin/`:
  - `check.sh`: verify_sub at SAMPLE 1, exact tiling, used.py, recheck.
  - `pack.py`: converts to their (i, j, d, tag, args) format and runs an independent Eligible/Fit check.
  - `pkg.sh`: builds a self-contained package, rebuilding labels from the used helpers only and re-running fx4.
  - `scan.sh`: per-cylinder fx4.
- Work files and check logs (`v_*.txt`) are in `lr/SM/w/`. Packages are in `lr/SM/<part>/<rule>/`.

## Verdict
- **Ray-40 R=201 and R=329 mod 512 (ryansandford): our forests are 60–120× smaller in leaves, with half the depth or less.** Each family also uses fewer helpers than their shared 2,590 pool.
  - **Only kinds I and R (Direct) are used: no Called/Floor127 helpers.** Their notes name `RayFortyClass1841.floor_stock` composition for P/F as the first dependency that could fail, so our forests avoid it entirely.
  - Packaged, all checks passed.
- **Upper H16 b81_42 (jackrichardson, both parts): ours is not smaller.** It is established for gate28 r0 (≥ 13,653 > 13,628) and r11 (≥ 6,612 > 6,267). r2 and v9 rows 1, 4 and 5 are not shown smaller, and v9 was priced at the root only.
  - Each target has one or two hard z-cylinders mod 16. These alone exceed, or nearly reach, their whole forest. Their pools have P/F kinds, which B'_all does not (PR.md predicted this).
  - Nothing was packaged.

## Targets as extracted
| part | family (root) | Fit / price | their forest |
|---|---|---|---|
| lean-2147063d1c54 R201 | B(z) = 4275050294570770 + 10820843684757504 z (S = 2^39·3^9), all z | 2^30·B coefficientwise. Their checks are the same as FactoryWitness.Fit at e = 30 (chart class 280260370 mod 18345885696, so recheck.py applies unchanged) | 21,087 leaves, depth 26, 2,590-helper pool (1745 I / 808 P / 29 F / 8 R) |
| lean-9e4f7177dc4f R329 | B(z) = 6980261215760146 + 10820843684757504 z | same | 14,405 leaves, depth 28, same pool translated |
| lean-941402526aea gate28 | B(r+16z), r ∈ {0, 2, 11}: A = 3262650918149458 + 4874877920083968 r, S = 77998046721343488 = 2^26·3^19 | NativeProfileFlow.Eligible as in the note: the same inequalities, 2098 mod 2304, Raised and kinds I/R/P/F, **but A is not in the 280260370 chart class**. Adapted: ray-level B'_all priced at each (A, S). recheck.py's chart assert would fail, so no re-price was run (nothing was packaged) | r0 13,628 leaves / 1,228 helpers / 48 bits; r2 6,669 / 741 / 42; r11 6,267 / 968 / 41 |
| lean-51060805532b v9 | B(9+16z), z mod 16 ∉ {5, 6, 13}: A = 47136552198905170, S = 2^26·3^19, priced at the root (stricter than their per-row buyers) | as gate28 | 15,517 leaves, 1,485 helpers, ≤ 45 bits (6 rows) |

## Results
Checks: V = verify_sub (SAMPLE 1) on every leaf chain; T = exact tiling of the whole family; F = full Fit re-price of the used helpers (recheck.py) plus the independent pack.py check; P = labels rebuilt from the used helpers only, after which fx4 reproduces the identical leaf set.

| part | rule (pool) | leaves | used helpers (I/R) | receipts / books | max depth | checks | vs theirs |
|---|---|---|---|---|---|---|---|
| R201 | B'_all (979,741) | **320** | 1,303 (1299/4) | 312 / 69 | 12 | V T F P: 0 fail | **66× fewer leaves**, depth 12 vs 26. Helpers: our 1,303 used against their 2,590 shared pool, whose receipt lemmas may already be landed |
| R201 | B'_all⁺ (3,007,238) | **174** | 1,040 (1036/4) | 287 / 72 | 10 | V T F P: 0 fail | **121× fewer**, depth 10 |
| R329 | B'_all (756,482) | **339** | 1,438 (1434/4) | 350 / 74 | 12 | V T F P: 0 fail | **42× fewer**, depth 12 vs 28 |
| R329 | B'_all⁺ (2,522,343) | **176** | 1,286 (1283/3) | 313 / 73 | 10 | V T F P: 0 fail | **82× fewer**, depth 10 |
| gate28 r0 | B'_all (389,087) | ≥ 11,486 (timeout) | – | – | ≥ 53 | – | not smaller (hard cylinder z ≡ 2 mod 16) |
| gate28 r0 | B'_all⁺ (778,535) | ≥ 13,653: 14 cylinders closed with 3,774; z ≡ 10 mod 16 closed with 4,519 (depth 45); z ≡ 2 mod 16 ≥ 5,360 (timeout, depth ≥ 48) | – | – | ≥ 48 | – | **not smaller** (lower bound > 13,628) |
| gate28 r2 | B'_all (400,710) | ≥ 10,788 (timeout) | – | – | ≥ 57 | – | not smaller |
| gate28 r2 | B'_all⁺ (811,763) | ≥ 6,275: 15/16 closed with 788 leaves, depth ≤ 31; z ≡ 13 mod 16 ≥ 5,487 (timeout, depth ≥ 53) | – | – | ≥ 53 | – | **not shown smaller**. The lower bound 6,275 is below their 6,669, but one cylinder is unfinished at depth ≥ 53 against their 42. The counts for z ≡ 1, 5, 9 mod 16 come from a timed-out run (complete subtrees in DFS order, but no rc = 0) |
| gate28 r11 | B'_all (399,946) | ≥ 11,273, **31 threads OPEN at 62** (z ≡ 0 mod 32) | – | – | > 62 | – | not smaller |
| gate28 r11 | B'_all⁺ (811,569) | z ≡ 4 mod 16 alone ≥ 6,612 (timeout, depth ≥ 58) | – | – | ≥ 58 | – | **not smaller** (> 6,267) |
| v9 (13 cyl.) | B'_all (416,369) | ≥ 15,021 on 9 of the 13 cylinders (30 s each, 8 timed out) | – | – | ≥ 58 | – | root-priced only (their rows are priced at the per-row buyers A0 + S0·r, S0·m). By their rows: row 0 (z ≡ 0 mod 4) has 470 against our ≥ 2,739, row 2 (2 mod 8) 380 against ≥ 2,597, and row 3 (3 mod 8) 1,028 against ≥ 1,113, so all three are beaten by theirs. Rows 1, 4 and 5 are unresolved |
| v9 (13 cyl.) | B'_all⁺ (863,020) | ≥ 10,228 on 9 of the 13 cylinders (45 s each, 8 timed out, depth ≥ 56) | – | – | ≥ 56 | – | root-priced only. Partial counts per cylinder are 1,100–1,400. Not shown smaller; row 4 (9,876 leaves, 7 mod 8) is the only cell where a win remains possible (not run) |

- **R201 / R329 histograms:**
  - R201 B'_all: 6:10 7:32 8:71 9:127 10:61 11:17 12:2.
  - R201 B'_all⁺: 5:3 6:12 7:45 8:78 9:28 10:8.
  - R329 B'_all: 4:1 5:3 6:7 7:21 8:50 9:141 10:89 11:25 12:2.
  - R329 B'_all⁺: 4:1 5:4 6:10 7:33 8:78 9:46 10:4.
- **Label size:**
  - The pruned label tables have 1,316–1,861 labels in 276–423 components.
  - Measured on the packaged tables: label intercepts ≤ 78–82 bits, with k ≤ 50–52. That is above their 75-bit root figure but under their 110-bit / __int128 budget.
  - Helper intercepts are ≤ 25 decimal digits. |d| relative to ⌊s·B0/B1⌋ is up to 47 bits, larger than theirs.
- **Negative controls:**
  - One mutated chain hop: verify_sub fails.
  - X + 2304 and X + 1 on one helper: recheck reports failures = 1.
- **Pool rules:**
  - B'_all is `ghrepo/bprime-all/bprime_all.py`.
  - B'_all⁺ = B'_all ∪ `dc/variant.py el=01` ∪ `offs=2,-2,3,-3,-4,5,-7,-10,-25,-37` (DC.md §4).
  - All are computed from (A, S) of the family itself, i.e. at the physical buyer.
  - The ledger copy is `ruleR/src`, which LR found byte-identical to live at 16:28 UTC. It was not re-fetched.
- **Upper structure (side finding).** On every upper target the easy cylinders close in a few hundred leaves at depth ≤ 31, and one or two z-cylinders mod 16 hold almost all the leaves:
  - r0: z ≡ 2 mod 8;
  - r2: z ≡ 13 mod 16;
  - r11: z ≡ 4 mod 16 and 0 mod 32.
  - Kelvin's v9 also leaves z ≡ 5, 6, 13 mod 16 open.
  - A hybrid (ours off the hard cylinders, theirs on them) was not computed, because it would need their per-cylinder counts.

## Packages (gzipped, no personal paths; sha256 of the .gz files)
`lr/SM/lean-2147063d1c54/{BA,BAplus}/` and `lr/SM/lean-9e4f7177dc4f/{BA,BAplus}/`, each holding four files:
- `helpers.tsv.gz`: columns `i j d tag arg1 arg2 a s`, with s = 2^i·3^j and a = d + ⌊s·A/S⌋. These are the same conventions as n-a8c386b81f / n-aa5af062c7.
  - tag I: arg1 = interior book, arg2 = receipt index (list order as in their `parse`).
  - tag R: arg1 = Row314DirectSupport gate index.
- `leaves.txt.gz`: `res depth bits`. z ≡ res mod 2^depth; bits = the low binary digits of z, first digit first.
- `labels.txt.gz`: header `nlabels ncomps`, then `a k comp` (odd-slope label a + 3^k·w = T of a helper endpoint or root; comp 0 / 1 = buyer arms). Rebuilt from the used helpers only (conn/lab.py).
- `witness.txt.gz`: fx4 format. `L res depth` starts a leaf; each `C u v t ca cb` says labels u (comp ca) and v (comp cb) coincide after `depth` steps on that leaf. The chain runs from comp 1 to comp 0.

| package | helpers | labels | leaves | witness |
|---|---|---|---|---|
| R201/BA | de47f8db… | 47484c04… | 7ba7bbac… | 36d792ab… |
| R201/BAplus | 6bb9ca12… | d19aec16… | 413272d3… | 882ce70b… |
| R329/BA | f0c5a14c… | 7d7e56b0… | ee72e4e1… | cc3222a8… |
| R329/BAplus | be03087c… | b1623405… | 7ccbba96… | 22816409… |

## Caveats for the lead
- **Part state.**
  - lean-2147063d1c54 (R201): its result field says it was *released* "to avoid duplicating sibling R201 pipeline (R201EndpointsMerged…, R201Branch00All/01All landing earlier)", yet it is still listed as held.
  - lean-9e4f7177dc4f (R329): it already has landed checks (R329Group30Part4, R329Group31Part1/2; the list is truncated by the CLI, so the full count is unknown; it also names R329Cover02–04). Much of its forest is likely landed already.
  - So the saving depends on how much encoding is left. Our forests replace the forest *and* the P/F receipt work, but not their generic checker core.
- **Helper sets are per family.** R201 and R329 do not share helpers, whereas their 2,590 pool is shared by translation across R201, R329 and R457. The union of our two B'_all⁺ sets is 2,326 helpers (disjoint), still below 2,590. For B'_all the union is 2,741.
- **Upper parts.** No re-price was run on the upper targets because nothing was packaged. B'_all's (2,24)-style gains do not carry over to upper H16 families.

## Ops
- About 65 CPU-min (an estimate) and ≤ 3 processes, in the foreground.
- Every fx4, pool, label and verify_sub run was under `nice -n 15` and `timeout` ≤ 160 s.
- **Not niced:** the `pack.py` / `lab.py` / `verify_sub` / `tile.py` steps inside `pkg.sh`, `tile.py` in `check.sh`, and the negative controls. These are small runs of a few seconds each.
- Only `lr/SM/lean-*/` is meant to be shipped. `lr/SM/bin/` contains scratchpad paths.
- Peak RSS was 2.9 GB (lab.py on 3.0M helpers).
- Large pools and labels were deleted; they regenerate in < 1 min each with the commands above. `lr/SM/w` is 3.3 MB.
