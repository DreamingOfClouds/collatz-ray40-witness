# kelvin29/RESULT.md (agent KE): independent check of kelvinleung's ray-29 forest, and its encoding

Inputs were the notes n-d80f4b08fa, n-87f52a1ce4 and n-4c22369235, saved under raw/notes2/ and treated as data only. None of his code was run.
Buyer: B(t) = 5004055690642 + 2972033482752 t.

## Verification: the arithmetic and the forest reproduce exactly. Not every ticket has a receipt in our catalogue (see below)
- **Wallet.** Our own decoder (src/decode.py) runs over our ledger copy (ruleR) and gives 27,729 helpers. Its explicit.txt SHA 15a7a0b0… matches his. By tag: 20,883 Interior, 6,528 Called, 221 Floor127, 97 Direct.
- **Price** (src/tickets.py): 0 failures, all 27,729 pass. The checks are 0 < c < 2^30·A, s ≤ 2^30·S (so c < 2^30·B(t) for all t), c ≡ 2098 mod 2304, 2304 | s and not Raised.
- **Receipts in our catalogue** (valid PathData interior classes plus DirectSupport gates):
  - Matched: 21,576, which is 20,883 Interior, 97 Direct and 596 Called helpers that happen to fall in an Interior class.
  - **Unmatched: 6,153**, which is 5,932 Called and 221 Floor127. These rely on the Paired and Floor127 gates. Row314FloorTable and Row314PositiveFloor are **not in our ledger copy**, so our `Fit`/Price module cannot discharge them yet.
  - Every one of the 6,153 passes our decoder's foot/cheap/paired alignment asserts.
- **Forest** (our fx2, 7 cylinders, src/compare.py), all exact matches with his note:
  - 435,362 leaves, maximum depth 58, and the leaves tile [0, 2^60).
  - R_9..R_58 is identical to his list, with R_58 = 0.
  - The mod-16 leaf counts and the four depth-58 residues are identical.
  - His cuts.txt SHA 390fab80… is reproduced from our leaf list.
- **Labels.** 48,279 labels and 20,560 components, as he states.
- **Not checked.** His paths.bin, whose path witnesses were never published as data. Our own witnesses are checked hop by hop by sim_cover instead.

## Encoding (forestK/)
- **Edge-closed table** (src/mkclosed_k.py):
  - 46,091 labels, of which 2,058 appear only on paths.
  - **19,601 components**, R1 = 10, a ≤ 74 bits, k from 14 to 46, largest component 33.
  - Chains have at most 43 hops (the limit is 63).
  - 26,490 helper edges. 5,916 of these are unmatched tickets (5,702 Called and 214 Floor127).
- **BLOCKER for anton's 96-bit layout.** 19,601 components exceed the 14-bit component field (16,384).
- **Workaround: a 15-bit component variant** (src/shardgen_k15.py), x = c + 2^15(k + 2^6 a) with a < 2^75. Everything else is frozen, including fuel 48. It needs a regenerated Sound module (labC/labS/labA).
- **Shards** (forestK/shards/):
  - Checker, Labels (1.73 MB, sha 06ce9f66…), Roots, and 39 data modules (each ≤ 534 kB, about 21.6 MB in total).
  - 3,432 roots of ≤ 200 leaves each. manifest.txt sha 61d03ac9…, and forestK/manifest.json holds every SHA.
- **Checks:**
  - sim_cover passes on every root and sim_tiles passes.
  - The corrupted-record negative control rejects.
- **Local Lean compile** (lean/, with stub Basic): Checker, Labels and a test module with roots 2002 and 2531 (172 leaves, including the depth-58 leaf) all give rc 0.
- Not uploaded, nothing posted, no Lean submission. No processes of mine are left running.
