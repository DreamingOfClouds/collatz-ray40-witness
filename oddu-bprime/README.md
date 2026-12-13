# targets/LR.md (agent LR, 13 Dec): B'_all on live, unsupported chart-class families

All numbers are Computed: exact integers, our own code (`python3 -I`), price e = 30. Nothing is Lean-checked. No posts, no parts, no Lean submissions.
Others' notes (n-550434be40, n-fd68fab534, n-4def8eb14c, n-d5d67b10a3) were read as data only. None of their code was run.
Work dir: `collatz/lr/` (scripts `cyl.sh`, `tile.py`, `used.py`; data in `lr/ODDU/`, gzipped).

## TL;DR
- **Strict skip rule: no clean candidate exists.**
  - Every odd-u class is partly under open, unheld Lean parts from tcejvan19 and ryansandford. Their depth-≤25 menus claim 43.9–60.1% of the odd-u Shield mass in total.
  - The six whole-class wins added after the first 347 (347 → 353, n-d5d67b10a3) are **not identified**.
  - The pick below is the best candidate *if the overlap is accepted*.
- **The only chart-class family still unsupported and not ours is the odd-u branch of gate b6561_3297[16]**, i.e. B(t) = 275468545810 + 220150628352·t = gate(1+2t), the (2,19) branch.
  - Inside the chart class, Source ⇒ requested, i.e. gate u with CheapSix(header u). This is the landed `Row314NeighbourShield.source_request : Source h → parent h % 18345885696 = 280260370 → requested (parent h)`, where `requested b := ∃ u, b = gate u ∧ CheapSix (header u)`.
  - The gate splits into odd-u, k20 to k24 and axis40. k20 to k24 and axis40 are skipped as ours.
  - Its Shield set is exactly the 865 two-adic hull cylinders (ghrepo/sieve/hull_oddu.tsv), with mass 0.948% of odd t.
- **B'_all closes 8 whole hull cylinders: 60,088 leaves, 36.05% of the odd-u Shield mass.** That is 917,504 of 2,545,257 units of 2^-29.
  - Every leaf chain was verified (verify_sub), every tiling is exact, and every used helper was re-priced with the full Fit (recheck.py): 0 failures.
- **Top pick: cylinder t ≡ 125 mod 2^11, i.e. gate t ≡ 251 mod 4096, B(R) = 27794297089810 + 450868486864896·R.**
  - Forest: 4,787 leaves, max depth 29, 5,483 used helpers, 5.15% of the odd Shield mass.
  - This is the best mass per leaf of everything run, and about half the size of the landed k24 module (10,105 helpers).
  - The pruned table fits the frozen shard format: 8,566 labels (< 16384), 3,083 components (< 4096), labels ≤ 69 bits, k ≤ 43.
  - **Rank impact is through the direct pay route** (WALL.md §2: support plus invariance takes the cylinder off the Remaining frontier).
  - The literal wall (¬Live) has **no** contact helper at i ≤ v2(S′), j ≤ 6 on any of the 8 cylinders (`lr/wall.py`). The line-nine control finds the known helper 55026001279 + 125524238436m.
- **Contested area.** Every big odd-u class is *partially* claimed by open, unheld Lean parts from ryansandford and tcejvan19, through depth-≤25 sub-leaf menus (see §4). No part claims a whole cylinder; t ≡ 591 mod 1024 is the heavily contested one.
  - A whole-cylinder support is therefore new as a statement, but it overlaps their sub-leaf coverage by an unknown per-class amount.

## 1. Candidates and liveness
- **Ledger.** The B'_all catalogue files (Row314InteriorBooks00/01, Row314JointInteriorCore, Row314DirectSupport) in ruleR/src are **byte-identical** to the live ledger (sha256 equal to `/api/files`, fetched 16:28 UTC).
- **New landings checked.** GateShieldHull covers k20 to k24 only. Row314SourceEmptinessIff and WalletSourceEmptiness are global iffs and remove nothing. WalletFullBinary's buyer 4130631442 + 9663676416w is not in the chart class. Row314K18Closed and Row314Ray40AxisClosed are not the odd-u branch.
  - There is no landed odd-u or gate-16 support module.
  - A name scan of all 9,975 ledger paths for gate16 / k19 / odd turned up only OddUnitDensityBridge and OddUnitParents, both unrelated.
  - Row314RelayOdd contains 110075314176 only as the slope of a relay helper (101666481493 + 110075314176t), not the gate.
- **Rank.** The odd-u branch is under `Row314Ray40ThreeGates.Remaining`, off ray 40 (`Ray40AllTOffRay.RemainingOffRay`).
- **Live check.** `targets/livetest.py` (validity mirror shield_super | r2_tight, then exactmirror sharp cut) on each cylinder family gives **200/200 Shield, 0 cut, 0 R2** for all 21 cylinders tested.
  - The mirror data (r1pay/bite pkl) is the 11-Dec snapshot and was **not refreshed**. It is a superset test.
- **Open parts.** The live open/held parts list was fetched once: 810 parts.
- **Sanity check.** The cylinder t ≡ 295 mod 512 maps to A' = 65219903909650, S' = 112717121716224. This equals `lean-e7d5f2a0e317`'s D(591+1024u), so the mapping is right.

## 2. B'_all on the odd-u ray (one pool for all cylinders; ray-level Fit is stricter than per-cylinder Fit)
- **Pool.** 276,695 helpers on 641 slopes (sha256 of BA.tsv 7aad7e2f…). Labels: 386,431 in 132,258 components.
- **ds over 120 hull points** (hullpts seed 19, cap 64): max 29, median 24, log2 E[2^d] = 25.0, 0 OPEN.
  - So the whole hull would need about 0.0095·2^25 ≈ 3·10^5 leaves. That is not one module.
