# axis40/RESULT.md (agent AX): anton's common forest for ray 40 and both 3-adic neighbours, validated and encoded

`B z = 5889309568786 + 7044820107264·z`, where `S = 2^30·3^8`. Ray 40 and its neighbours e = 1, 2 are the three 3-adic thirds of this family. The source is anton's export n-38a5096c2a: the PDF attachment `axis40.zip`, sha256 `38869d5c…cea14`, which matches.
The zip was extracted with our own stdlib extractor (`src/pdfextract.py`), because poppler is not installed. We did not run the bundled `verify_axis.py` or any other code from the package; it was read as data only.

No posts, no server Lean checks, no collatz_status.

## 1. Validation with our tools: VALIDATED, no mismatch

`src/validate.py` uses `neighbour/factory.py` (`T`, `up`) and `prov.py` (catalogue), together with the semantics of `verify.py`, `chkedges.py` and `mkpool.py`. Its output is in `validation.json` (35 checks, 0 failures, about 5 s; FORMAT/manifest counts and shas all agree).

**Hashes and counts**
- All seven table sha256s match `manifest.json`.
- Every count matches FORMAT.txt and the manifest:
  - 91,467 leaves, depth 25;
  - 691,476 joins, longest chain 42;
  - 22,883 helpers, 641 permits;
  - 34,934 closed labels and 30,068 pruned labels, in 12,051 components;
  - classes I 21,892 / P 790 / F 34 / R 167.

**Leaves**
- The leaves tile Z_2 exactly, in depth-first order with the low bit first.
- Recomputed R_d equals the manifest's R_d at every depth. It reaches 0 at d = 25.

**Chains**
- Every hop of every chain verifies, using `verify.py` semantics: the chain runs from comp 1 to comp 0, `iter(d)` images agree, and the clock is t = d on every hop. There are 0 bad hops.
- The negative control is rejected.

**Labels**
- Label 0 is `T^30(B)` in comp 0, and label 20 is `T^30(9B−1)` in comp 1.
- Closed forms are distinct, and components are contiguous.
- Every pruned label is in the closed table with the same component.
- Every closed label fits 76+6+14, and also our 75+7+14 word: max a is 75 bits, max k 47, max c 12,050.
- Closed slots are < 2^16 and pruned slots < 2^15.

**Edge table**
- 34,934 rows, 12,051 heads; each head is the first slot of its component, as `edgeOk` kind 1 needs.
- 6,225 kind-2 and 16,658 kind-3 rows. **0 bad edges.**
- Helper i is the i-th non-head edge row, so the canonical edge order holds. There are no duplicate forms.

**Helpers re-priced against B (`Fit`, which holds coefficientwise and hence for every z ≥ 0)**
- All 22,883 pass: `0 < X < 2^30·A`, `Y ≤ 2^30·S`, `X ≡ 2098 (mod 2304)` and `Y ≡ 0`, never Raised (gcd test on the 4 classes), and `Y = 2^e·3^j` with e ∈ [19, 69], j ∈ [2, 29].
- Every helper packs into 80+7+7 bits.

**Receipts in our catalogue (ruleR ledger snapshot of 11 Dec)**
- **22,883 / 22,883 match**:

  | Kind | Matched | What was matched |
  |---|---|---|
  | I | 21,892 | Interior book receipt `(a,m)` at the cited index; the book is PathData in Row314JointInteriorCore; the helper is in the class |
  | R | 167 | Row314DirectSupport gate at the cited index, with `X ≥ a` |
  | P | 790 | JointCheap book gate, `Paired` caller form, CompanionBook foot gate, helper in class |
  | F | 34 | CompanionBook foot gate at the cited index, helper in the gate class with `X ≥ a` |

- **Caveat on F:** the gate and caller forms of F (e.g. `[36658,82944]`, `[65170,147456]`) are not in a catalogue table we parse, so for F only the foot residue and gate class are receipt-matched.
- **P and F relation:** for all 824 P and F helpers, the caller at the same `t` lands in the Foot residue for every z. The check is `ca + cm·t0 ≡ fa (mod fm)` and `cm·(Y/m) ≡ 0 (mod fm)`, with 0 failures.
- Floor/LowDonors status is certified by catalogue membership only, as in neighbour/. anton's low-price, phase, size and slope tests on permits were not re-implemented.

## 2. Encoding (`lean/gen/`, 19 modules, 4.9 MB)

