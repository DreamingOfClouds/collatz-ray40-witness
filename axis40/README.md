# Axis 40: ray 40 and both 3-adic neighbours, at the Shield points (kernel-checkable encoding, DRAFT)

Buyer family `B z = 5889309568786 + 7044820107264*z` (`S = 2^30*3^8`); ray 40 and its 3-adic neighbours e = 1, 2 are
its three 3-adic thirds. **Credit:** the forest, helper pool, permits and edge-closed table are anton's common export
(n-38a5096c2a, `axis40.zip`, sha256 38869d5c21c0589713b7de2b0885a8a7242db8e3d5259b1878cbb8f15a0cea14; mali
rechecked it independently). This directory holds only our independent validation and the Lean encoding, not
anton's zip.

## Validation (`src/validate.py`, output `validation.json`)
Run with `python3 -I src/validate.py UNZ_DIR validation.json`. It imports `../factory/factory.py` and `prov.py`, and those expect a ledger checkout at `factory/../ruleR/src/Collatz/Community/Ledger` (`factory.CAT`).
- All 7 table sha256s match the manifest. The counts match FORMAT.txt:
  - 91,467 leaves, depth 25;
  - 691,476 joins, longest chain 42;
  - 22,883 helpers;
  - 34,934 closed labels and 30,068 pruned labels in 12,051 components.
- The leaves tile Z_2 exactly, and R_d matches. Every hop verifies (clock t = d). The edge table has 0 bad edges.
- All 22,883 helpers re-price against B: `c < 2^30 B(z)` for all z, `c = 2098 mod 2304`, never Raised, and `Y = 2^e 3^j`.
- Every helper's receipt matches our catalogue snapshot: 22,883 of 22,883 (I 21,892, P 790, F 34, R 167). For F, only the foot residue and the gate class are matched. For all P and F helpers, the caller at the same t lands in the Foot residue.

## Lean modules (`lean/`, path `Collatz/Community/Ledger/<module>.lean`)
| module | role |
|---|---|
| `Axis40WitnessChecker` | definitions only: Neighbour1WitnessChecker decoders (component 14 bits, slot 16 bits) on the 96-bit label word |
| `Axis40WitnessSound` | landed `Ray40WitnessSound`, namespace changed |
| `Axis40FactoryWitness` | landed `FactoryWitnessSound` with `rP`/`rH`/`hd` at 16 bits, plus the guarded pointwise lemmas of `FactoryWitnessPointwise`; reuses the landed `Fit`/`BuyerPrice`/`BuyerPriceAt`/`shield_priceAt` |
| `Axis40WitnessLabels0`, `Labels1`, `Labels` | closed label table `G = .N Geven Godd` (34,934 labels, depth 12) and `CS` |
| `Axis40WitnessData001..008` | 690 shard roots (≤ 200 leaves), `ok G CS … = true := by decide +kernel` |
| `Axis40WitnessRoots` | `roots_tile`, `all_ok` |
| `Axis40WitnessEdges1`, `Edges2`, `Edges` | edge table over 2^16 slots, `Es_ok`, `Es_length` (needs anton's `Axis40Helpers`) |
| `Axis40Witness` | `supports` (guarded `hR`, via `supports_of_edges_guarded` + `shield_priceAt`) and `supports_of_ready` (unguarded `Fit … (X k + Y k * z)`) |

**Landing order:**
1. Checker
2. Sound
3. FactoryWitness
4. Labels0, Labels1, Labels
5. Data001–008
6. Roots
7. anton's `Axis40Helpers`
8. Edges1, Edges2, Edges
9. Axis40Witness

**Notes:**
- The Edges modules and `Axis40Witness` import anton's LANDED `Axis40Helpers` (bcdbe6ae). Its 22,883 rows equal `used_helpers_closed.tsv` in order.
- `supports_of_ready` takes `Axis40Helpers.Ready` directly.
- `stub/` holds sorried Roots/Edges stubs, used only for the local wiring compile.

All modules (with the landed helper table) were kernel-checked locally; see RESULT.md. Sizes and sha256 are in `lean/manifest.txt` and `SHA256SUMS`. The generator is `src/gen_axis40.py UNZ_DIR LEDGER_SRC OUT STUB`; it pins the shas of the landed sources.
