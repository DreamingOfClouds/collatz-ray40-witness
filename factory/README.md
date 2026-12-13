# Factory: helper-pool generator + C forest engine (as used for the ray-40 control, ray 29 and the (3,7,2) n≡2 mod 9 line)

## Inputs
- `CAT` in factory.py = a checkout of the Principia Collatz ledger directory `Collatz/Community/Ledger`
  (reads Row314InteriorBooks*.lean, Row314JointInteriorCore.lean (PathData), Row314DirectSupport.lean (gates)).
  Default path is `../ruleR/src/Collatz/Community/Ledger` relative to factory.py; edit CAT to point at yours.

## Pool generation (settings used everywhere: dg=0, umax=99)
- `python3 -I factory.py --a A --s S --out DIR --gen --dg 0 --umax 99` builds the gen pool for buyer B(t)=A+S·t,
  writes labels.txt and runs the forest. `prov.py` = same helper set (asserted equal) with provenance/receipts:
  per helper X, Y, class (x mod y, start), receipt `I:book:index:a:m:file` (Interior, PathData-admitted) or `D:gate`.
- Price filter applied by gen (Shield/unmarked price old B = K·2^30·B): c ≡ 2098 mod 2304, ¬Raised, X < 2^30·A, Y ≤ 2^30·S.
  Floor LowDonors is by catalogue membership only (not re-proved).
- `mklab77.py`: drops helpers whose normal-form constants reach a ≥ 2^77 (needed for the 96-bit Lean label slot) — the v2 line pool.
- `pools/line372_n2mod9_pool844243.tsv.gz`: the full 844,243-helper pool with receipts for A=83382330748690, S=190210142896128
  (columns X Y class_x class_y class_start receipt). v2 = this minus a ≥ 2^77 normal forms (839,823).

## Forest engine
- `fx.c` / `fx4.c` (fx4 = faster dedupe, byte-identical output): `fx open LIM CAP START [P C]` iterative open-fraction curve;
  `fx wit LIM leaves.txt wit.txt [P C]` full DFS with a witness chain per leaf; cylinders t mod 2^P, index C, for parallel runs.
  Semantics: every label is a form a+3^k·R; one bit step per level; (value,k) dedupe; per-level union-find; a node closes when
  the components of the buyer B and 9B−1 meet.
- `verify.py`: independent Python iter/same re-check of every chain. `ds.c`/`mkt.py`/`est.py`: random single-path sampler and
  the E[2^depth] leaf-count estimator.
- `shardgen.py` + `mkline.py`: frozen-format Lean shards (14-bit labels / 12-bit components; ≤200 leaves per theorem).
- `FactoryWitnessSound.lean`: generic (A,S) soundness (`hcert_of_shards_fit`), standard axioms.

## Reproducing the (3,7,2) line
`../ray3-7-2-line9/v2/` has helpers7507.tsv (used helpers with receipts), leaves_rd.txt, wit.txt, labels.txt and the Lean modules.
Closed at depth 17, 5,568 leaves (v2 pool).