**Why a re-instantiation is needed**
- The landed `Ray40WitnessChecker` and `FactoryWitness` decoders have 12-bit components and 14-bit label slots (rP / rH / hd use 16384). These tables need 14-bit components and 16-bit slots.
- `supports_of_edges_guarded` uses one `G` for both `edgesOk` and `ok`. So G is the closed table (34,934 slots, tree depth 12, 2^16 slots, padded with label 0), and the witness is re-indexed from pruned to closed slots by (a, k), with the same component asserted.

**Modules**
- `Axis40WitnessChecker`: Neighbour1WitnessChecker's decoders (labC % 2^14, k 7 bits, labA = x / 2^21, cent start 16 bits) on Ray40's 96-bit word. The only textual change from N1 is `lab` 128 → 96.
- `Axis40WitnessSound`: the landed Ray40WitnessSound with only the namespace changed.
- `Axis40FactoryWitness`:
  - It is the landed FactoryWitnessSound with rP / rH / hd widened to 16 bits, plus the pointwise lemmas `supports_at`, `labelsSoundAt_of_edges` and `supports_of_edges_guarded` from FactoryWitnessPointwise (landed a6bbf77a, sha a38b2235), over `Axis40Witness`.
  - It reuses the landed `FactoryWitness.Fit`, `BuyerPrice`, `old_priced`, `BuyerPriceAt`, `old_priced_at` and `shield_priceAt`, so it redefines no price notion.
  - It imports FactoryWitnessSound and is the only module that generates `Axis40Witness.Tr.get` eq-lemmas.
- Data and table modules:
  - `Axis40WitnessLabels0` / `Labels1` (the even and odd leaf chunks of G, each under 435 KB) and `Axis40WitnessLabels` (`G := .N Geven Godd`, CS).
  - `Axis40WitnessData001..008`: 690 roots of at most 200 leaves each; modules are at most 517 KB with maxRecDepth 100000.
  - `Axis40WitnessRoots`.
  - `Axis40WitnessEdges1` / `Edges2` / `Edges`: 65,536 records `kind + 4·(parent + 2^16·k)`, chunks of 512, joined by `edgesOk_append`.
- `Axis40Witness` (draft):
  - `supports`: the exact requested signature (guarded `hR`), proved by `Axis40FactoryWitness.supports_of_edges_guarded` with `FactoryWitness.shield_priceAt` (s = 6561, v = 30, i1 = 20, D = 12). It also proves the kernel anchors `G_lab0_comp`, `G_lab20_comp`, `G_dep`, `G_form0` and `G_form20`.
  - `supports_of_ready`: takes the unguarded form `Fit … (X k + Y k * z)`, which is anton's `Axis40Ready.ready` shape, and unfolds `Axis40Helpers.Y`.

**Deviations from the brief**
- **Label word:** 75+7+14 (k field 7 bits, as N1 and Ray40), not FORMAT.txt's 76+6+14. Every label fits both layouts.
- **Shard format:** the shards use the Tr-based `ok G CS` (plain `iter`), not the flat `okF`/`fast_iter` style. A flat table of 2^16 slots × 96 bits is about 1.5 MB of hex, over the module cap, and the flat layer would need its own Fast/Flat re-instantiation. Local kernel time is 5–8 min per 0.5 MB shard, comparable to the landed Ray40 old-format shards (5–9 min). Flat remains an option if server time is too tight.
- **Extra modules for landing:** beyond the requested Labels/DataNNN/Roots/Axis40Witness, landing needs `Axis40WitnessChecker`, `Axis40WitnessSound` and `Axis40FactoryWitness` (the re-instantiation), plus `Labels0/1` and `Edges1/2/Edges`.

**Names**
- The collision check rests on the namespaces plus our 11 Dec ledger snapshot (no `Axis40*` file there), not on the live ledger.
- Every declaration lives in `CollatzConjecture.Axis40Witness`, `Axis40FactoryWitness` or `Axis40WitnessDataNNN`, so nothing collides with Ray40Witness or FactoryWitness.
- One Mathlib clash was found and fixed: `GL` is a Mathlib token, so the label halves are named `Geven` / `Godd`.