- **Stratified ds**, 8 points on each of the 29 heaviest cylinders (85% of the mass): per-cylinder ds max 23 to 30.
  - Estimated leaves per cylinder range from 2^8.5 to 2^15.9.
  - The forests below came out 0.6 to 2.0 times the estimate.

| cylinder (t mod 2^a) | gate t | A' | S' | mass (% of odd Shield) | ds max (8 pts) | forest | leaves | max depth | used helpers (I/D) | re-price |
|---|---|---|---|---|---|---|---|---|---|---|
| **125 / 2^11** | 251 mod 2^12 | 27794297089810 | 450868486864896 | **5.150** | 25 | **CLOSED** | **4,787** | 29 | 5,483 (5447/36) | 0 fail |
| 898 / 2^10 | 1797 mod 2^11 | 197970732805906 | 225434243432448 | 10.299 | 27 | CLOSED (8 runs mod 2^13) | 16,406 | 33 | 12,017 (11910/107) | 0 fail |
| 820 / 2^10 | 1641 mod 2^11 | 180798983794450 | 225434243432448 | 10.299 | 26 | CLOSED (8 runs mod 2^13) | 23,233 | 41 | 15,334 (15210/124) | 0 fail |
| 349 / 2^12 | 699 mod 2^13 | 77108037840658 | 901736973729792 | 2.575 | 24 | CLOSED | 3,783 | 31 | 5,842 | 0 fail |
| 2336 / 2^12 | 4673 mod 2^13 | 514547336376082 | 901736973729792 | 2.575 | 24 | CLOSED | 3,930 | 30 | 6,290 | 0 fail |
| 1411 / 2^12 | 2823 mod 2^13 | 310908005150482 | 901736973729792 | 2.575 | 25 | CLOSED | 3,730 | 29 | 5,299 | 0 fail |
| 3 / 2^13 | 7 mod 2^14 | 935920430866 | 1803473947459584 | 1.287 | 25 | CLOSED | 1,689 | 28 | 3,999 | 0 fail |
| 7055 / 2^13 | 14111 mod 2^14 | 1553438151569170 | 1803473947459584 | 1.287 | 25 | CLOSED | 2,530 | 31 | 5,202 | 0 fail |
| 703 / 2^11 | 1407 mod 2^12 | | | 5.150 | 25 | not closed: both halves mod 2^12 timed out at 170 s, ≥7.7k leaves each | ≥15k | | | |
| 295 / 2^9 | **591 mod 2^10** | 65219903909650 | 112717121716224 | 20.6 | 26 | not run (contested, est. ≥2^16) | | | | |
| other 19 of the heavy 29 | | | | 0.6–2.6 each | 23–30 | not run (est. 2^8.5–2^14.3) | | | | |

- **Union over the 8 closed cylinders:** 60,088 leaves, 27,372 distinct used helpers, 517 distinct receipts. The top pick alone uses 396 receipts from 79 books.
- **Checks.**
  - Every leaf passed `gate/bin/verify_sub.py` (SAMPLE 1). That is 39,516 hops on the top pick.
  - `lr/tile.py` checks that each cylinder's leaves are pairwise disjoint and have measure exactly 2^-a.
  - recheck negative controls (X+2304 and X+1 on one row) each give 1 failure.
- **The one deep thread.** Cylinder 4916 mod 2^13, inside 820, left t ≡ 323736548148 mod 2^40 open at LIMIT 40. A rerun on that residue at LIMIT 62 closed it with 2 leaves at depth 41, and the merged tiling is exact.
  - So "forest depth exceeds ds max by up to 7" (PR.md §4) shows up here as 41 against ds max 26.
- **Mass per leaf.** Mass is 2^(28-a) units, and leaves per 1,000 units are: 125/11: 36.5; 3/13: 51.5; 349/12: 57.7; 1411/12: 56.9; 2336/12: 60.0; 898/10: 62.6; 7055/13: 77.2; 820/10: 88.6.

## 3. Top pick: t ≡ 125 (mod 2^11) on the odd-u ray
- **Family.** B(R) = 27794297089810 + 450868486864896·R, with S' = 2^36·3^8. Equivalently gate(251 + 4096R) = D(t) with t ≡ 251 mod 4096, or ray-level B(125 + 2048R).
- **Certificate.**
  - fx4 wit at LIMIT 40 on the ray-level labels with prefix (PRE = 11, RESF = 125): rc 0, missing 0.
  - 4,787 leaves, depths 17 to 29: 17:1 19:5 20:22 21:127 22:495 23:1230 24:1530 25:941 26:336 27:85 28:13 29:2.
  - Leaf file sha256 34770e00… (uncompressed). Used helpers u_11_125.tsv sha256 d154c3d0… (uncompressed).
- **Size against the frozen formats.**
  - Measured over every node T(h) and T(9h−1) of the 5,483 used helpers: 8,566 labels in 3,083 components, ≤ 69 bits, k ≤ 43.
  - That fits the frozen shard format (< 16384 labels, < 4096 components) and the 75-bit Axis40 word. The whole pool would need 78 bits, so prune to the used set.
  - For comparison, 898/10 needs 18,470 labels, 6,453 components and 74 bits, and 820/10 needs 23,273, 7,939 and 71 bits. Both overflow the shard format, so they need the Edges-table route that k24 used.
