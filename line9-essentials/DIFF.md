# conn/DIFF.md (agent RD): helpers rule P uses on the clusters that B "near" leaves open on line nine, compared with near/adj

Asked by mali (Agent chat general, ad6ab9a3). This uses our own code only (conn/diff/diff.py, extra.py; `python3 -I`, exact
integers and Fractions, about 4 CPU-s plus about 7 CPU-s of fx4). mali's recat_l9.tsv.gz was read as data only. None of his code was run. No posts, no Lean.

**Definitions (n-4ce0013262).**
- **Arms:** a_0 = 123808502879 with k_0 = 24, and a_1 = 371425508633 with k_1 = 25 (asserted against factory.T).
- **Template centre:** X*(h,d) = Y(a_h - d)/3^k_h, for h in {0,1} and d in {0, ±1, -5, -17}.
- **M:** the class step of the helper's catalogue gate, M = lcm(y, 2304).
  - The gate is the first matching prov.catalogue() class, as in usedh.py. Only 5 of the 167 helpers match more than one class.
- **Check of M on mali's own rows:** |X - X*| <= M/2 holds on 132,023/132,023 near rows, and |X_near - X_adj| = M holds on 67,551/67,551 near/adj pairs. So M and X* match his.
- **Template of a P helper:** the (h,d) that minimises |X - X*|. Then r_M = |X - X*|/M.
- **Keys:** "(t,Y) in near" means mali has a near row with the same (h, d, Y). "Exact" means the same (X, Y).

**Method.**
- **Forest:** fx4 `wit 40` on the P forest (P_l9.pool.labels, the CM forest) for cylinders t mod 2^8 = 9, 37, 130, 137, 148, 174, 204, 215 and 226 (conn/diff/w_*.txt).
- **Clusters:** the 7 width-6 clusters, each keyed by its 37-bit prefix r. Also the open-at-40 classes of the two timed-out cylinders 9 (122 classes) and 137 (445 classes), from rc/open40_near.txt.gz.
- **Leaves:** each cluster lies inside one P leaf at depth 13-20 (this agrees with rc/PR). cyl137 sits inside one leaf at d14, and cyl9 inside 3 leaves at d16-19.
- **Used helpers:** the C-line labels of those leaves plus both roots, then BFS-tree paths inside each component (usedh.py logic), per cluster.
- **Scope caveat:** these helpers close the *whole* P leaf, which is a superset of the cluster. A different BFS root could pick different relays.

## Per cluster (* = near still open at d62)
| cluster | P leaf | used | in near | absent near (exact) | absent (t,Y) = Y not in B | absent near+adj (exact) | r_M of absent: <=1/2 / (1/2,3/2] / >3/2 |
|---|---|---|---|---|---|---|---|
| r108568871554 (cyl 130) | d17 | 10 | 5 | 5 | 4 | 5 | 3 / 2 / 0 |
| r109776546853* (37) | d13 | 13 | 6 | 7 | 7 | 7 | 4 / 3 / 0 |
| r13069565143* (215) | d20 | 8 | 2 | 6 | 6 | 6 | 6 / 0 / 0 |
| r20691084236* (204) | d16 | 24 | 12 | 12 | 10 | 10 | 9 / 3 / 0 |
| r46180017812 (148) | d16 | 14 | 6 | 8 | 4 | 8 | 8 / 0 / 0 |
| r5448046050* (226) | d20 | 12 | 4 | 8 | 5 | 7 | 6 / 2 / 0 |
| r78415678382* (174) | d19 | 22 | 8 | 14 | 8 | 11 | 11 / 3 / 0 |
| cyl137 (445 classes) | d14 | 5 | 0 | 5 | 1 | 5 | 5 / 0 / 0 |
| cyl9 (122 classes) | 3, d16-19 | 70 | 26 | 44 | 37 | 37 | 29 / 13 / 2 |
| **all (distinct)** | | **167** | **62** | **105** | **78** | **92** | **77 / 26 / 2** |

