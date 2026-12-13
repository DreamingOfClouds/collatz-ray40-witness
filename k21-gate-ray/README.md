# Gate-16 ray k=21, whole-ray forest: CLOSED (all of Z_2). Computational; not landed.

Buyer: B(t) = 165393231634 + 2^27*3^8*t (b6561_3297 gate 16, index 0+8t; row (2,21)). The whole ray lies in the landed chart
class (A = 280260370, S = 0 mod 18345885696), so the price is pointwise at Shield points (shield_price, e = 30); not_source applies off Shield.

- **Closed:** 4,000,068 leaves, max depth 47, max chain 41 hops (limit 63). merge2.py exact-tiling check passes with no declared open cylinder.
  - 255 classes t != 56 mod 256: 3,282,074 leaves (agent GR, pools P9-P11).
  - t = 56 mod 256: 717,994 leaves in 487 sub-cylinders (agent GR2). Bush roots are the 144 classes mod 2^20..2^28 that hold
    P11- or P12-open residues at depth 47. Each was run with fx2 on the FULL gen pool (508,282 helpers), then re-run on P13 with
    byte-identical leaves. The other sub-cylinders were run on P11, or on P12 for the untraversed tail of t = 7992 mod 8192.
- **R_d** (open mass mod 2^d):
  6:63 8:244 10:943 12:3651 14:14123 16:53568 18:187480 20:468473 21:525138 22:416644 24:190537 26:154760 28:148054 30:137484
  32:106046 34:64573 36:32187 38:13317 40:4780 42:1518 44:387 45:152 46:33 47:0. The full table is in rd.tsv.
- **Pools:** P9 < P10 < P11 < P12 < P13 are all subsets of the full gen pool (dg=0, umax=99). P13 has 99,208 helpers, 104,764 labels and 17,152 components.
  - prune.py keeps whole full-pool components, and r14/r15 are the components on the full-pool bush witnesses. Re-indexing every run to P13 labels by (a,k) is therefore exact.
- **Verify (full):** verify_sub.py with SAMPLE=1 checks EVERY leaf (4,000,068) on P13: 27,758,148 hops, 0 failures (verify_full.log). The earlier partial run is in verify_sub.log.
  - The old 255 classes were fully verified on P11 earlier: 23,504,004 hops, 0 failures.
  - Negative controls: corrupting one hop makes verify reject; corrupting one helper gives recheck 1 failure.
- **Used helpers:** 63,124 (I 62,861 / D 263). All are re-priced (e=30) and receipt-matched with recheck.py: 0 failures.
- This is a pruned-pool forest. It is not the full-pool forest. Shards were not built.
- **SHA-256:**
  - leaves_rd: 866571f7fbc8f4ffe5ce27d874fdde2ec69484ebfaebd74024ae7d5835094c5c
  - wit (P13-indexed): c7bc6c60c3d5ecb02361f8a6a1e44432475c07540bd7dfc3644515442811eea3
  - labels P13: edf251827bdf0d9759a460f4cf520df1b347fda135336a57c5604bf5b431c545
  - used_helpers: 566d8903b1b42caaac260524ad517e5ca88c75450fca8952a50ef335d1ff25dd
- **Files:** manifest.json, merge.json, rd.tsv, spec_all.txt (the 736 merged runs as "pool cyldir CB c"), pool_P13.json, labels_P13.txt.gz,
  leaves_rd.txt.gz, wit_P13.txt.gz, used_helpers.tsv, verify_sub.log. The superseded partial package is in ../pkg_old.

wit_P13.txt.gz is split into 90 MB parts because of GitHub's file-size limit. Rebuild it with `cat wit_parts/wit_P13.txt.gz.part* > wit_P13.txt.gz`. The rebuilt file's sha256 must be c7bc6c60c3d5ecb02361f8a6a1e44432475c07540bd7dfc3644515442811eea3.