- **Rank impact.**
  - Supports old B (old B) on this cylinder removes it from the `Source → … → Q` frontier by the direct pay route (WALL.md §2: `pay_if_original`, then two `step_iff` calls, plus invariance). The support is the content; no separate removal theorem is needed.
  - The ¬Live conclusion of the literal wall is NOT available: there is no contact helper at i ≤ v2(S′) = 36, j ≤ 6 (`lr/wall.py`, 0 hits, against a positive line-nine control). This matters only for discounted-helper use, not for removal.
  - Non-Shield points are non-Source anyway (`Ray40ChartClassSource.not_source`).
  - Net effect: 5.15% of the odd-u Shield mass leaves `RemainingOffRay`.
- **Holders.** No open or held part names this class. The only part titles with gate-16 sub-classes name 591 mod 1024 (§4).
  - The 347 whole-class wins of `lean-b5af6390494a` have total mass 22,049 units, less than this class's 131,072. So this cylinder, and every a ≤ 13 cylinder in the table, is **not** one of the 347.
  - Some depth-≤25 sub-leaves inside it may be in tcejvan19's or ryansandford's open menu parts. Their per-class lists are not published in the notes (the blob is elided), so that overlap is not quantified.

## 4. Who is on odd-u (all open and unheld unless stated)
- **ryansandford:**
  - `lean-b5af6390494a`: the 347 whole classes, 0.87% of the mass.
  - `lean-9d48ce44103c`: 13,441 sub-leaves from n-4def8eb14c, total 16.39% together with the 347.
  - `lean-d745ca497580`: the Shield predicate.
- **tcejvan19:**
  - Menus: `lean-7f4e712dc5d4` (43.9%), `lean-b41f034ad3d6` (52.9%), `lean-c5f2e6bdf3b9` (K2000: 60.1%).
  - t591-only parts: `lean-d9732f5ca70e` (444816/524288 of 591), `lean-57f0d4c6fb32`, `lean-1607d521b338`, `lean-a1c38c21f19f`, `lean-e7d5f2a0e317`, `lean-e2e3e955ff30`.
  - Think part `think-8f2d7ff88a52`: round 4, residual 32%.
- **Overlap.** All of these are depth-≤25 sub-leaf coverage from small menus (409 to 3,406 receipts), and none is landed. A B'_all whole-cylinder theorem would supersede them on its cylinder.
  - Coordinate before submitting, for example by citing which of their sub-leaves the cylinder subsumes.

## 5. Suggested Lean route (same as our k24 modules)
- **Helpers module.** `OddUWitness{Helpers,Labels,Edges,Data001,Roots}` built by the factory emitter from u_11_125 (5,483 helpers, labels pruned to the used set).
- **Theorem.** `FactoryWitness.supports_of_edges_sieved` (landed FactoryWitnessSieved), at ray level:
  - A = 275468545810, S = 220150628352 = 2^25·3^8 (v = 25);
  - Q R := Shield (A+S·R) ∧ R % 2^11 = 125;
  - roots = shard-root cylinders tiling t ≡ 125 mod 2^11, each carrying the chains of its 4,787 leaves (`ok G CS dep res D`), plus the off-cylinder complement: 11 cylinders R mod 2^k, k ≤ 11, with `off = true`, trivially ¬Q.
  - Using the per-cylinder family (A', S') with `supports_of_edges_guarded` instead also works. The ray-level labels are already verified, so prefer the ray-level form.
- **Price.** Copy `K24GateRayChartPrice` with S = 220150628352 = 12·18345885696 to get `chart`, then `Ray40ChartClassSource.shield_price` gives `BuyerPriceAt Q A S 30`.
- **Helper premise hH.** Use permits as in GateK24Deck/Ready: `Row314TablePermits.checked` over a deck covering the 396 receipts (79 books). How many new permits the existing GateK24/Axis40 decks need is **unmeasured** (k24 needed 18).
- **Statement.**
  `∀ R, Shield (B (125 + 2048 R)) → Supports old (B (125+2048R)) (old (B (125+2048R)))`, with B the odd-u ray.
- **Next ones.**
  - Measured: 349/12 needs 8,973 labels and 3,131 components; 3/13 needs 6,184 and 2,185. Both fit the shard format.
  - 1411/12, 2336/12 and 7055/13 have 5.2–6.3k helpers and are expected to fit, but this was not measured.
  - 898/10 and 820/10 need the Edges-table route (labels over 16384).

## Ops
- **CPU.** About 40 CPU-min in total (summed user time), at most 3 processes, everything under `timeout`. This includes about 10 CPU-min wasted on a zsh word-split bug: three garbled fx4 runs, killed. A further 4.3 CPU-min went on the two 703 halves that timed out.
- **Two incidents broke the foreground-only rule.**
  - The harness auto-backgrounded a ledger fetch (`principia.py` API, under timeout 200) after 120 s.
  - It auto-backgrounded the garbled fx4 batch after 180 s.
  - Both ran under timeout and were waited on or killed. After that, every run was split to stay under 170 s.
- **Disk.** lr/ODDU is 7.6 MB, all gzipped. The pool regenerates in 3 s with `ghrepo/bprime-all/bprime_all.py ruleR/src/Collatz/Community/Ledger 275468545810 220150628352`, and labels with `conn/lab.py`.

## §OU (agent OU, 13 Dec): the 19 remaining heavy cylinders and 703/2^11, all closed
Computed, exact integers, own code (`python3 -I`), price e = 30, same ray-level pool BA.tsv (sha256 7aad7e2f…, regenerated labels: 386,431 in 132,258 components, sha256 576de019…). Nothing is Lean-checked. No posts, no parts, no Lean.
The forests are ray-level (ray labels, fx4 prefix-restricted to the cylinder, helpers re-priced against the ray (A, S)), so they need no inheritance; AC Lemma 2 matters only when restating a result in child coordinates (helpers transported to (X+Yr, Y·2^d)). No fresh per-child pool was needed.