**Dependency on anton's module**
- The Edges modules depend on anton's `Axis40Helpers` (X E J Y), which must be kernel-reducible and agree with `used_helpers_closed.tsv` row order; `Y k` must unfold to `2^(E k)·3^(J k)` for `supports_of_ready`.
- **anton's `Axis40Helpers` is LANDED** (bcdbe6ae, sha c396025a). It provides namespace `CollatzConjecture.Axis40Helpers`, `X E J`, `Y k := 2^E k * 3^J k`, `count := 22883` and `Ready := ∀ k, k<count → ∀ R, Fit A S 30 R (X k+Y k*R)`.
- All 22,883 decoded rows equal `used_helpers_closed.tsv` in order (Python decode of its HT, 0 mismatches).
- `supports_of_ready (hR : Axis40Helpers.Ready)` consumes it directly, for example with `Axis40Ready.ready` (7117797c).
- Before anton's module landed, local tests used a stand-in with the same rows. That stand-in is no longer packaged.

Module sizes and sha256 are in `lean/gen/manifest.txt` and in the package's SHA256SUMS.

## 3. Tests

**Python simulation of the exact Lean semantics (`src/gen_axis40.py`)**
- `sim_cover` accepts all 690 roots, and `sim_tiles` shows the roots tile.
- The edge simulation passes all 65,536 records.
- Negative controls are all rejected: a flipped record bit, a dropped record, a dropped root, a corrupted edge record, and a wrong kind-0 record at an anchor.

**Local compile (Lean v4.36.0). What was checked where:**
- **Mathlib tree** (landed-module copies from pointwise/, deep ledger stubbed): Checker, Sound, FactoryWitness, Labels0/1/Labels, the helper stand-in, and `Axis40Witness`. Under Mathlib:
  - The real Data001–008 and the real Roots (with the simp-free `all_ok`) elaborate, with shard proofs sorried.
  - The landed `Axis40Helpers` text compiles.
  - `Axis40Witness` (`supports`, `supports_of_ready` on `Axis40Helpers.Ready`) compiles against it, with sorried Roots/Edges stubs.
  - Under Mathlib the real Edges1/Edges assembly was not elaborated: the sandbox SIGKILLs processes above 6.5 GB (memory, not a Lean error). Edges is covered by the no-Mathlib kernel run.
- **No-Mathlib tree:** the kernel `decide` of every Data/Edges/Roots theorem, with the edge definitions copied verbatim.
- Compiled against the landed-module copies used by pointwise/ (deep ledger stubbed as there):
  - `Axis40WitnessChecker`, `Axis40WitnessSound`, `Axis40FactoryWitness`, `Labels0/1`, `Labels` and the stand-in `Axis40Helpers`: all OK.
  - `Axis40Witness` against sorried Roots/Edges stubs: OK. This checks the wiring, the anchors by `decide +kernel`, and the `Fit` namespace. `sorryAx` comes only from the stubs and the stubbed deep ledger.
- Kernel tests of the data modules used a no-Mathlib `Collatz.Basic`, because this sandbox SIGKILLs processes above about 6.5 GB and Mathlib alone takes 5.8 GB. The kernel computation is identical:
  - **All data modules pass**, user time each: Data001 291 s, Data002 298 s, Data003 463 s, Data004 417 s, Data005 309 s, Data006 467 s, Data007 403 s (two in parallel), Data008 41 s.
  - The real `Axis40WitnessRoots` passes (`roots_tile` decided over 690 roots; `all_ok`).
  - Edges: `Edges1` 219 s, `Edges2` 27 s, and the real `Axis40WitnessEdges` (`Es_ok`, `Es_length`) all pass, first against the real-row stand-in, then against a no-Mathlib copy of anton's LANDED `Axis40Helpers` (Edges1 154 s, Edges2 24 s, Edges OK).
  - Peak memory is at most 2.2 GB. Total local Lean time was about 60 CPU-min.
  - The no-Mathlib tree swaps in two stand-ins:
    - `Axis40FactoryWitness` replaced by its edge-table definitions copied verbatim;
    - `ℕ` written as `Nat` in the Edges/Helpers copies.
- **Roots fix:** the first Roots `all_ok` proof (the neighbour generator's `simp only [roots, List.mem_append]; rcases`) failed under core simp. It is now the simp-free `roots_ok_append` fold.
- **Server-time estimate:** the landed Ray40 data shards took 5–9 min each on the server, and ours run 5–8 min each locally.

## 4. Package

`ghrepo/axis40/` contains `lean/`, `stub/` (sorried Roots/Edges wiring stubs only), `src/`, `validation.json`, RESULT.md, README.md and SHA256SUMS. anton's raw zip and his `Axis40Helpers` are not included.