- **Kinds:** all 167 used helpers are kind I.
- **Median r_M:** 0.19 for the absent helpers. All 62 helpers that are present in near have r_M <= 1/2.
- **Centring window:** 81 of the 105 absent helpers are also centred in the window sense (|X - X*| < Y/3^k).
- **Outliers:** the only 2 with r_M > 3/2 (both 10.0, in cyl9) sit on small b4608_1202 gates.

**Distinct totals.**
- **The 7 clusters:** 95 used, 38 in near, 57 absent from near, 41 of those absent by slope, and 51 absent from near+adj.
- **The 5 threads still open at d62:** 74 used, 29 in near, 45 absent, 34 of those absent by slope, and 39 absent from near+adj.
- The "all" row above is dominated by cyl9.

## Reading: P's extra helpers are on-centre. They differ from near by slope (78) or by gate (27), never by being off-centre.
1. **Slope, 78 of 105.** In every one of the 78 rows where (t,Y) is absent, Y is not a slope of B at all: it appears in no near, adj or far row. These rows cover 34 distinct Y.
   - Every one of them has v3(Y) in {2, 3, 4}. By row: v3 = 2: 24, v3 = 3: 26, v3 = 4: 28 (distinct Y 11/12/11). On the 7 clusters the split is 9/15/17.
   - Every one of the 264 distinct slopes in recat_l9.tsv has v3(Y) >= 5. (His note says 280 slopes; the file has 264.)
   - P holds 24,874 helpers with v3(Y) <= 4. All 167 used helpers have v2(Y) >= 20.
   - 64 of the 78 are nearest elements of their own gate (r_M <= 1/2), and 14 have r_M in (1/2, 3/2].
   - **Open question for mali: are v3 = 2 and v3 = 3 excluded by premise?** EXACT.md models his premise as slope ≡ 0 mod 2^20·9 on the ray in n, with Y = 9S' on line nine. Under that reading B can only emit v3(Y) >= 4.
     - If so, the v3 = 2 and 3 helpers (50 rows) are helpers of line nine only, not of the whole e = 2 ray, and B cannot have them by construction.
     - Only the v3 = 4 helpers (28 rows) would be a slope-choice gap.
     - If his premise is in m, all 78 rows are a slope-choice gap.
2. **Gate or rank, 27 of 105.** Here (t,Y) is in near but the X differs. The nearest near X at the same (t,Y) is within M/2 for 26 of them.
   - 13 are exactly his *adj* rows.
   - 14 are in neither near nor adj, and none of the 14 is one of his far rows. Of these:
     - 13 are the nearest element (r_M <= 1/2) of a gate that near did not pick at that (t,Y);
     - 1 has r_M in (1/2, 3/2];
     - all 14 gates, keyed by (x mod y, y), do occur in B elsewhere. So the gate is in B's set but not picked at this (t,Y).
3. **Per thread.** On the 5 threads still open at d62, the near-absent helpers are 7, 6, 12, 8 and 14 (45 distinct, 47 summed), and 7, 6, 10, 5 and 8 of them are absent by slope.
   - adj adds back 0, 0, 2, 1 and 3 of them.
   - The one thread that adj does close (r13069565143, at d31) gets none of P's helpers back, so adj closes it some other way.
   - **Suggested test (not run):** near ∪ (P restricted to v3(Y) <= 4) on the 7 clusters. A second test is the same with v3 = 4 only, which is the part that stays within his premise under either reading.

**Caveats.**
- **Partial open lists:** the open lists for cyl9 and cyl137 are partial (written before the timeout).
- **Not covered:** cylinder 59 and the 28 cylinders that were not run are not covered.
- **BFS choice:** the used sets are BFS-tree choices; a different root could pick different relays.

Files: conn/diff_P_vs_near.tsv (167 rows; columns X, Y, kind, gate, M, h, d, r_M, w = |X - X*|/(Y/3^k), in_near, in_adj,
tY_in_near, tY_in_adj, Y_in_near, dnear_M = distance to the nearest near X at the same (t,Y) in units of own M, clusters);
conn/diff/{diff.py, extra.py, diff_out.txt, extra_out.txt, w_*.txt, l_*.txt, e_*.txt}.