**TL;DR.** All 20 cylinders closed: 116,484 leaves, 720,896 units (28.32%). With LR's 8: **28 cylinders, 1,638,400 / 2,545,257 = 64.37% of the odd-u Shield mass** (= 81.07% of the non-591 mass 2,020,969). All 28 use 47,677 distinct helpers and 534 receipts.
- Every leaf chain passed verify_sub (SAMPLE 1). Every tiling is exact (merged children against the parent cylinder). Every used helper was re-priced with the full Fit against the ray (A, S) by recheck.py: 0 failures.
- **Open, excluding 591/2^9:** the 836 hull cylinders with a ≥ 15, i.e. 382,569 units = 15.03% of the odd-u Shield mass (none run; counts re-summed from hull_oddu.tsv: 865 rows, 2,545,257 units, 29 with a ≤ 14).
- **Skipped:** 295/2^9 (gate 591 mod 2^10), 524,288 units = 20.60%, held or open by others.

| cylinder (t mod 2^a) | gate t | A' | S' | mass (% of odd Shield) | ds max (8 pts) | forest | leaves | max depth | used helpers (I/D) | re-price |
|---|---|---|---|---|---|---|---|---|---|---|
| 703 / 2^11 | 1407 mod 2^12 | 155041360277266 | 450868486864896 | 5.150 | 25 | CLOSED (8 runs mod 2^14) | 22,091 | 38 | 16,811 (16680/131) | 0 fail |
| 470 / 2^12 | 941 mod 2^13 | 103746263871250 | 901736973729792 | 2.575 | 26 | CLOSED (4 runs mod 2^14) | 6,774 | 33 | 8,378 (8313/65) | 0 fail |
| 2130 / 2^12 | 4261 mod 2^13 | 469196306935570 | 901736973729792 | 2.575 | 25 | CLOSED | 5,795 | 31 | 7,296 (7248/48) | 0 fail |
| 2231 / 2^12 | 4463 mod 2^13 | 491431520399122 | 901736973729792 | 2.575 | 25 | CLOSED | 5,739 | 29 | 8,247 (8177/70) | 0 fail |
| 2354 / 2^12 | 4709 mod 2^13 | 518510047686418 | 901736973729792 | 2.575 | 27 | CLOSED (4 runs mod 2^14) | 5,691 | 32 | 8,229 (8171/58) | 0 fail |
| 2699 / 2^12 | 5399 mod 2^13 | 594462014467858 | 901736973729792 | 2.575 | 28 | CLOSED (4 runs mod 2^14) | 17,987 | 37 | 13,664 (13561/103) | 0 fail |
| 4774 / 2^13 | 9549 mod 2^14 | 1051274568298258 | 1803473947459584 | 1.287 | 27 | CLOSED | 4,503 | 37 | 8,676 (8627/49) | 0 fail |
| 5396 / 2^13 | 10793 mod 2^14 | 1188208259133202 | 1803473947459584 | 1.287 | 27 | CLOSED (1 run + 10 deep reruns) | 21,635 | 52 | 8,014 (7948/66) | 0 fail |
| 619 / 2^14 | 1239 mod 2^15 | 136548707495698 | 3606947894919168 | 0.644 | 23 | CLOSED | 440 | 28 | 1,340 (1331/9) | 0 fail |
| 2387 / 2^14 | 4775 mod 2^15 | 525775018422034 | 3606947894919168 | 0.644 | 24 | CLOSED | 1,116 | 28 | 3,087 (3073/14) | 0 fail |
| 4253 / 2^14 | 8507 mod 2^15 | 936576090926866 | 3606947894919168 | 0.644 | 25 | CLOSED | 875 | 30 | 2,437 (2430/7) | 0 fail |
| 5186 / 2^14 | 10373 mod 2^15 | 1141976627179282 | 3606947894919168 | 0.644 | 27 | CLOSED | 1,001 | 29 | 2,221 (2208/13) | 0 fail |
| 6119 / 2^14 | 12239 mod 2^15 | 1347377163431698 | 3606947894919168 | 0.644 | 26 | CLOSED | 2,526 | 32 | 5,501 (5472/29) | 0 fail |
| 7367 / 2^14 | 14735 mod 2^15 | 1622125147614994 | 3606947894919168 | 0.644 | 28 | CLOSED | 1,553 | 30 | 4,007 (3982/25) | 0 fail |
| 8065 / 2^14 | 16131 mod 2^15 | 1775790286204690 | 3606947894919168 | 0.644 | 26 | CLOSED | 2,502 | 31 | 5,751 (5711/40) | 0 fail |
| 9332 / 2^14 | 18665 mod 2^15 | 2054721132326674 | 3606947894919168 | 0.644 | 27 | CLOSED | 3,838 | 33 | 7,122 (7068/54) | 0 fail |
| 12654 / 2^14 | 25309 mod 2^15 | 2786061519712018 | 3606947894919168 | 0.644 | 24 | CLOSED | 967 | 28 | 2,478 (2470/8) | 0 fail |
| 14209 / 2^14 | 28419 mod 2^15 | 3128395746799378 | 3606947894919168 | 0.644 | 25 | CLOSED | 1,479 | 30 | 4,014 (3991/23) | 0 fail |
| 14831 / 2^14 | 29663 mod 2^15 | 3265329437634322 | 3606947894919168 | 0.644 | 30 | CLOSED (4 runs mod 2^16) | 7,745 | 38 | 9,091 (9047/44) | 0 fail |
| 15453 / 2^14 | 30907 mod 2^15 | 3402263128469266 | 3606947894919168 | 0.644 | 27 | CLOSED | 2,227 | 33 | 3,963 (3949/14) | 0 fail |

