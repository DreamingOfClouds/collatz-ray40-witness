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