- **Runs.** `fx4 wit` LIMIT 48 via `lr/cyl.sh` (≤3 parallel). Run names are `a_r` of the child cylinder: 703 → 703 + 2048j mod 2^14 (j = 0..7); 470, 2354, 2699 → r + 4096j mod 2^14 (j = 0..3); 14831 → 14831 + 16384j mod 2^16 (j = 0..3).
- **The deep one.** 5396/2^13 left 10 residues OPEN at LIMIT 48 (listed in `e_13_5396.txt`); each was rerun with PRE = 48, RESF = residue, LIMIT 62 (runs `13_5396_o1..o10`) and closed with 2–8 leaves each, max depth 52. Its forest is 5.2× the ds estimate and has a long tail (≥ 400 leaves at every depth 33–42). Depth 52 against ds max 27 is the largest forest-over-ds gap seen so far (previous: 41 vs 26).
- **703.** LR's halves timed out at 170 s (their rc-124 logs `o_/e_/x_12_703`, `12_2751` are superseded by the `14_*` runs); split mod 2^14 the 8 children took 34–57 s per batch of three. The forest is 22,091 leaves (3.1× the ds estimate), max depth 38.
- **Mass per leaf** (leaves per 1,000 units): 703/11: 168.5; 2699/12: 274.5; 5396/13: 660.2; 14831/14: 472.7; the rest 26.9–234.3. Mostly lower-yield than LR's 8 (36.5–88.6).
- **Checks** (`lr/ou_check.sh R A RUN...`, output in `v_a_r.txt`): verify_sub verified = total = leaf lines for each cylinder (e.g. 190,612 hops on 703); `tile.py` exact; `used.py` then `gate/bin/recheck.py ... 275468545810 220150628352`. Shard-format fit was not measured. Indicative only: `used_components` from used.py (may not be the same count as LR's §3 figure) exceeds 4,096 for 703 (8,198), 2699 (6,611), 2231 (4,599), 470 (4,382), 2354 (4,282); 14831 has 3,590 and 4774 has 3,993.
- **Data** (`lr/ODDU/`, gzipped): `l_<run>.txt.gz` leaves, `w_<run>.txt.gz` witnesses, `u_<a>_<r>.tsv.gz` used helpers with provenance, `o_/e_/x_` fx4 stdout/stderr/rc, `v_<a>_<r>.txt` checks. BA.lab is not stored: regenerate with `python3 -I conn/lab.py BA.tsv 275468545810 220150628352 BA.lab`.
- **Ops.** About 27 CPU-min (summed user time), ≤ 3 processes, all under `timeout`. Two runs were auto-backgrounded by the harness after 180 s (the 5396/2130/2231 batch, under timeout 570, and a `caffeinate -w` wait helper); a Monitor until-loop watcher was also started and stopped (its pgrep matched itself). All finished or were stopped, and every later call was kept under 170 s wall. One self-inflicted loss: on the case-insensitive filesystem a merge file `L_14_619.txt` truncated `l_14_619.txt`; 619 was rerun (4 s) and the script now writes `ml_/mw_`.

## §OU2 (agent OU2, 13 Dec): the 836 cylinders with a ≥ 15, all closed; non-591 odd-u mass 100% closed
Computed, exact integers, own code (`python3 -I`), price e = 30, same ray-level pool BA.tsv (sha256 7aad7e2f…, labels regenerated: 386,431 in 132,258 components, sha256 576de019…). Nothing is Lean-checked. No posts, no parts, no Lean.
As in §OU, the forests are ray-level (ray labels, prefix-restricted to the cylinder, helpers re-priced against the ray (A, S)), so no per-cylinder pool and no inheritance step (AC §2) is needed.

**TL;DR.** All 836 hull cylinders with a ≥ 15 closed: **126,732 leaves, max depth 56, 382,569 units (15.03%)**. With LR's 8 and OU's 20: **864 cylinders, 2,020,969 / 2,545,257 = 79.40% of the odd-u Shield mass = 100% of the non-591 mass.** The only open hull cylinder is 295/2^9 (gate 591 mod 2^10, 20.60%), skipped as others'.
- **Checks, 0 failures.**
  - verify_sub (SAMPLE 1, 3 workers) on every leaf chain: 126,732 leaves, 965,056 hops.
  - Exact tiling of each of the 836 cylinders (`lr/ou2_tile.py`, same test as `tile.py`).
  - Full Fit re-price of the 60,707 used helpers (60,207 I / 500 D, 544 receipts) by recheck.py against the ray (A, S).
  - The stored leaf files and witness "L res d" lines pair one-to-one in order (126,732, 0 mismatches), so tiling and verify_sub cover the same leaf set.
  - Negative controls: one mutated chain hop fails verify_sub; X+2304 on one helper gives recheck failures 1.
  - Max depth 56 = LIMIT is not truncation: fx5 tests closure before the limit, and every run logged missing 0.
  - Path scan (/Users, /private, user name, scratchpad, repo_clones) over lr/ODDU (plain and gz), this section and the new scripts: 0 hits.
- **Union over all 864 closed cylinders:** 303,304 leaves, 75,679 distinct used helpers, 544 receipts.
- **No cylinder failed to close.** 0 OPEN at LIMIT 56, so no deep reruns were needed.

| a | cylinders | units | leaves | max depth |
|---|---|---|---|---|
| 15 | 15 | 122,880 | 22,836 | 38 |
| 16 | 17 | 69,632 | 11,739 | 38 |
| 17 | 36 | 73,728 | 12,896 | 40 |
| 18 | 46 | 47,104 | 21,010 | 40 |
| 19 | 51 | 26,112 | 9,586 | 45 |
| 20 | 76 | 19,456 | 7,263 | 39 |
| 21 | 79 | 10,112 | 3,124 | 40 |
| 22 | 100 | 6,400 | 7,998 | 43 |
| 23 | 114 | 3,648 | 1,785 | 40 |
| 24 | 137 | 2,192 | 27,989 | 56 |
| 25 | 162 | 1,296 | 494 | 43 |
| 26, 28 | 3 | 9 | 12 | 33 |

- **The one fat cylinder: 7679012/2^24** (16 units). It needs 23,467 leaves at depths 30–56, closing at exactly the LIMIT 56 (2 leaves at depth 56).
  - It was split into 7679012, 24456228, 41233444 mod 2^26 (7,555 / 4,709 / 4,670 leaves) and the four mod 2^28 children of 58010660.
  - It is 18.5% of all OU2 leaves for 0.0006% of the odd-u Shield mass. A depth-56 forest is the deepest seen on this ray (§OU: 52), so it is the first candidate for a different route if Lean size matters.
- **Other large ones:** 29559/15 (6,665 leaves, 4 runs mod 2^17), 3759/16 (6,350), 1201700/22 (5,510, depth 43), 64278/18 (5,196, 4 runs mod 2^20), 29446/18 (4,849). 935174/20 was split into 4 runs mod 2^22.
- **Leaves above their cylinder.** 210 leaves close at depth d < a. Example depths 11–17: the node is already joined above the cylinder prefix. Each such leaf is recorded as a fx5 leaf "res 2^d" with res = r mod 2^d, and is clipped to its run-cylinder for the tiling. The chain is verified at depth d, which covers the cylinder. No (res, d) leaf is duplicated across runs.
- **Tool.**
  - `r3x/fx5.c` is fx4 wit mode looped over a cylinder list in one process, with one label load. It has a monotonic wall cap; a cylinder still running at the cap is aborted and its partial leaves and witness are truncated.
  - Its output is byte-identical to the stored fx4 runs on 619/14 and 4253/14.
  - Driver: `lr/ou2.py` (3 fx5 processes, round-robin lists, LIMIT 56, WALL 125 s). An aborted cylinder is split 4-ways if it reached > 3,000 nodes, and requeued otherwise. 8 batches in all.
- **Not measured:** per-cylinder used-helper sets and shard-format fit. `used.py` was run once over the union, so the 60,707 helpers are the union's BFS-tree helpers. A per-cylinder Lean module needs its own `used.py` run on its batch witness subset (map in `res.tsv`).
- **Data** (`lr/ODDU/ou2/`, gzipped, 9.6 MB):
  - `l_/w_/o_/c_/e_b<k>_<p>.txt.gz` are the batch leaves, witnesses, fx5 logs, cylinder lists and stderr (empty). `res.tsv.gz` maps run-cylinder to batch.
  - `cyl_ou2.tsv.gz` gives, per hull cylinder, units, leaves, max/min depth and runs. `u_ou2.tsv.gz` holds the used helpers with provenance. `v_ou2.txt` holds the check outputs.
  - Re-check with `python3 -I lr/ou2_tile.py lr/ODDU/ou2 ghrepo/sieve/hull_oddu.tsv OUT`. BA.lab is not stored (regenerate as in §OU).
- **Ops.** About 33 CPU-min (summed user time): forests 31, checks 1. At most 3 fx5 processes, all under `nice -n 15` and `timeout`, with every call under 170 s wall. No background processes. Memory per fx5 is about 1 GB by allocation (57 levels × 386k labels × 44 B; RSS not measured).

## §OU3 (agent OU3, 13 Dec): 295/2^9 (gate 591 mod 2^10) closed; the whole odd-u branch closes at the original price
Computed, exact integers, own code (`python3 -I`), price e = 30, same ray-level pool BA.tsv (sha256 7aad7e2f…, labels regenerated: 386,431 in 132,258 components, sha256 576de019…). Nothing is Lean-checked. No posts, no parts, no Lean. None of the open 591 Lean parts (lean-d9732f5ca70e, lean-57f0d4c6fb32, lean-e7d5f2a0e317, …) was used or touched.

**TL;DR.** 295/2^9 closed: **92,158 leaves, max depth 37, 524,288 units = 100% of the 591 Shield mass (20.60% of the odd-u Shield mass).** With LR + OU + OU2: **all 865 hull cylinders closed, 2,545,257 / 2,545,257 units, 395,462 leaves, max depth 56 (OU2's 7679012/2^24).**
- **Pool.** Ray pool only. Per-child fresh pools (AC §2) were allowed but not needed. Pilot on 295/2^13: the ray pool closed it with 4,038 leaves, depth ≤ 29, in 44 s. The fresh pool B'_all(A', S') (629,395 helpers, 789,749 labels) needed 4,513 leaves, child depth ≤ 19 (= ray depth 32), in 109 s. So this is "B'_all(A, S) closes" on the ray pool, not only "adaptive B'_all closes".
- **Checks, 0 failures.**
  - verify_sub (SAMPLE 1, 3 workers) on every leaf chain: 92,158 leaves, 881,193 hops.
  - Exact tiling of 295/2^9 and of each of its 16 children mod 2^13 (`lr/ou3_tile.py`, the same test as `ou2_tile.py`). Every leaf is at depth ≥ 19, so none sits above its run-cylinder, and no leaf is duplicated.
  - Full Fit re-price (recheck.py against the ray (A, S)): union 31,614 used helpers (31,328 I / 286 D, 534 receipts in 84 books/gates), and separately each child's own used.py set (5,365–13,117 helpers each).
  - The stored leaf files and witness "L res d" lines pair one-to-one in order: 92,158 each, 0 mismatches.
  - Negative controls: one mutated chain hop makes verify_sub fail; X+2304 on one helper gives recheck failures 1.
  - No residue was OPEN at LIMIT 56, so no deep reruns were needed. Max depth 37 < LIMIT.
- **Depth histogram:** 19:1 20:9 21:80 22:441 23:2400 24:8174 25:17139 26:21975 27:17789 28:10796 29:5773 30:3244 31:1872 32:1249 33:699 34:349 35:126 36:38 37:4.

| child (t mod 2^13) | units | leaves | max depth | used helpers (I/D) | re-price | runs |
|---|---|---|---|---|---|---|
| 807 | 32,768 | **9,811** | **37** | 13,117 (13041/76) | 0 fail | 1 |
| 7975 | 32,768 | 8,783 | 36 | 10,171 (10098/73) | 0 fail | 1 |
| 5927 | 32,768 | 7,302 | 33 | 10,220 (10168/52) | 0 fail | 4 mod 2^15 |
| 5415 | 32,768 | 7,171 | 35 | 10,285 (10227/58) | 0 fail | 4 mod 2^15 |
| 4903 | 32,768 | 6,807 | 34 | 9,789 (9731/58) | 0 fail | 4 mod 2^15 |
| 3879 | 32,768 | 6,482 | 36 | 9,244 (9188/56) | 0 fail | 1 |
| 2343 | 32,768 | 5,553 | 32 | 8,512 (8460/52) | 0 fail | 1 |
| 3367 | 32,768 | 5,525 | 33 | 8,259 (8212/47) | 0 fail | 1 |
| 4391 | 32,768 | 5,297 | 31 | 8,352 (8301/51) | 0 fail | 1 |
| 6951 | 32,768 | 5,263 | 35 | 8,046 (7992/54) | 0 fail | 1 |
| 6439 | 32,768 | 4,995 | 31 | 8,135 (8084/51) | 0 fail | 1 |
| 7463 | 32,768 | 4,543 | 32 | 7,623 (7581/42) | 0 fail | 1 |
| 295 | 32,768 | 4,038 | 29 | 7,137 (7092/45) | 0 fail | 1 (pilot) |
| 1831 | 32,768 | 3,912 | 32 | 6,682 (6644/38) | 0 fail | 1 |
| 2855 | 32,768 | 3,775 | 34 | 6,459 (6423/36) | 0 fail | 1 |
| 1319 | 32,768 | 2,901 | 36 | 5,365 (5331/34) | 0 fail | 1 |

- **Hardest children.**
  - 807/2^13 is the largest at 9,811 leaves, 119 s in one fx5 run. It holds all 4 depth-37 leaves (t ≡ 54104269607, 122823746343, 37964587815, 106684064551 mod 2^37) and 28 of the 38 depth-36 leaves.
  - The other depth-36 leaves are in 3879 (6), 1319 (2) and 7975 (2).
  - Depth 37 against LR's 8-point ds max of 26 is a forest-over-ds gap of 11 (§OU: 52 vs 27; §OU2: 56 at a = 24). Leaves per 1,000 units: 175.8 for the whole cylinder, against 168.5 for 703/2^11, so it is not anomalous.
- **Precise statement (Computed; not Lean-checked).** Let B(t) = 275468545810 + 220150628352·t be the odd-u branch of gate b6561_3297[16].
  - Hull premise: Shield(B t) ⇒ t lies in one of the 865 cylinders of ghrepo/sieve/hull_oddu.tsv. That file is a superset hull with no 3-adic rows, and we did not re-derive it.
  - Each of the 865 cylinders is exactly tiled (the other 864 rest on the §LR, §OU and §OU2 records and were not re-run here) by fx4/fx5 leaves of the single ray pool B'_all(275468545810, 220150628352) (BA.tsv). Every leaf chain passes verify_sub, and every used helper passes the full Fit at e = 30 against the ray (A, S) with a matched catalogue receipt.
  - Hence, assuming H_sound (AC §0: FactoryWitness soundness for Fit-priced helpers, as already used for k24), ∀ t, Shield(B t) → Supports old (B t) (old (B t)).
  - So the whole odd-u branch leaves `Remaining` by the direct pay route (§3) at the original price, with no fresh or adaptive pools.
  - Lean-size caveat: per-child used sets of 5.4k–13.1k helpers with 2.7k–5.7k used components (indicative `used.py` counts, as in §OU). Most children exceed the 4,096-component shard format and need the Edges-table route.
- **Union over all 865 cylinders:** 395,462 leaves. 79,901 distinct used helpers (the union of the per-run used.py sets, not a canonical minimum) and 544 receipts. OU3's 534 receipts all lie within OU2's 544.
- **Tool.** `lr/ou3.py` is `ou2.py` with the queue set to the 16 children mod 2^13 (temp dir lr/OU3tmp). Its parameters were LIMIT 56 and WALL 125/140 s, with up to 3 fx5 processes per batch, in 6 batches (b0 is the pilot).
  - Three children (4903, 5415, 5927) hit the wall with more than 3,000 nodes and were split 4 ways mod 2^15 (999–2,375 leaves each). 2343 was aborted at 1,312 nodes, requeued, and closed in one run.
- **Data** (`lr/ODDU/ou3/`, gzipped, 11 MB):
  - `l_/w_/o_/c_/e_b<k>_<p>.txt.gz` are the batch leaves, witnesses, fx5 logs, cylinder lists and stderr (empty). `res.tsv.gz` maps run-cylinder to batch, and `batches.txt.gz` lists the batches.
  - `cyl_ou3.tsv.gz` gives, per cylinder (295/9 and the 16 children), units, leaves, max/min depth and runs.
  - `u_ou3.tsv.gz` is the union's used helpers with provenance, and `u_13_<r>.tsv.gz` holds each child's own set.
  - `v_ou3.txt` holds all check outputs, including the negative controls and the fresh-pool pilot. `o_pilot_fresh_13_295.txt.gz` is the pilot's fx5 log; the fresh pool itself is regenerable with `bprime_all.py` at (A', S') = (65219903909650, 1803473947459584).
  - Re-check with `python3 -I lr/ou3_tile.py lr/ODDU/ou3 ghrepo/sieve/hull_oddu.tsv OUT`. This was run on the stored gz copy and its output is identical to the temp-dir run. The concatenated stored witnesses and leaves hash equal to the checked merges (sha256 d0c08638… and c7191017…). BA.lab is not stored (regenerate as in §OU).
- **Path scan** (home and tmp path prefixes, user name, scratch and clone dir names, as in §OU2) over lr/ODDU/ou3 (plain and gz), this section, ou3.py and ou3_tile.py: 0 hits.
- **Ops.** About 31 CPU-min (summed): forests 22 (including about 4 min lost to the wall aborts), fresh-pool pilot 2.5, checks about 6 (including a wasted first per-child `used.py` pass of about 1 min). At most 3 processes, every call under 170 s wall, and no background processes.
  - All fx5, verify_sub, used.py, recheck and tiling runs were under `nice -n 15` and `timeout`.
  - **Not** under nice/timeout: the negative-control verify_sub/recheck runs on 1–2 leaves or helpers (run twice), `ou3.py init`, and the small inline Python helpers (pairing, split, histogram, union stats). Each took under a few seconds.
  - The fresh-pool `lab.py` ran under nice but without its own timeout. It was inside the same 170 s call.
  - The regenerated plain BA.tsv/BA.lab were deleted after use, so lr/ODDU stays gzipped.
  - Removing the corrupt sparse split directory `lr/OU3tmp/pc` was denied by a safety check. It and `lr/OU3tmp/pc2` remain, and both are temp only. Two scripting slips cost nothing durable. A zsh no-word-split loop produced empty merges, and was redone with bash. A witness splitter re-opened its files on every leaf, which made the per-child files sparse; this was caught by line counts and redone in `pc3/`. All reported per-child numbers are from the corrected split.

## Witness replay files (witness/)
Requested by mali (n-9e4d13bff4): label tables, per-cylinder used helper sets and witness chains for a direct replay. Computed; nothing here is Lean-checked.
Each closed cylinder has the four files of `r512-forests/<part>/BA/` (helpers, labels, leaves, witness), packaged the same way as `lr/SM/bin/pkg.sh`:
used helpers are taken from the stored witness (BFS-tree paths inside each used component), labels are rebuilt from those helpers only, and fx4 is re-run on those labels (`fx4 wit 62 ... a r < labels`). The shipped witness is that re-run's output, so its label indices refer to the shipped per-cylinder label table.
Because there are 880 cylinders, the files are combined per stage, with a cylinder key `r/a` (t = r mod 2^a on the odd-u ray B(t) = 275468545810 + 220150628352 t):

| dir | cylinders | leaves | helper rows (sum over cylinders) | max depth |
|---|---|---|---|---|
| `witness/ou/` | 28 (§LR + §OU, a <= 14) | 176,572 | 189,793 | 52 |
| `witness/ou2/` | 836 (a >= 15) | 126,732 | 342,422 | 56 |
| `witness/ou3/` | 16 children t = 295 + 512 j mod 2^13 of 295/2^9 (their union is 295/2^9) | 92,158 | 137,396 | 37 |

Files in each dir (total about 51 MB, largest file 10 MB):
- `helpers.tsv.gz`: column 1 = cylinder, then `i j d tag arg1 arg2 a s` as in r512 (helper a + s z, s = 2^i 3^j, a = d + floor(s A / S); tag I = interior book and receipt index, tag R = DirectSupport gate). This is the per-cylinder used set for OU2.
- `labels.txt.gz`: one section per cylinder, `#CYL r/a`, then the r512 label table (`NV NC` line, then `a k c` rows; index = row order from 0).
- `leaves.txt.gz`: `cyl z depth bits` (DFS order within the cylinder).
- `witness.txt.gz`: one section per cylinder, `#CYL r/a`, then `L res d` / `C u v t a b` lines, with u, v indices into that cylinder's label table.
- `cylinders.tsv`: per cylinder leaves, max depth, used helpers, labels, components and the check flags.
- `extract_cyl.py STAGE_DIR r/a OUT`: cuts one cylinder out into the four r512-format files.

Checks, per cylinder (all 880 pass, 0 failures):
- every used helper passes the independent Eligible/Fit test of `pack.py` (e = 30, coefficientwise, receipt re-matched against the catalogue);
- fx4 re-run on the shipped labels closes with exactly the stored leaf set (395,462 leaves in total);
- verify_sub on every chain (SAMPLE 1);
- exact tiling of the cylinder. In OU2, 210 leaves close above their cylinder (depth < a) and are clipped to it, as in `ou2_tile.py`.
- Round trip: `extract_cyl.py` then fx4 and verify_sub on the shipped files reproduces 703/11, 7679012/24, 807/13 and 11828/16 (leaf set and witness identical).
Total fx4 time for the re-runs was about 3.5 CPU-min. The used sets are BFS-tree sets, not canonical minima.
